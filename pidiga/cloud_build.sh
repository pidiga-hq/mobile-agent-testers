#!/usr/bin/env bash
# Builds the Pidiga test app on the runner from the PRIVATE repo pidiga-hq/mobile (APP_REF),
# instead of downloading the Mac-built prebuilt. Runs inside scripts/build/*.sh, whose q()
# sends all output to the encrypted build log: nothing here reaches the public log.
# Usage: bash pidiga/cloud_build.sh android|ios     (writes prebuilt.apk / prebuilt.app)
# Env: APP_REF (branch, tag or SHA), MOBILE_DEPLOY_KEY (read-only deploy key of pidiga-mobile),
#      MOBILE_ENV (the EXPO_PUBLIC_* lines of .env.local), QA_LOGIN_EMAILS (comma-separated test
#      e-mails that may sign in with their numeric password; baked into this test build only)
set -euo pipefail
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8   # CocoaPods fails without a UTF-8 locale
PLATFORM=$1; HERE=$(cd "$(dirname "$0")" && pwd); WS=$PWD   # the caller's app_dir: ARTIFACT is relative to it
: "${APP_REF:?}" "${MOBILE_DEPLOY_KEY:?MOBILE_DEPLOY_KEY secret missing}" "${MOBILE_ENV:?MOBILE_ENV secret missing}"
: "${QA_LOGIN_EMAILS:?QA_LOGIN_EMAILS secret missing}"
WORK=$(mktemp -d); KEY="$WORK/key"; KH="$WORK/known_hosts"
umask 077; printf '%s\n' "$MOBILE_DEPLOY_KEY" > "$KEY"
# GitHub's published ed25519 host key, pinned: no trust-on-first-use
echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > "$KH"
export GIT_SSH_COMMAND="ssh -i $KEY -o IdentitiesOnly=yes -o UserKnownHostsFile=$KH -o StrictHostKeyChecking=yes"
git init -q "$WORK/src"; cd "$WORK/src"
git remote add origin git@github.com:pidiga-hq/pidiga-mobile.git
git fetch -q --depth 1 origin "$APP_REF"; git checkout -q FETCH_HEAD; rm -f "$KEY"
echo "pidiga-mobile $APP_REF @ $(git rev-parse --short HEAD)"
# Client-side values only: EXPO_PUBLIC_* are inlined into the JS bundle, as in the store app
printf '%s\n' "$MOBILE_ENV" | grep -E '^EXPO_PUBLIC_[A-Z0-9_]+=' > .env.local
printf 'EXPO_PUBLIC_QA_LOGIN_EMAIL=%s\n' "$QA_LOGIN_EMAILS" >> .env.local
# Also export them: dotenv never overrides a variable that already exists (even empty), and the iOS
# bundle phase ran without EXPO_PUBLIC_SUPABASE_ANON_KEY ("supabaseKey is required" at launch)
set -a; . ./.env.local; set +a
umask 022
npm ci --no-audit --no-fund
CI=1 npx expo prebuild --clean --no-install --platform "$PLATFORM"
# Test builds run the JS they were built with: no over-the-air update download at launch
# (a store-channel update for the same runtime would replace the branch under test)
if [ "$PLATFORM" = ios ]; then
  /usr/libexec/PlistBuddy -c 'Set :EXUpdatesEnabled false' ios/*/Supporting/Expo.plist 2>/dev/null \
    || /usr/libexec/PlistBuddy -c 'Add :EXUpdatesEnabled bool false' ios/*/Supporting/Expo.plist
else
  sed -i.bak 's#android:name="expo.modules.updates.ENABLED" android:value="true"#android:name="expo.modules.updates.ENABLED" android:value="false"#' android/app/src/main/AndroidManifest.xml
  grep -q 'expo.modules.updates.ENABLED" android:value="false"' android/app/src/main/AndroidManifest.xml || echo "note: updates flag not found in AndroidManifest"
fi
mkdir -p "$WORK/scan"
if [ "$PLATFORM" = android ]; then
  # release, debug-signed by the Expo template; x86_64 only: the emulators are x86_64 (4x faster)
  # Gradle's template heap ran out of Metaspace in release lint and then hung until the job limit:
  # more memory, no release lint (not useful for a test build), and a hard stop well before the limit
  (cd android && timeout 70m ./gradlew assembleRelease --no-daemon -PreactNativeArchitectures=x86_64 \
    -Dorg.gradle.jvmargs="-Xmx6g -XX:MaxMetaspaceSize=2g -XX:+HeapDumpOnOutOfMemoryError" \
    -Pkotlin.daemon.jvmargs=-Xmx3g -x lintVitalAnalyzeRelease -x lintVitalReportRelease -x lintVitalRelease)
  cp android/app/build/outputs/apk/release/app-release.apk "$WS/prebuilt.apk"
  unzip -qo "$WS/prebuilt.apk" 'assets/*' -d "$WORK/scan/android"
else
  (cd ios && pod install)
  W=$(ls -d ios/*.xcworkspace | head -1); SCHEME=$(basename "$W" .xcworkspace)
  # "Sign to Run Locally": unsigned Simulator apps get no keychain (expo-secure-store fails and
  # the app hangs on its splash). Ad-hoc signing by Xcode embeds the simulated entitlements.
  xcodebuild -quiet -workspace "$W" -scheme "$SCHEME" -configuration Release -sdk iphonesimulator \
    -destination 'generic/platform=iOS Simulator' -derivedDataPath "$WORK/dd" \
    EXCLUDED_ARCHS=x86_64 CODE_SIGN_IDENTITY=- CODE_SIGNING_REQUIRED=YES CODE_SIGNING_ALLOWED=YES \
    CODE_SIGN_STYLE=Manual DEVELOPMENT_TEAM= PROVISIONING_PROFILE_SPECIFIER= build
  APP=$(find "$WORK/dd/Build/Products/Release-iphonesimulator" -maxdepth 1 -name '*.app' | head -1)
  rm -rf "$WS/prebuilt.app"; cp -R "$APP" "$WS/prebuilt.app"; cp -R "$APP" "$WORK/scan/ios.app"
fi
python3 -I "$HERE/scan_secrets.py" "$WORK/scan"
echo "Cloud build ready ($PLATFORM)"

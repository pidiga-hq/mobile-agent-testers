#!/usr/bin/env bash
# Builds Pidiga test binaries from pidiga-mobile origin/main on this Mac and uploads them as a
# "builds" branch of the PRIVATE repo pidiga-hq/mobile-test-builds (what fetch_prebuilt.sh downloads).
# Usage: QA_LOGIN_EMAIL=<test seller e-mail> bash pidiga/publish_build.sh [tag]
#   Needs Xcode, CocoaPods, Android SDK, JDK 17, Node.
#   QA_LOGIN_EMAIL: the prod test seller allowed to sign in with its numeric password in the
#   code boxes (pidiga-mobile lib/auth-context.tsx). Baked into test builds only; never commit it.
set -euo pipefail
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8   # CocoaPods fails without a UTF-8 locale
MOBILE=${MOBILE_DIR:-$HOME/Projects/claude/pidiga-hq/pidiga-mobile}
BUILDS=pidiga-hq/mobile-test-builds
HERE=$(cd "$(dirname "$0")" && pwd)
TAG=${1:-build-$(date +%Y%m%d-%H%M)}
: "${QA_LOGIN_EMAIL:?set QA_LOGIN_EMAIL to the test seller e-mail}"
WORK=$(mktemp -d); WT="$WORK/pidiga-mobile"; OUT="$WORK/out"; mkdir -p "$OUT"
git -C "$MOBILE" fetch -q origin main
git -C "$MOBILE" worktree add -q --detach "$WT" origin/main
trap 'git -C "$MOBILE" worktree remove --force "$WT" >/dev/null 2>&1 || true' EXIT
SHA=$(git -C "$WT" rev-parse --short HEAD); echo "pidiga-mobile main @ $SHA -> $TAG"
# Client-side values only (EXPO_PUBLIC_*): they are inlined into the JS bundle, as in the store app
cp "$MOBILE/.env.local" "$WT/.env.local"
printf '\nEXPO_PUBLIC_QA_LOGIN_EMAIL=%s\n' "$QA_LOGIN_EMAIL" >> "$WT/.env.local"
cd "$WT"
npm ci --silent
CI=1 npx expo prebuild --clean --no-install >/dev/null

echo "== Android (release, debug-signed)"
(cd android && ./gradlew -q assembleRelease)
cp android/app/build/outputs/apk/release/app-release.apk "$OUT/app-android.apk"

echo "== iOS Simulator (release, ad-hoc signed, arm64)"
(cd ios && pod install --silent)
WS=$(ls -d ios/*.xcworkspace | head -1); SCHEME=$(basename "$WS" .xcworkspace)
xcodebuild -quiet -workspace "$WS" -scheme "$SCHEME" -configuration Release -sdk iphonesimulator \
  -destination 'generic/platform=iOS Simulator' -derivedDataPath "$WORK/dd" \
  EXCLUDED_ARCHS=x86_64 CODE_SIGN_IDENTITY=- CODE_SIGNING_REQUIRED=YES CODE_SIGNING_ALLOWED=YES \
  CODE_SIGN_STYLE=Manual DEVELOPMENT_TEAM= PROVISIONING_PROFILE_SPECIFIER= build
# "Sign to Run Locally": unsigned Simulator apps get no keychain (expo-secure-store fails and
# the app hangs on its splash). Ad-hoc signing by Xcode embeds the simulated entitlements.
APP=$(find "$WORK/dd/Build/Products/Release-iphonesimulator" -maxdepth 1 -name '*.app' | head -1)
tar czf "$OUT/app-ios-sim.tgz" -C "$(dirname "$APP")" "$(basename "$APP")"

echo "== Secret scan of the bundles"
mkdir -p "$WORK/scan"; unzip -qo "$OUT/app-android.apk" 'assets/*' -d "$WORK/scan/android"
cp -R "$APP" "$WORK/scan/ios.app"
python3 -I "$HERE/scan_secrets.py" "$WORK/scan"

bash "$HERE/push_builds.sh" "$OUT/app-android.apk" "$OUT/app-ios-sim.tgz" "$TAG: pidiga-mobile main @ $SHA (QA login enabled)"
echo "Published $TAG to $BUILDS (builds branch)"

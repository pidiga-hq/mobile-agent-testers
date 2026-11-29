#!/usr/bin/env bash
# Downloads a prebuilt test build of the app from the PRIVATE builds repo over SSH with a
# read-only deploy key, so the app's source is never checked out on this public repo's runners.
# Usage (as android_build / ios_build, runs inside app_dir):
#   bash "$GITHUB_WORKSPACE/pidiga/fetch_prebuilt.sh" android   -> prebuilt.apk
#   bash "$GITHUB_WORKSPACE/pidiga/fetch_prebuilt.sh" ios       -> prebuilt.app
# Env: PREBUILT_DEPLOY_KEY (secret: private half of the read-only deploy key on the builds repo)
#      PREBUILT_REF        (optional repo variable: branch to fetch, default "builds")
#      APP_REF             (optional: build pidiga-mobile at this ref on the runner instead: cloud_build.sh)
# Output goes to the encrypted build log only (the caller redirects it).
set -euo pipefail
if [ -n "${APP_REF:-}" ]; then exec bash "$(dirname "$0")/cloud_build.sh" "$1"; fi
: "${PREBUILT_DEPLOY_KEY:?PREBUILT_DEPLOY_KEY secret is not set}"
REPO=pidiga-hq/mobile-test-builds
REF=${PREBUILT_REF:-builds}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
printf '%s\n' "$PREBUILT_DEPLOY_KEY" > "$TMP/key"; chmod 600 "$TMP/key"
# GitHub's published host key (api.github.com/meta), pinned: no trust-on-first-use
echo 'github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl' > "$TMP/known_hosts"
export GIT_SSH_COMMAND="ssh -i $TMP/key -o IdentitiesOnly=yes -o UserKnownHostsFile=$TMP/known_hosts -o StrictHostKeyChecking=yes"
git clone -q --depth 1 --branch "$REF" "git@github.com:$REPO.git" "$TMP/b"
cat "$TMP/b/BUILD.txt"
case "${1:-}" in
  android)
    cat "$TMP/b"/app-android.apk.part-* > prebuilt.apk
    want=$(awk '$2=="app-android.apk"{print $1}' "$TMP/b/SHA256SUMS")
    got=$(sha256sum prebuilt.apk | cut -d' ' -f1)
    [ "$want" = "$got" ] || { echo "APK checksum mismatch"; exit 1; } ;;
  ios)
    want=$(awk '$2=="app-ios-sim.tgz"{print $1}' "$TMP/b/SHA256SUMS")
    got=$(sha256sum "$TMP/b/app-ios-sim.tgz" | cut -d' ' -f1)
    [ "$want" = "$got" ] || { echo "iOS checksum mismatch"; exit 1; }
    rm -rf prebuilt-x prebuilt.app && mkdir prebuilt-x && tar xzf "$TMP/b/app-ios-sim.tgz" -C prebuilt-x
    APP=$(find prebuilt-x -maxdepth 2 -name '*.app' -type d | head -1)
    [ -n "$APP" ] || { echo "no .app in app-ios-sim.tgz"; exit 1; }
    mv "$APP" prebuilt.app ;;
  *) echo "usage: fetch_prebuilt.sh android|ios"; exit 2 ;;
esac

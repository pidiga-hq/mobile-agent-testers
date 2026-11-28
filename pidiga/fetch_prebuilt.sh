#!/usr/bin/env bash
# Downloads a prebuilt test build of the app from the PRIVATE builds repo, so the app's
# source is never checked out on this public repo's runners.
# Usage (as android_build / ios_build, runs inside app_dir):
#   bash "$GITHUB_WORKSPACE/pidiga/fetch_prebuilt.sh" android   -> prebuilt.apk
#   bash "$GITHUB_WORKSPACE/pidiga/fetch_prebuilt.sh" ios       -> prebuilt.app
# Env: PREBUILT_TOKEN (secret: fine-grained PAT, Contents read-only on the builds repo only)
#      PREBUILT_TAG   (optional repo variable; empty = latest release)
# Output goes to the encrypted build log only (the caller redirects it).
set -euo pipefail
: "${PREBUILT_TOKEN:?PREBUILT_TOKEN secret is not set}"
REPO=pidiga-hq/mobile-test-builds
TAG=${PREBUILT_TAG:-}
dl() { GH_TOKEN="$PREBUILT_TOKEN" gh release download ${TAG:+"$TAG"} -R "$REPO" -p "$1" -O "$2" --clobber; }
case "${1:-}" in
  android) dl 'app-android.apk' prebuilt.apk ;;
  ios)
    dl 'app-ios-sim.tgz' prebuilt-ios.tgz
    rm -rf prebuilt-x prebuilt.app && mkdir prebuilt-x && tar xzf prebuilt-ios.tgz -C prebuilt-x
    APP=$(find prebuilt-x -maxdepth 2 -name '*.app' -type d | head -1)
    [ -n "$APP" ] || { echo "no .app in app-ios-sim.tgz"; exit 1; }
    mv "$APP" prebuilt.app ;;
  *) echo "usage: fetch_prebuilt.sh android|ios"; exit 2 ;;
esac

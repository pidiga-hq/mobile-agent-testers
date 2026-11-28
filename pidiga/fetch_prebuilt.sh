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
why() {  # status codes only, into the encrypted build log
  for path in user "repos/$REPO" "repos/$REPO/releases/latest"; do
    code=$(curl -s -o /dev/null -w '%{http_code}' -H "Authorization: Bearer $PREBUILT_TOKEN" "https://api.github.com/$path")
    echo "access check: $path -> HTTP $code"
  done
  echo "401 = token invalid; 404 on repos/... = token lacks access (resource owner must be pidiga-hq, repo selected, org approval granted)"
}
dl() { GH_TOKEN="$PREBUILT_TOKEN" gh release download ${TAG:+"$TAG"} -R "$REPO" -p "$1" -O "$2" --clobber || { why; return 1; }; }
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

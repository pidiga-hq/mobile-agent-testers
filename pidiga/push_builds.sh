#!/usr/bin/env bash
# Replaces the "builds" branch of the PRIVATE builds repo with one commit holding the given
# binaries (APK split under GitHub's 100 MB file limit; no Git LFS, so no LFS bandwidth billing).
# The branch is force-pushed so the repo keeps only the latest build.
# Usage: bash pidiga/push_builds.sh <app-android.apk> <app-ios-sim.tgz> "<note>"
set -euo pipefail
abs() { echo "$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; }
APK=$(abs "$1"); IOS=$(abs "$2"); NOTE=${3:-}
REPO=pidiga-hq/mobile-test-builds
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
git init -q -b builds "$W"
split -b 45m "$APK" "$W/app-android.apk.part-"
cp "$IOS" "$W/app-ios-sim.tgz"
( cd "$W" && { shasum -a 256 "$APK" | awk '{print $1"  app-android.apk"}'; shasum -a 256 app-ios-sim.tgz; } > SHA256SUMS )
printf '%s\nbuilt %s\n' "$NOTE" "$(date -u +%FT%TZ)" > "$W/BUILD.txt"
git -C "$W" add -A
git -C "$W" -c user.email=sinu@pidiga.com -c user.name="Sinu" commit -qm "Test build: $NOTE"
git -C "$W" push -qf "git@github.com:$REPO.git" builds
echo "Pushed builds branch to $REPO ($NOTE)"

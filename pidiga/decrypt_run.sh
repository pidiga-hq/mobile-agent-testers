#!/usr/bin/env bash
# Decrypts the results-* artifacts of THIS run on the report job (key from the RESULTS_PRIVATE_KEY
# secret), the same way scripts/collect.sh does on a laptop. Prints nothing from inside them.
# Usage: bash pidiga/decrypt_run.sh <artifacts_dir> <out_dir>    Env: RESULTS_PRIVATE_KEY
set -euo pipefail
IN=$1; OUT=$2; mkdir -p "$OUT"
: "${RESULTS_PRIVATE_KEY:?RESULTS_PRIVATE_KEY secret missing}"
PRIV=$(mktemp); trap 'rm -f "$PRIV"' EXIT; chmod 600 "$PRIV"; printf '%s\n' "$RESULTS_PRIVATE_KEY" > "$PRIV"
n=0
for key in "$IN"/*/*.key.bin; do
  [ -f "$key" ] || continue
  name=$(basename "$key" .key.bin); dir=$(dirname "$key")
  pass=$(openssl pkeyutl -decrypt -inkey "$PRIV" -pkeyopt rsa_padding_mode:oaep -in "$key")
  echo "::add-mask::$pass"
  tgz=$(mktemp); openssl enc -d -aes-256-cbc -pbkdf2 -in "$dir/$name.tgz.enc" -pass "pass:$pass" -out "$tgz"
  # built by jobs that ran untrusted code: refuse escaping members and symlinks
  if tar tzf "$tgz" | grep -E '(^|/)\.\.(/|$)|^/' >/dev/null || tar tvzf "$tgz" | grep -E '^l' >/dev/null; then
    echo "::warning::skipped one archive (unsafe member)"; rm -f "$tgz"; continue
  fi
  mkdir -p "$OUT/$name"; tar xzf "$tgz" -C "$OUT/$name"; rm -f "$tgz"; n=$((n+1))
done
echo "Decrypted $n result archives"

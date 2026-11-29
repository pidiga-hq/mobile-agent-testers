#!/usr/bin/env bash
# Resets this run's test accounts through the qa-reset edge function (pidiga-backend), before any
# phone starts. Each suite job has its own account (slot), put into the suite's start state.
# The URL and token come from secrets; the public log gets only "N accounts reset".
# Env: QA_RESET_URL, QA_RESET_TOKEN, SLOTS ({"slots":[{"slot":1,"state":"new"},...]})
set -euo pipefail
: "${QA_RESET_URL:?QA_RESET_URL secret missing}" "${QA_RESET_TOKEN:?QA_RESET_TOKEN secret missing}" "${SLOTS:?}"
OUT=$(mktemp); trap 'rm -f "$OUT"' EXIT
CODE=$(curl -sS -o "$OUT" -w '%{http_code}' --max-time 140 -X POST "$QA_RESET_URL" \
  -H "x-qa-reset-token: $QA_RESET_TOKEN" -H "Content-Type: application/json" --data-binary "$SLOTS") || CODE=000
N=$(jq '.slots | length' <<<"$SLOTS")
if [ "$CODE" != 200 ]; then echo "::error::Test account reset failed (HTTP $CODE)"; exit 1; fi
BAD=$(jq '[.. | objects | select(has("ok") and .ok != true)] | length' "$OUT" 2>/dev/null || echo "?")
if [ "$BAD" != 0 ]; then echo "::error::$BAD of $N test accounts could not be reset"; exit 1; fi
echo "$N test accounts reset"

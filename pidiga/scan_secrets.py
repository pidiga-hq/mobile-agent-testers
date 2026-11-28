#!/usr/bin/env python3
"""Fails if a build contains a server-side secret. Prints only the kind and file, never the value.
Allowed: the Supabase anon key (role=anon), public URLs. Usage: scan_secrets.py <dir>"""
import base64, json, os, re, sys

PATTERNS = {
    "private key": rb"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "Anthropic key": rb"sk-ant-(?:api|oat)[0-9A-Za-z_-]{10,}",
    "OpenAI key": rb"sk-(?:proj-)?[A-Za-z0-9]{32,}",
    "AWS access key": rb"AKIA[0-9A-Z]{16}",
    "Stripe/Razorpay secret": rb"(?:sk_live_|rk_live_)[0-9A-Za-z]{10,}",
    "GitHub token": rb"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}",
    "Slack token": rb"xox[abpr]-[A-Za-z0-9-]{10,}",
    # standalone only: not inside base64 (PNG data) or a compiled symbol name
    "Meta token": rb"(?<![A-Za-z0-9+/_])EAA[A-Za-z0-9]{60,}",
    "Supabase service key name": b"service" + b"_role",   # split so this file does not match itself
}
JWT = re.compile(rb"eyJ[A-Za-z0-9_-]{10,}\.(eyJ[A-Za-z0-9_-]{10,})\.[A-Za-z0-9_-]{10,}")
bad = []
for root, _, files in os.walk(sys.argv[1]):
    for f in files:
        p = os.path.join(root, f)
        try:
            data = open(p, "rb").read()
        except OSError:
            continue
        for kind, rx in PATTERNS.items():
            if re.search(rx, data):
                bad.append((kind, p))
        for m in JWT.finditer(data):
            try:
                body = m.group(1) + b"=" * (-len(m.group(1)) % 4)
                role = json.loads(base64.urlsafe_b64decode(body)).get("role")
            except Exception:
                continue
            if role not in (None, "anon"):
                bad.append((f"JWT role={role}", p))
for kind, p in sorted(set(bad)):
    print(f"SECRET? {kind}: {p}")
if bad:
    sys.exit("Secret scan failed: not publishing")
print("Secret scan clean")

"""Pass/fail report of a suite run, posted to Slack.
Reads a decrypted run (<run>/<suite>-<platform>-<persona>/results/<persona>/{checks,findings}.json),
writes <run>/REPORT.md and posts a short version to SLACK_WEBHOOK_URL (never printed).
Prints only counts, safe for the public log.
Env: SLACK_WEBHOOK_URL, RUN_URL, APP_LABEL (what was built), TITLE (e.g. "Nightly").
Usage: python3 pidiga/report.py <decrypted_run_dir>"""
import json
import os
import sys
from collections import defaultdict
from pathlib import Path


ORDER = {"blocker": 0, "major": 1, "minor": 2, "cosmetic": 3}
ICON = {"pass": "✅", "fail": "❌", "blocked": "⛔", "skipped": "➖", "missing": "❔"}


def read(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def jobs(run):
    """One entry per job folder: suite, platform, persona, checks, findings."""
    out = []
    for d in sorted(p for p in Path(run).iterdir() if p.is_dir() and p.name != "enc"):
        parts = d.name.split("-")
        if len(parts) < 3:
            continue
        suite, platform, persona = parts[0], parts[1], "-".join(parts[2:])
        res = d / "results" / persona
        checks = read(res / "checks.json")
        findings = read(res / "findings.json") or {}
        out.append({"suite": suite, "platform": platform, "persona": persona,
                    "checks": checks if isinstance(checks, list) else None,
                    "issues": [i for i in findings.get("issues", []) if isinstance(i, dict)]
                    if isinstance(findings, dict) else []})
    return out


def verdict(job):
    if job["checks"] is None:
        return "missing"
    results = [str(c.get("result", "")).lower() for c in job["checks"] if isinstance(c, dict)]
    if not results:
        return "missing"
    if "fail" in results:
        return "fail"
    if "blocked" in results:
        return "blocked"
    return "pass"


def build(run):
    js = jobs(run)
    by_suite = defaultdict(list)
    for j in js:
        by_suite[j["suite"]].append(j)
    head = os.environ.get("TITLE", "QA run")
    app = os.environ.get("APP_LABEL", "")
    totals = defaultdict(int)
    lines, md = [], [f"# {head}", f"Build: {app}", "", "| Suite | Platform | Persona | Result | Checks |", "|---|---|---|---|---|"]
    failed_checks = []
    for suite, items in by_suite.items():
        cells = []
        for j in items:
            v = verdict(j)
            totals[v] += 1
            cs = [c for c in (j["checks"] or []) if isinstance(c, dict)]
            ok = sum(1 for c in cs if str(c.get("result", "")).lower() == "pass")
            cells.append(f"{j['platform']} {ICON[v]} {ok}/{len(cs)}")
            md.append(f"| {suite} | {j['platform']} | {j['persona']} | {v} | {ok}/{len(cs)} |")
            for c in cs:
                if str(c.get("result", "")).lower() in ("fail", "blocked"):
                    failed_checks.append(f"{suite}/{j['platform']} {c.get('id', '?')} "
                                         f"{c.get('result')}: {str(c.get('note', ''))[:140]}")
        worst = min((verdict(j) for j in items), key=lambda v: ["fail", "blocked", "missing", "pass"].index(v))
        lines.append(f"{ICON[worst]} *{suite}*  " + "   ".join(cells))
    issues = [dict(i, where=f"{j['suite']}/{j['platform']}") for j in js for i in j["issues"]]
    issues.sort(key=lambda i: ORDER.get(str(i.get("severity", "")).lower(), 9))
    top = [f"• [{i.get('severity', '?')}] {str(i.get('title', '?'))[:120]} ({i['where']})"
           for i in issues if ORDER.get(str(i.get("severity", "")).lower(), 9) <= 1][:8]

    summary = (f"*{head}*: {totals['pass']} passed, {totals['fail']} failed, "
               f"{totals['blocked']} blocked, {totals['missing']} no result, of {len(js)} jobs")
    text = [summary, f"Build: {app}" if app else "", "", *lines]
    if failed_checks:
        text += ["", "*Failed or blocked checks*", *[f"• {c}" for c in failed_checks[:15]]]
        if len(failed_checks) > 15:
            text.append(f"…and {len(failed_checks) - 15} more")
    if top:
        text += ["", f"*Top findings* ({len(issues)} in all)", *top]
    if os.environ.get("RUN_URL"):
        text += ["", f"Run: {os.environ['RUN_URL']}"]
    md += ["", "## Failed or blocked checks", *[f"- {c}" for c in failed_checks],
           "", "## Findings", *[f"- [{i.get('severity')}] {i.get('title')} ({i['where']}, {i.get('screen', '')})" for i in issues]]
    return "\n".join(t for t in text if t is not None), "\n".join(md), totals, len(js)


def post(url, text):
    """Slack mrkdwn as-is (the notify.py payload escapes it): links and bold kept."""
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps({"text": text}).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return 200 <= r.status < 300
    except Exception as e:  # noqa: BLE001
        print(f"Slack not posted ({type(e).__name__})", file=sys.stderr)
        return False


def main():
    run = sys.argv[1]
    text, md, totals, n = build(run)
    Path(run, "REPORT.md").write_text(md, encoding="utf-8")
    print(f"{n} jobs: {totals['pass']} passed, {totals['fail']} failed, {totals['blocked']} blocked, {totals['missing']} no result")
    url = os.environ.get("SLACK_WEBHOOK_URL", "").strip()
    if not url:
        print("No SLACK_WEBHOOK_URL secret: not posted")
        return 0
    if not url.startswith("https://hooks.slack.com/"):
        print("SLACK_WEBHOOK_URL is not a Slack webhook: not posted")
        return 1
    ok = post(url, text[:39000])
    print("Posted to Slack" if ok else "Slack post failed")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

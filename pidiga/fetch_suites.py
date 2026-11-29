"""Fetches this run's test suites from the QA test case manager (pidiga-backend qa-suites-export)
and writes them as suites/<key>.md, the format pidiga/suite_matrix.py reads.
Env: SUITES (as given: "signin,catalog", "nightly", "all" or "plan:<uuid>"), QA_REPORT_URL and
QA_REPORT_TOKEN (the export lives next to qa-report-ingest and takes the same token).
Prints keys and versions only. Writes to $GITHUB_OUTPUT: suites=<comma keys>, plan_id=<uuid or empty>,
suite_versions=<json>. On any failure it says so and leaves the repo's suites/ in place (fallback),
except for "plan:<uuid>", which only the manager can resolve."""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def out(**kv):
    path = os.environ.get("GITHUB_OUTPUT")
    lines = "".join(f"{k}={v}\n" for k, v in kv.items())
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(lines)
    else:
        sys.stdout.write(lines)


def main():
    suites = os.environ.get("SUITES", "").strip()
    url, token = os.environ.get("QA_REPORT_URL", ""), os.environ.get("QA_REPORT_TOKEN", "")
    export = url.replace("/qa-report-ingest", "/qa-suites-export")
    try:
        if not (export.startswith("https://") and token and export != url):
            raise RuntimeError("no manager settings")
        req = urllib.request.Request(export, data=json.dumps({"suites": suites}).encode(), method="POST",
                                     headers={"Content-Type": "application/json", "x-qa-report-token": token})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.loads(r.read())
    except urllib.error.HTTPError as e:
        msg = ""
        try:
            msg = json.loads(e.read()).get("error", "")
        except Exception:  # noqa: BLE001
            pass
        if e.code == 400:   # unknown suites: a real mistake, not an outage
            print(f"::error::{msg or 'The manager refused these suites'}")
            return 1
        data = None
        print(f"::warning::Test case manager unavailable (HTTP {e.code}): using the repo's suites/")
    except Exception as e:  # noqa: BLE001
        data = None
        print(f"::warning::Test case manager unavailable ({type(e).__name__}): using the repo's suites/")
    if data is None:
        if suites.startswith("plan:"):
            print("::error::A run plan needs the test case manager, which did not answer")
            return 1
        out(suites=suites, plan_id="", suite_versions="{}")
        return 0
    got = data.get("suites") or []
    if not got:
        print("::error::No enabled suites to run")
        return 1
    folder = ROOT / "suites"
    for old in folder.glob("*.md"):
        old.unlink()
    versions = {}
    for s in got:
        key = s["key"]
        if not re.fullmatch(r"[a-z0-9_]{2,40}", key):
            print("::error::Bad suite key from the manager")
            return 1
        (folder / f"{key}.md").write_text(s["markdown"], encoding="utf-8")
        versions[key] = s.get("version")
    if data.get("skipped"):
        print(f"Skipped (turned off): {', '.join(data['skipped'])}")
    print("Suites from the manager: " + ", ".join(f"{k} v{v}" for k, v in versions.items()))
    out(suites=",".join(versions), plan_id=data.get("plan_id") or "", suite_versions=json.dumps(versions))
    return 0


if __name__ == "__main__":
    sys.exit(main())

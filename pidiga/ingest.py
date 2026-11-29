"""Sends a suite run to the Orbit QA dashboard (pidiga-backend edge function qa-report-ingest).
  python3 pidiga/ingest.py --status running          # plan job: the run shows as running
  python3 pidiga/ingest.py <decrypted_run_dir>         # report job: full results + screenshots
Env: QA_REPORT_URL, QA_REPORT_TOKEN (secrets), GH_RUN_ID, RUN_URL, KIND (nightly|on_demand), SUITES,
     APP_REF, APP_COMMIT, MATRIX_ANDROID / MATRIX_IOS (the plan job's matrix JSON), STARTED_AT.
Prints only counts: the public log never sees results, URLs or the token."""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from io import BytesIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import report  # noqa: E402

MAX_SCREENS = 80


def now():
    return datetime.now(timezone.utc).isoformat()


def call(payload):
    # The backend updates only the keys sent and a null clears a stored value: drop empty ones
    payload = dict(payload, run={k: v for k, v in payload["run"].items() if v is not None})
    url, token = os.environ.get("QA_REPORT_URL", ""), os.environ.get("QA_REPORT_TOKEN", "")
    if not url.startswith("https://") or not token:
        print("No QA_REPORT_URL / QA_REPORT_TOKEN: dashboard not updated")
        return None
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-qa-report-token": token})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        print(f"Dashboard not updated (HTTP {e.code})")
    except Exception as e:  # noqa: BLE001
        print(f"Dashboard not updated ({type(e).__name__})")
    return None


def run_fields(status):
    ref = os.environ.get("APP_REF") or None
    try:
        versions = json.loads(os.environ.get("SUITE_VERSIONS") or "{}") or None
    except ValueError:
        versions = None
    return {"plan_id": os.environ.get("PLAN_ID") or None, "suite_versions": versions,"gh_run_id": int(os.environ["GH_RUN_ID"]), "kind": os.environ.get("KIND", "on_demand"),
            "suites": os.environ.get("SUITES", ""), "app_ref": ref,
            "app_commit": os.environ.get("APP_COMMIT") or None, "status": status,
            "started_at": os.environ.get("STARTED_AT") or None, "run_url": os.environ.get("RUN_URL")}


def matrix_rows():
    rows = {}
    for key in ("MATRIX_ANDROID", "MATRIX_IOS"):
        try:
            for r in json.loads(os.environ.get(key) or "[]"):
                if r.get("run_id"):
                    rows[r["run_id"]] = r
        except ValueError:
            pass
    return rows


def shrink(png):
    """Screenshots at most ~900 px tall, still PNG, so a run stays a few MB."""
    try:
        from PIL import Image
        im = Image.open(BytesIO(png))
        if im.height > 900:
            im = im.resize((round(im.width * 900 / im.height), 900))
        out = BytesIO()
        im.convert("RGB").save(out, "PNG", optimize=True)
        return out.getvalue()
    except Exception:  # noqa: BLE001  (no Pillow or odd file: send as is)
        return png


def text(p):
    try:
        return p.read_text(encoding="utf-8")[:200000]
    except OSError:
        return None


def full(run):
    rows, jobs, files = matrix_rows(), [], {}
    for j in report.jobs(run):
        key = f"{j['suite']}-{j['platform']}-{j['persona']}"
        base = Path(run) / key / "results"
        res = base / j["persona"]
        out = report.read(base / "agent-output.json") or {}
        findings = report.read(res / "findings.json") or {}
        cs = [c for c in (j["checks"] or []) if isinstance(c, dict)]
        screens = sorted(p.name for p in res.glob("[0-9][0-9].png"))[:MAX_SCREENS]
        for name in screens:
            files[f"{key}/{name}"] = res / name
        m = rows.get(key, {})
        jobs.append({
            "run_key": key, "suite": j["suite"], "platform": j["platform"], "persona": j["persona"],
            "device": m.get("device") or m.get("simulator"), "locale": m.get("locale"),
            "slot": int(m["slot"]) if str(m.get("slot", "")).isdigit() else None,
            "suite_version": int(m["suite_version"]) if str(m.get("suite_version", "")).isdigit() else None,
            "verdict": report.verdict(j),
            "checks_passed": sum(1 for c in cs if str(c.get("result", "")).lower() == "pass"),
            "checks_total": len(cs),
            "score": findings.get("score") if isinstance(findings, dict) else None,
            "turns": out.get("num_turns"), "cost_usd": out.get("total_cost_usd"),
            "report_md": text(res / "report.md"),
            "checks": [{"check_id": str(c.get("id", "")), "result": str(c.get("result", "")).lower(),
                        "note": str(c.get("note", ""))[:1000]} for c in cs],
            "findings": [{"severity": str(i.get("severity", "")).lower(), "title": str(i.get("title", ""))[:500],
                          "screen": str(i.get("screen", ""))[:200], "detail": str(i.get("detail") or i.get("description") or "")[:4000],
                          "screenshot": i.get("screenshot") if isinstance(i.get("screenshot"), str) else None}
                         for i in j["issues"]],
            "screens": screens})
    v = [x["verdict"] for x in jobs]
    status = "error" if not jobs else ("passed" if all(x == "pass" for x in v) else "failed")
    costs = [x["cost_usd"] for x in jobs if isinstance(x["cost_usd"], (int, float))]
    run_row = dict(run_fields(status), finished_at=now(), jobs_total=len(jobs),
                   passed=v.count("pass"), failed=v.count("fail"), blocked=v.count("blocked"),
                   missing=v.count("missing"), findings_total=sum(len(x["findings"]) for x in jobs),
                   cost_usd=round(sum(costs), 2) if costs else None,
                   report_md=text(Path(run) / "REPORT.md"), summary_md=text(Path(run) / "SUMMARY.md"))
    payload = {"run": run_row, "jobs": jobs}
    mdir = Path(os.environ.get("MAP_DIR", ""))
    if os.environ.get("MAP_DIR") and mdir.is_dir():
        mf = sorted(p.relative_to(mdir).as_posix() for p in mdir.rglob("*") if p.is_file())[:600]
        payload["map_files"] = mf
        for rel in mf:
            files[f"_map/{rel}"] = mdir / rel
    return payload, files


TYPES = {".png": "image/png", ".html": "text/html", ".js": "text/javascript", ".css": "text/css",
         ".json": "application/json", "": "application/json"}   # api/run has no extension


def main():
    if not os.environ.get("QA_REPORT_URL") or not os.environ.get("QA_REPORT_TOKEN"):
        print("No QA_REPORT_URL / QA_REPORT_TOKEN: dashboard not updated")
        return 0
    if sys.argv[1:] == ["--status", "running"]:
        res = call({"run": dict(run_fields("running"), started_at=os.environ.get("STARTED_AT") or now())})
        print("Dashboard: run marked running" if res else "")
        return 0
    payload, files = full(sys.argv[1])
    res = call(payload)
    if not res:
        return 0
    ups, sent, map_sent = res.get("uploads") or {}, 0, 0
    from concurrent.futures import ThreadPoolExecutor

    def put(item):
        key, path = item
        url = ups.get(key)
        if not url:
            return key, False
        is_map = key.startswith("_map/")
        body = path.read_bytes() if is_map else shrink(path.read_bytes())   # map PNGs are shrunk already
        kind = TYPES.get(path.suffix.lower(), "application/octet-stream")
        req = urllib.request.Request(url, data=body, method="PUT",
                                     headers={"Content-Type": kind, "x-upsert": "true"})
        for _ in range(3):
            try:
                with urllib.request.urlopen(req, timeout=60):
                    return key, True
            except Exception:  # noqa: BLE001
                continue
        return key, False

    with ThreadPoolExecutor(8) as pool:
        for key, ok in pool.map(put, files.items()):
            if ok and key.startswith("_map/"):
                map_sent += 1
            elif ok:
                sent += 1
    shots = sum(1 for k in files if not k.startswith("_map/"))
    print(f"Dashboard: {len(payload['jobs'])} jobs, {sent}/{shots} screenshots sent")
    if payload.get("map_files"):
        total = len(payload["map_files"])
        if map_sent == total:
            done = dict(run_fields(payload["run"]["status"]), map_ready=True)
            done.pop("started_at", None)
            print("Dashboard: app map ready" if call({"run": done}) else "Dashboard: app map not marked ready")
        else:
            print(f"Dashboard: app map incomplete ({map_sent}/{total} files), not marked ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())

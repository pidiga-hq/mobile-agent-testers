"""Job matrix for a suite run: one row per (suite, platform), each with its own pool account.
Env: SUITES   comma-separated suite ids from suites/*.md, "nightly" = every suite with nightly: true,
              "all" = every suite. Unknown ids fail.
     ANDROID_PERSONAS / IOS_PERSONAS  personas to rotate through (comma-separated ids from
              personas.json; empty or "pidiga" = the personas tagged pidiga)
     PLATFORMS optional filter: android, ios or android,ios
Prints android=<json>, ios=<json> and slots=<json> lines for $GITHUB_OUTPUT.
Each row is the scripts/matrix.py row of its persona plus suite, start, slot, run_id, model."""
import json
import os
import subprocess
import sys
from pathlib import Path

POOL = 24
ROOT = Path(__file__).resolve().parent.parent


def front(path):
    """The key: value header between the first two '---' lines of a suite file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise SystemExit(f"{path.name}: missing the --- header")
    meta = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return meta
        key, _, value = line.partition(":")
        meta[key.strip()] = value.split("#", 1)[0].strip()
    raise SystemExit(f"{path.name}: header not closed with ---")


def suites():
    out = {}
    for p in sorted((ROOT / "suites").glob("*.md")):
        m = front(p)
        sid = m.get("id") or p.stem
        if sid != p.stem:
            raise SystemExit(f"{p.name}: id {sid!r} must match the file name")
        if m.get("start") not in ("new", "store", "onboarded"):
            raise SystemExit(f"{p.name}: start must be new, store or onboarded")
        m["platforms"] = [x.strip() for x in m.get("platforms", "android,ios").split(",") if x.strip()]
        out[sid] = m
    return out


def persona_rows(ids, platform):
    """scripts/matrix.py rows (device settings) for these personas, in order."""
    env = dict(os.environ, PERSONAS=",".join(ids), PLATFORM=platform)
    line = subprocess.run([sys.executable, str(ROOT / "scripts/matrix.py")], env=env, cwd=ROOT,
                          check=True, capture_output=True, text=True).stdout.strip()
    return json.loads(line.split("=", 1)[1])


def main():
    all_suites = suites()
    want = [s.strip() for s in os.environ.get("SUITES", "").split(",") if s.strip()]
    if want == ["nightly"]:
        want = [k for k, m in all_suites.items() if m.get("nightly", "").lower() == "true"]
    elif want == ["all"]:
        want = list(all_suites)
    unknown = [s for s in want if s not in all_suites]
    if unknown:
        raise SystemExit(f"Unknown suites: {unknown}. Known: {', '.join(all_suites)}")
    only = {p.strip() for p in os.environ.get("PLATFORMS", "").split(",") if p.strip()} or {"android", "ios"}

    personas = json.load(open(ROOT / "personas.json", encoding="utf-8"))
    rows = {"android": [], "ios": []}
    pool = {}
    for platform in rows:
        given = [p.strip() for p in os.environ.get(f"{platform.upper()}_PERSONAS", "").split(",")
                 if p.strip() and p.strip() not in ("none", "pidiga")]   # "pidiga" = the pidiga-tagged personas
        ids = given or [p["id"] for p in personas
                        if p.get("platform") == platform and "pidiga" in p.get("tags", [])]
        if not ids:
            ids = [p["id"] for p in personas if p.get("platform") == platform][:2]
        pool[platform] = persona_rows(ids, platform)

    slots, n = [], 0
    for sid in want:
        m = all_suites[sid]
        for platform in ("android", "ios"):
            if platform not in m["platforms"] or platform not in only:
                continue
            n += 1
            if n > POOL:
                raise SystemExit(f"More than {POOL} jobs: pick fewer suites or one platform")
            choice = pool[platform][(len(rows[platform])) % len(pool[platform])]
            row = dict(choice, suite=sid, start=m["start"], slot=f"{n:02d}",
                       run_id=f"{sid}-{platform}-{choice['persona']}", model=m.get("model", ""),
                       suite_version=m.get("version", ""))
            rows[platform].append(row)
            slots.append({"slot": n, "state": m["start"]})
    for platform, r in rows.items():
        print(f"{platform}=" + json.dumps(r, ensure_ascii=False))
    print("slots=" + json.dumps({"slots": slots}))
    print(f"jobs={n}")


if __name__ == "__main__":
    main()

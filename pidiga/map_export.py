"""Exports a decrypted Pidiga run as the static app map, for PRIVATE hosting only (Supabase Storage,
served by Orbit to super admins in a sandbox). scripts/dashboard.py --export refuses real runs because
its export is meant for public hosting; this calls the same export function and relabels the run.
Screenshots are shrunk (<= 900 px tall) so a nightly map stays small. trace.params.json (typed
texts) is never copied by the export.
Usage: python3 pidiga/map_export.py <decrypted run dir> <out dir> [--title "Nightly QA, 29 Nov"]
Prints the number of files, nothing from inside them."""
import argparse
import json
import re
import sys
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import dashboard  # noqa: E402


def shrink(path):
    try:
        from PIL import Image
        im = Image.open(path)
        if im.height > 900:
            im = im.resize((round(im.width * 900 / im.height), 900))
            buf = BytesIO()
            im.convert("RGB").save(buf, "PNG", optimize=True)
            path.write_bytes(buf.getvalue())
    except Exception:  # noqa: BLE001  (no Pillow or odd file: keep as is)
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("out")
    ap.add_argument("--title", default="Pidiga QA run")
    a = ap.parse_args()
    run_dir, out = Path(a.run), Path(a.out)
    if not dashboard.find_traces(run_dir):
        print("No traces in this run: no map")
        return 0
    dashboard.export([run_dir], out)
    for name in ("run", "run.json"):
        p = out / "api" / name
        data = json.loads(p.read_text(encoding="utf-8"))
        data.update({"run": a.title, "appName": "Pidiga seller app"})
        data.pop("demoNote", None)
        p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    # The static export is built for the public demo: drop its "Run it on your app" link
    html = out / "index.html"
    page = html.read_text(encoding="utf-8")
    page = re.sub(r'<a class="demo-note"[^>]*>.*?</a>', '<span id="demo-note" hidden></span>', page, flags=re.S)  # app.js looks it up
    html.write_text(page, encoding="utf-8")
    for png in out.glob("screens/**/*.png"):
        shrink(png)
    files = [p for p in out.rglob("*") if p.is_file()]
    print(f"Map: {len(files)} files, {sum(p.stat().st_size for p in files) // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())

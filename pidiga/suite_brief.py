"""Writes briefs/run.md for one matrix row: the suite base brief, the suite file, and the slot.
Env: SUITE (suite id), SLOT (two digits), PLATFORM. Usage: python3 pidiga/suite_brief.py"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
suite, slot, platform = os.environ["SUITE"], os.environ["SLOT"], os.environ.get("PLATFORM", "")
if not re.fullmatch(r"[a-z0-9_]+", suite) or not re.fullmatch(r"\d{2}", slot):
    raise SystemExit("bad SUITE or SLOT")
base = (ROOT / "briefs/pidiga-suite.md").read_text(encoding="utf-8")
body = (ROOT / "suites" / f"{suite}.md").read_text(encoding="utf-8")
turns = re.search(r"^turns:\s*(\d+)", body, re.M)
budget = f"Budget: about {turns.group(1)} actions for this suite (this replaces the brief's budget).\n" if turns else ""
(ROOT / "briefs/run.md").write_text(
    f"{base}\n---\n\n# Your slot: {slot}\nPlatform: {platform}. Use the test e-mail of slot {slot} "
    f"from briefs/private.md.\n{budget}\n# Your suite\n\n{body}", encoding="utf-8")
print(f"Brief for suite {suite}, slot {slot}")

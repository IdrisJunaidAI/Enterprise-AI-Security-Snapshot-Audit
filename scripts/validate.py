"""Validate deliverables without third party dependencies."""
import json
import re
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
for heading in ("Executive summary", "System description", "Threat matrix", "Works cited"):
    assert f"## {heading}" in readme, f"Missing section: {heading}"
bom = json.loads((root / "ai_bom.json").read_text(encoding="utf-8"))
for key in ("name", "provider", "version", "source", "deployment"):
    assert bom["model"][key], key
assert len(bom["data_sources"]) >= 1
assert all(s["name"] and s["provenance"] for s in bom["data_sources"])
controls = bom["security_controls"]
ids = {c["id"] for c in controls}
assert len(ids) == len(controls) >= 2
assert all(c["description"] and c["verification"] and c["owner"] for c in controls)
categories = {"Evasion", "Poisoning", "Privacy compromise", "Misuse"}
assert {t["nist_category"] for t in bom["threats"]} == categories
assert len({t["id"] for t in bom["threats"]}) == len(bom["threats"])
for t in bom["threats"]:
    assert 1 <= t["likelihood"] <= 3 and 1 <= t["impact"] <= 3
    assert t["score"] == t["likelihood"] * t["impact"]
    assert t["control_ids"] and set(t["control_ids"]) <= ids
    assert f'| {t["id"]} |' in readme
with ZipFile(root / "presentation" / "AI_Security_Audit.pptx") as deck:
    assert deck.testzip() is None
    assert len([n for n in deck.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]) == 5
assert (root / ".github/workflows/lint.yml").is_file()
print("PASS: README, AI BOM, threat mappings, control references, five slides and workflow file.")

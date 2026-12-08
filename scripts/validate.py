"""Check agents, the /audit command, references, manifests and the deck builder.
Run: python scripts/validate.py   (exit code 1 on any problem)"""
import json, re, subprocess, sys, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWN_TOOLS = {"Read", "Write", "Edit", "Glob", "Grep", "Bash", "WebSearch", "WebFetch"}
KNOWN_MODELS = {"opus", "sonnet", "haiku", "inherit"}
EXPECTED = {
    "audit-planner": [
        "audit/01-plan.md",
        "risk and control matrix",
        "COSO",
        "PBC",
        "PLAN: READY"
    ],
    "controls-tester": [
        "audit/02-testing.md",
        "design",
        "operating effectiveness",
        "sample",
        "TESTING: COMPLETE"
    ],
    "audit-analytics": [
        "audit/03-analytics.md",
        "full population",
        "duplicate",
        "Benford",
        "ANALYTICS: COMPLETE"
    ],
    "it-auditor": [
        "audit/04-itgc.md",
        "segregation of duties",
        "change management",
        "read-only",
        "ITGC: EFFECTIVE",
        "ITGC: DEFICIENT"
    ],
    "fraud-examiner": [
        "audit/05-fraud-review.md",
        "red flag",
        "presumption of innocence",
        "escalate",
        "FRAUD: NO INDICATORS",
        "FRAUD: INDICATORS FOUND"
    ],
    "audit-reporter": [
        "audit/06-report.md",
        "Condition",
        "Criteria",
        "Cause",
        "build_deck.py",
        "AUDIT REPORT: READY"
    ]
}
REFS = ["audit-standards.md", "analytics-tests.md", "slide-standards.md"]
errors = []


def frontmatter(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        errors.append(f"{path.name}: missing frontmatter"); return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1); meta[k.strip()] = v.strip()
    return meta, m.group(2)


agents = sorted((ROOT / "agents").glob("*.md"))
names = set()
for p in agents:
    meta, body = frontmatter(p)
    for field in ("name", "description", "model"):
        if not meta.get(field): errors.append(f"{p.name}: missing '{field}'")
    names.add(meta.get("name"))
    if meta.get("name") != p.stem: errors.append(f"{p.name}: name must match file name")
    if "tools" in meta:  # omitted = inherit every tool, including connectors
        bad = {t.strip() for t in meta["tools"].split(",")} - KNOWN_TOOLS
        if bad: errors.append(f"{p.name}: unknown tools {bad}")
    if meta.get("model") not in KNOWN_MODELS: errors.append(f"{p.name}: unknown model {meta.get('model')}")
    for needle in EXPECTED.get(p.stem, []):
        if needle.lower() not in (body + meta.get("description", "")).lower():
            errors.append(f"{p.name}: must mention '{needle}'")
missing = set(EXPECTED) - names
if missing: errors.append(f"missing agents: {missing}")

_, cmd = frontmatter(ROOT / "commands" / "audit.md")
if "$ARGUMENTS" not in cmd: errors.append("audit.md: must use $ARGUMENTS")
for n in EXPECTED:
    if f"`{n}`" not in cmd: errors.append(f"audit.md: never calls agent '{n}'")
for gate in ("GATE 1", "GATE 2"):
    if gate not in cmd: errors.append(f"audit.md: missing {gate}")

for j in (ROOT / ".claude-plugin").glob("*.json"):
    try: json.loads(j.read_text(encoding="utf-8"))
    except Exception as e: errors.append(f"{j.name}: invalid JSON ({e})")
for ref in REFS:
    if not (ROOT / "reference" / ref).exists(): errors.append(f"reference/{ref} missing")
for doc in ("docs/playbook.md", "README.md"):
    if not (ROOT / doc).exists(): errors.append(f"{doc} missing")

try:
    import pptx  # noqa: F401
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "t.pptx"
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_deck.py"),
                            str(ROOT / "examples" / "sample-deck.json"), "-o", str(out), "--strict"],
                           capture_output=True, text=True)
        if r.returncode: errors.append("build_deck.py failed on the sample:\n" + r.stdout + r.stderr)
        else:
            with zipfile.ZipFile(out) as z:
                frac = [n for n in z.namelist() if n.endswith(".xml")
                        and re.search(r'(?:x|y|cx|cy)="-?\d+\.\d+"', z.read(n).decode("utf-8"))]
            if frac: errors.append(f"fractional EMU values (PowerPoint will refuse the file): {frac[:3]}")
except ImportError:
    print("note: python-pptx not installed, deck build check skipped (pip install python-pptx)")

if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print(f"OK: {len(agents)} agents, 1 command, {len(REFS)} references, manifests valid, sample deck builds clean")

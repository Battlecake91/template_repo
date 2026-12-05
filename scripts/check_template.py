#!/usr/bin/env python3
"""Check local Markdown links and required template structure (stdlib only)."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md", "README.md", "TODO.md", "CHANGELOG.md",
    "docs/DEVELOPMENT_CONTRACT.md", "docs/PROJECT_RULES.md", "docs/STATUS.md",
    "docs/work-in-progress/README.md",
    *[f"docs/development/{name}.md" for name in
      ("WORKFLOW", "DOCUMENTATION", "HANDOFF", "TESTING", "GIT", "SECURITY", "DEPLOYMENT")],
    *[f"docs/profiles/{name}.md" for name in
      ("EMBEDDED", "DOCKER", "SYSTEMD", "HARDWARE_DRIVER", "DATABASE", "WEB_GUI", "LLM_AGENT")],
]
errors = []
for name in REQUIRED:
    if not (ROOT / name).is_file():
        errors.append(f"Missing required file: {name}")
agents = ROOT / "AGENTS.md"
if agents.is_file() and len(agents.read_text(encoding="utf-8").splitlines()) > 250:
    errors.append("AGENTS.md exceeds 250 lines")
for path in ROOT.rglob("*.md"):
    if ".git" in path.relative_to(ROOT).parts:
        continue
    for target in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
        if target.startswith("#") or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
            continue
        target = target.split("#", 1)[0]
        if target and not (path.parent / target).exists():
            errors.append(f"{path.relative_to(ROOT)}: missing link {target}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print("PASS: required files, AGENTS.md line limit, local Markdown links")

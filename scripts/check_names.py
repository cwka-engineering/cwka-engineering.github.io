"""Fail the build if a published page names a staff member instead of a role.

Add a name to NAMES when someone joins. Company names (e.g. Complete.net) are fine.
"""
import pathlib
import re
import sys

NAMES = [
    "Angel", "Atabak", "Atchley", "Bruce", "Caleb", "Dobson", "Duncan", "Eren",
    "Fernando", "Marhoover", "Patrick", "Saucedo", "Skulski", "Standridge",
    "Trevor", "Youngju",
]
SKIP_DIRS = {".git", ".github", ".claude", "_site", "chatbot-worker", "ingest",
             "node_modules", "scripts", "vendor", "docs"}
SKIP_FILES = {"README.md"}
SUFFIXES = {".md", ".html", ".yml", ".yaml"}

root = pathlib.Path(__file__).resolve().parent.parent
pattern = re.compile(r"\b(" + "|".join(NAMES) + r")\b")
found = []
for path in sorted(root.rglob("*")):
    rel = path.relative_to(root)
    if (path.suffix not in SUFFIXES or SKIP_DIRS.intersection(rel.parts[:-1])
            or rel.name in SKIP_FILES or not path.is_file()):
        continue
    for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        match = pattern.search(line)
        if match:
            found.append(f"{rel.as_posix()}:{number}: {match.group(0)}")

if found:
    print("Pages should name a role, not a person:")
    print("\n".join(found))
    sys.exit(1)
print("No staff names on published pages.")

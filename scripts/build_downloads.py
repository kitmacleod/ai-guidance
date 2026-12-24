"""Check the guides and build the files people download from the site.

Quarto runs this before each render. For every guide it writes a Word copy,
a plain text copy and a skill .zip to downloads/. It stops the build if a
guide is too long, has drifted from the shared ground rules, or has no entry
for its version in the shared changelog.
"""
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "downloads"
MAX_CHARS = 8000  # Microsoft's limit for Agent Builder instructions
RULES = (ROOT / "shared/ground-rules.md").read_text(encoding="utf-8").strip()
CHANGELOG = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
CHECKS = ROOT / "shared/environmental-data-checks.md"
NO_SHARED_RULES = {"share-experience"}  # an interviewer needs different rules
USES_CHECKS = {"review-evidence", "check-analysis", "design-data-system"}


def field(text, name):
    match = re.search(rf'^{name}: *"?(.*?)"? *$', text, re.M)
    if not match:
        sys.exit(f"Missing '{name}' in page header")
    return match.group(1)


def word_copy(source, target):
    subprocess.run(
        ["quarto", "pandoc", str(source), "-o", str(target)], check=True
    )


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    problems = []
    for page in sorted(ROOT.glob("guides/*/index.qmd")):
        guide, name = page.parent, page.parent.name
        header = page.read_text(encoding="utf-8")
        source = guide / "instructions.md"
        text = source.read_text(encoding="utf-8")
        if len(text) > MAX_CHARS:
            problems.append(f"{name}: {len(text)} characters, limit {MAX_CHARS}")
        if name not in NO_SHARED_RULES and RULES not in text:
            problems.append(f"{name}: ground rules differ from shared/ground-rules.md")
        version = field(header, "guide-version")
        if f'<a id="{name}-{version}"></a>' not in CHANGELOG:
            problems.append(f"{name}: no CHANGELOG.md entry for version {version}")

        word_copy(source, OUT / f"{name}.docx")
        (OUT / f"{name}.txt").write_text(text, encoding="utf-8")

        extras = sorted((guide / "files").glob("*"))
        if name in USES_CHECKS:
            extras.append(CHECKS)
        for extra in extras:
            if extra.suffix == ".md":
                word_copy(extra, OUT / f"{extra.stem}.docx")
        front = (
            f"---\nname: {name}\n"
            f"description: {field(header, 'skill-description')}\n---\n\n"
        )
        with zipfile.ZipFile(OUT / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("SKILL.md", front + text)
            for extra in extras:
                z.write(extra, extra.name)
    if problems:
        sys.exit("\n".join(problems))


main()

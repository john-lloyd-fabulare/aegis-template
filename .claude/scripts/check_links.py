"""Report wikilinks that resolve to no file, frontmatter included.

Usage:
  python .claude/scripts/check_links.py FILE [FILE ...]
  python .claude/scripts/check_links.py --since 1     # files changed in the last N days

Checks raw/ and wiki/ files. Links inside code spans and fences are skipped.
Exit code 1 if any link is unresolved, so a broken ingest cannot pass silently.

Why: web-clipper transcripts carry `author: "[[Channel]]"` in frontmatter.
With no page of that name, Obsidian shows a ghost node, and an ingest can pass
every other check while leaving dozens of them.
"""
import glob
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)

names = set()
for f in glob.glob("**/*", recursive=True):
    if f.startswith((".git", "Projects")) or not os.path.isfile(f):
        continue
    b = os.path.basename(f)
    names.add(b.lower())
    if b.endswith(".md"):
        names.add(b[:-3].lower())

args = sys.argv[1:]
if args[:1] == ["--since"]:
    cut = time.time() - float(args[1]) * 86400
    files = [f for f in glob.glob("raw/**/*.md", recursive=True) + glob.glob("wiki/**/*.md", recursive=True)
             if os.path.getmtime(f) > cut and not f.endswith(("log.md", "decisions.md", "index.md"))]
else:
    files = args

bad = 0
for f in files:
    t = open(f, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = re.sub(r"`[^`\n]*`", "", t)
    for m in re.findall(r"\[\[([^\]|#]+)", t):
        n = m.strip().replace("\\", "").split("/")[-1]
        if n.lower() not in names and n.lower().removesuffix(".md") not in names:
            print(f"UNRESOLVED  {f}  ->  [[{n}]]")
            bad += 1
print(f"{len(files)} files checked, {bad} unresolved links")
sys.exit(1 if bad else 0)

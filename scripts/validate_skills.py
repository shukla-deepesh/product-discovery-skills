#!/usr/bin/env python3
"""Validate every skill in this repository.

Checks each skills/<name>/SKILL.md for:
  - YAML frontmatter between '---' lines, with name, description and license
  - name: lowercase letters, digits and hyphens, at most 64 characters, equal to the folder name
  - description: present, at most 1024 characters, no angle brackets
  - body: at most MAX_BODY_LINES lines
  - relative Markdown links resolve to existing files
Optionally scans every text file for terms listed in a banned-terms file (whole words, case-insensitive).

Usage: python3 scripts/validate_skills.py [repo_root] [--banned-terms FILE]
The banned-terms file is optional and should live outside the repository.
Exit code 0 when every check passes, 1 otherwise. Standard library only.
"""
import os
import re
import sys

MAX_BODY_LINES = 400
MAX_DESCRIPTION = 1024
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REQUIRED_KEYS = ("name", "description", "license")
def load_banned_terms(path):
    """Banned terms come from a plain-text file you keep outside the repository (one term per line,
    '#' starts a comment), so organisation or project names never need to be committed."""
    if not path:
        return []
    with open(path, encoding="utf-8") as f:
        return [ln.strip() for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
TEXT_EXT = {".md", ".py", ".txt", ".yml", ".yaml", ".json", ""}
SKIP_DIRS = {".git", "__pycache__"}
SKIP_FILES = {"LICENSE"}  # standard licence text is kept verbatim
SELF = os.path.abspath(__file__)


def parse_frontmatter(text):
    """Return (dict of top-level keys, body) or (None, text). Handles 'key: value' and nested blocks."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.startswith((" ", "\t")):
            continue
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    return meta, m.group(2)


def check_skill(folder, path, errors):
    text = open(path, encoding="utf-8").read()
    meta, body = parse_frontmatter(text)
    where = os.path.relpath(path)
    if meta is None:
        errors.append(f"{where}: no YAML frontmatter")
        return
    for k in REQUIRED_KEYS:
        if not meta.get(k):
            errors.append(f"{where}: frontmatter is missing '{k}'")
    name = meta.get("name", "")
    if name and not NAME_RE.match(name):
        errors.append(f"{where}: name '{name}' must be lowercase letters, digits and hyphens")
    if len(name) > 64:
        errors.append(f"{where}: name is longer than 64 characters")
    if name and name != os.path.basename(folder):
        errors.append(f"{where}: name '{name}' does not match folder '{os.path.basename(folder)}'")
    desc = meta.get("description", "")
    if len(desc) > MAX_DESCRIPTION:
        errors.append(f"{where}: description is {len(desc)} characters (max {MAX_DESCRIPTION})")
    if "<" in desc or ">" in desc:
        errors.append(f"{where}: description contains angle brackets")
    n = len(body.splitlines())
    if n > MAX_BODY_LINES:
        errors.append(f"{where}: body is {n} lines (max {MAX_BODY_LINES})")
    for target in re.findall(r"\]\(([^)#\s]+)", text):
        if re.match(r"^[a-z]+:", target):
            continue
        if not os.path.exists(os.path.join(folder, target)):
            errors.append(f"{where}: link to '{target}' does not resolve")


def scan_banned(root, terms, errors):
    patterns = [(t, re.compile(r"\b" + re.escape(t) + r"\b", re.I)) for t in terms]
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            p = os.path.join(d, f)
            if os.path.abspath(p) == SELF or f in SKIP_FILES or os.path.splitext(f)[1] not in TEXT_EXT:
                continue
            try:
                lines = open(p, encoding="utf-8").read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for i, line in enumerate(lines, 1):
                for term, rx in patterns:
                    if rx.search(line):
                        errors.append(f"{os.path.relpath(p, root)}:{i}: banned term '{term}'")


def main():
    args = sys.argv[1:]
    banned_file = None
    if "--banned-terms" in args:
        i = args.index("--banned-terms")
        if i + 1 >= len(args):
            print("ERROR --banned-terms needs a file path")
            return 1
        banned_file = args[i + 1]
        del args[i:i + 2]
    root = os.path.abspath(args[0] if args else os.path.join(os.path.dirname(SELF), ".."))
    skills_dir = os.path.join(root, "skills")
    errors = []
    folders = sorted(os.path.join(skills_dir, d) for d in os.listdir(skills_dir)
                     if os.path.isdir(os.path.join(skills_dir, d))) if os.path.isdir(skills_dir) else []
    if not folders:
        errors.append("no skill folders found under skills/")
    for folder in folders:
        path = os.path.join(folder, "SKILL.md")
        if not os.path.isfile(path):
            errors.append(f"{os.path.relpath(folder, root)}: SKILL.md is missing")
            continue
        check_skill(folder, path, errors)
    try:
        terms = load_banned_terms(banned_file)
    except OSError as e:
        print(f"ERROR cannot read banned-terms file: {e}")
        return 1
    scan_banned(root, terms, errors)
    for e in errors:
        print("ERROR", e)
    print(f"{len(folders)} skill(s) checked, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

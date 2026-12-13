#!/usr/bin/env python3
"""List the strings of Frappe Flow's screens that the shipped file does not translate.

Flow's chat (the frappe.flow.chat island) is built from flow/frontend and flow/harness/ui/core
in the frappe repository. Its strings go through `__()` but are not in frappe's POT, so a
Frappe update can add screen text that no PO pass ever sees. Run this against the frappe
checkout of the bench after an update; add what it lists to translations/frappe_flow/
version-16/ja.csv and rebuild.

Usage:
    python3 scripts/flow-strings.py --frappe ../frappe               # list untranslated
    python3 scripts/flow-strings.py --frappe ../frappe --check       # exit 1 if any
    python3 scripts/flow-strings.py --frappe ../frappe --csv out.csv # as rows to fill in
"""

from __future__ import annotations

import argparse
import csv
import glob
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHIPPED = os.path.join(REPO, "frappe_japanese_translations", "translations", "ja.csv")
JS = re.compile(r"""__\(\s*(["'`])((?:\\.|(?!\1).)*)\1""")
KEPT = {"DocType", "URL"}  # the same in Japanese; the build drops rows that change nothing
PY = re.compile(r"""(?<![\w.])_\(\s*(["'])((?:\\.|(?!\1).)*)\1""")


def unescape(s: str) -> str:
	return s.replace("\\'", "'").replace('\\"', '"').replace("\\n", "\n")


def strings(frappe: str) -> dict[str, str]:
	found: dict[str, str] = {}
	roots = [
		(os.path.join(frappe, "flow", "frontend", "src"), (".vue", ".js", ".ts"), JS),
		(os.path.join(frappe, "flow", "harness", "ui", "core", "src"), (".vue", ".js", ".ts"), JS),
		(os.path.join(frappe, "frappe", "flow"), (".py",), PY),
	]
	for root, exts, pattern in roots:
		for path in sorted(glob.glob(os.path.join(root, "**", "*"), recursive=True)):
			if not path.endswith(exts) or "node_modules" in path or "/test" in path:
				continue
			with open(path, encoding="utf-8", errors="ignore") as f:
				text = f.read()
			for m in pattern.finditer(text):
				if m.group(1) == "`" and "${" in m.group(2):
					continue  # built at run time, never looked up as written
				found.setdefault(unescape(m.group(2)), os.path.relpath(path, frappe))
	return found


def shipped() -> set[str]:
	with open(SHIPPED, encoding="utf-8", newline="") as f:
		return {row[0].strip() for row in csv.reader(f) if row}


def main() -> int:
	ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
	ap.add_argument("--frappe", required=True, help="the frappe app checkout (apps/frappe)")
	ap.add_argument("--check", action="store_true", help="exit 1 when any is untranslated")
	ap.add_argument("--csv", help="write the untranslated ones as rows to fill in")
	args = ap.parse_args()
	have = shipped()
	missing = {s: p for s, p in strings(args.frappe).items() if s.strip() and s.strip() not in have and s not in KEPT}
	if args.csv:
		with open(args.csv, "w", encoding="utf-8", newline="") as f:
			w = csv.writer(f, lineterminator="\n")
			for s in sorted(missing):
				w.writerow([s, "", ""])
	for s, p in sorted(missing.items(), key=lambda x: (x[1], x[0])):
		print(f"{p}\t{s!r}")
	print(f"{len(missing)} untranslated", file=sys.stderr)
	return 1 if args.check and missing else 0


if __name__ == "__main__":
	sys.exit(main())

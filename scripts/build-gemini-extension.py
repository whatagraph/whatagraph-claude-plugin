#!/usr/bin/env python3
"""Builds the Gemini CLI extension (also installable as an Antigravity plugin) from gemini/
and the Claude plugin's skills and agents, so every directory shares one set of playbooks.

Output: dist/gemini/whatagraph/ (the extension folder, gemini-extension.json at its root)
and dist/whatagraph-gemini-<version>.tar.gz.

The skills name Claude and ChatGPT in a few places. Each one is rewritten below for Gemini;
the build fails if any mention is left, so a new one gets a rule here first.
"""
import json
import re
import shutil
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "whatagraph-marketing"
SOURCE = ROOT / "gemini"
DIST = ROOT / "dist"
OUT = DIST / "gemini" / "whatagraph"

# (file relative to the plugin, exact text, replacement). Each must match exactly once.
REWRITES = [
	("skills/schedule-in-whatagraph/SKILL.md", "so it keeps going when Claude is closed", "so it keeps going when this session is closed"),
	("skills/schedule-in-whatagraph/SKILL.md", "even when nobody has Claude open", "even when nobody has a session open"),
	(
		"skills/schedule-in-whatagraph/SKILL.md",
		re.compile(r"\nIf this conversation can schedule its own tasks \(some Claude apps can\)[^\n]*\n\n"),
		"\n",
	),
	(
		"skills/schedule-in-whatagraph/SKILL.md",
		re.compile(r", and offer the Claude scheduled task instead if this app has one\."),
		".",
	),
	(
		"skills/add-missing-data/SKILL.md",
		re.compile(r" Not available in ChatGPT: there, use a sheet or a Custom API source instead"),
		"",
	),
	("skills/edit-campaigns/SKILL.md", "From Claude or ChatGPT the change is stored", "From here the change is stored"),
	("skills/launch-campaign/SKILL.md", "Every apply from Claude or ChatGPT returns", "Every apply from here returns"),
]


def rewrite(text: str, path: str, old, new: str) -> str:
	if isinstance(old, re.Pattern):
		result, count = old.subn(new, text)
	else:
		count = text.count(old)
		result = text.replace(old, new)
	if count != 1:
		sys.exit(f"{path}: expected one match for {old!r}, found {count}. Update REWRITES.")
	return result


def main() -> None:
	manifest = json.loads((SOURCE / "gemini-extension.json").read_text())
	version = manifest["version"]

	if OUT.exists():
		shutil.rmtree(OUT)
	OUT.mkdir(parents=True)

	for name in ("gemini-extension.json", "GEMINI.md", "README.md"):
		shutil.copy2(SOURCE / name, OUT / name)
	shutil.copy2(ROOT / "LICENSE", OUT / "LICENSE")
	shutil.copytree(PLUGIN / "skills", OUT / "skills")
	shutil.copytree(PLUGIN / "agents", OUT / "agents")

	for path, old, new in REWRITES:
		file = OUT / path
		file.write_text(rewrite(file.read_text(), path, old, new))

	leftovers = [
		f"{file.relative_to(OUT)}:{number}"
		for file in sorted(OUT.rglob("*.md"))
		if file.name != "README.md"
		for number, line in enumerate(file.read_text().splitlines(), 1)
		if re.search(r"\b(Claude|ChatGPT)\b", line)
	]
	if leftovers:
		sys.exit("Text still names Claude or ChatGPT; add a rewrite:\n  " + "\n  ".join(leftovers))

	archive = DIST / f"whatagraph-gemini-{version}.tar.gz"
	with tarfile.open(archive, "w:gz") as tar:
		for file in sorted(OUT.rglob("*")):
			if file.is_file() and file.name != ".DS_Store":
				tar.add(file, arcname=str(file.relative_to(OUT)))

	skills = len(list((OUT / "skills").glob("*/SKILL.md")))
	print(f"{OUT}\n{archive}\n{skills} skills, version {version}")


if __name__ == "__main__":
	main()

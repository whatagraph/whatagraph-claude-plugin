#!/usr/bin/env python3
"""Builds the Gemini CLI extension (also installable as an Antigravity plugin) from gemini/
and the Claude plugin's skills and agents, so every directory shares one set of playbooks.

Output: dist/gemini/whatagraph/ (the extension folder, gemini-extension.json at its root)
and dist/whatagraph-gemini-<version>.tar.gz.

The skills name Claude and ChatGPT in a few places; scripts/neutral_skills.py rewrites them.
"""
import json
import shutil
import tarfile
from pathlib import Path

from neutral_skills import neutralize

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "whatagraph-marketing"
SOURCE = ROOT / "gemini"
DIST = ROOT / "dist"
OUT = DIST / "gemini" / "whatagraph"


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

	neutralize(OUT)

	archive = DIST / f"whatagraph-gemini-{version}.tar.gz"
	with tarfile.open(archive, "w:gz") as tar:
		for file in sorted(OUT.rglob("*")):
			if file.is_file() and file.name != ".DS_Store":
				tar.add(file, arcname=str(file.relative_to(OUT)))

	skills = len(list((OUT / "skills").glob("*/SKILL.md")))
	print(f"{OUT}\n{archive}\n{skills} skills, version {version}")


if __name__ == "__main__":
	main()

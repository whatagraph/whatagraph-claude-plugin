"""The Claude plugin's playbooks, made neutral for other assistants.

The skills name Claude and ChatGPT in a few places. Each one is rewritten below; a build fails if any
mention is left, so a new one gets a rule here first. Shared by the Gemini extension and the Agent
Plugins package.
"""
import re
import sys
from pathlib import Path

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


def neutralize(out: Path) -> None:
	"""Applies every rewrite to the skills copied under out, then fails on any mention left."""
	for path, old, new in REWRITES:
		file = out / path
		file.write_text(rewrite(file.read_text(), path, old, new))

	leftovers = [
		f"{file.relative_to(out)}:{number}"
		for file in sorted(out.rglob("*.md"))
		if file.name != "README.md"
		for number, line in enumerate(file.read_text().splitlines(), 1)
		if re.search(r"\b(Claude|ChatGPT)\b", line)
	]
	if leftovers:
		sys.exit("Text still names Claude or ChatGPT; add a rewrite in scripts/neutral_skills.py:\n  " + "\n  ".join(leftovers))

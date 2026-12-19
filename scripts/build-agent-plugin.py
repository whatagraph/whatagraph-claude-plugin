#!/usr/bin/env python3
"""Builds the Agent Plugins package (https://agent-plugins.org/specification) from agent-plugin/
and the Claude plugin's skills: the Whatagraph MCP server plus the playbooks as one plugin, the
format Google's agent tools and the Gemini agent partner catalog use.

Output: dist/agent-plugin/whatagraph/ and dist/whatagraph-agent-plugin-<version>.zip, with
plugin.json at the root of the zip. Also dist/gemini-enterprise-skills/, one zip per skill with
SKILL.md at its root, for a custom MCP connector in the Gemini Enterprise Agent Console, which takes
at most five skills.

Checks the package against the parts of the spec a reviewer would trip on: the closed plugin.json
and mcp.json schemas, the plugin and skill names, skill front matter limited to the Agent Skills
fields, descriptions within Gemini Enterprise's 1,024 characters, and no Claude or ChatGPT mentions.
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

from neutral_skills import neutralize

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "whatagraph-marketing"
SOURCE = ROOT / "agent-plugin"
DIST = ROOT / "dist"
OUT = DIST / "agent-plugin" / "whatagraph"

# 1.0.0, as Google's own plugins use: Antigravity loads 1.1.0 plugins only behind a flag.
PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
MCP_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"
PLUGIN_FIELDS = {
	"$schema", "name", "displayName", "version", "description", "author", "homepage", "repository",
	"license", "keywords", "extensions",
	# Antigravity's fields, which Google's own plugins carry; other Agent Plugins clients ignore them.
	"logo", "suggestedPrompts",
}
MCP_ENTRY_FIELDS = {"type", "url", "headers", "extensions"}
# The Agent Skills front matter fields. Claude's argument-hint is not one, so it is dropped.
SKILL_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME = re.compile(r"^(?!.*(--|\.\.))[a-z0-9](?:[a-z0-9.-]{0,62}[a-z0-9])?$")
SKILL_NAME = re.compile(r"^(?!.*--)[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
MAX_DESCRIPTION = 1024
# The skills attached to a Gemini Enterprise custom MCP connector: at most five, one zip each.
GEMINI_ENTERPRISE_SKILLS = ["get-started", "daily-check", "budget-pacing", "weekly-report", "creative-review"]


def fail(message: str) -> None:
	sys.exit(f"agent plugin: {message}")


def check_manifests() -> str:
	plugin = json.loads((SOURCE / "plugin.json").read_text())
	if plugin.get("$schema") != PLUGIN_SCHEMA:
		fail(f"plugin.json $schema must be {PLUGIN_SCHEMA}")
	if unknown := set(plugin) - PLUGIN_FIELDS:
		fail(f"plugin.json has fields the schema does not allow: {sorted(unknown)}")
	if not NAME.match(plugin.get("name", "")):
		fail(f"plugin name {plugin.get('name')!r} breaks the naming rules")

	mcp = json.loads((SOURCE / "mcp.json").read_text())
	if mcp.get("$schema") != MCP_SCHEMA or set(mcp) != {"$schema", "mcpServers"}:
		fail(f"mcp.json must hold exactly $schema ({MCP_SCHEMA}) and mcpServers")
	for name, entry in mcp["mcpServers"].items():
		if unknown := set(entry) - MCP_ENTRY_FIELDS:
			fail(f"mcp.json server {name} has unknown fields {sorted(unknown)}")
		if entry.get("type") != "streamable-http" or not str(entry.get("url", "")).startswith("https://"):
			fail(f"mcp.json server {name} must be streamable-http on an https URL")

	extension = json.loads((SOURCE / "gemini-extension.json").read_text())
	if extension.get("name") != plugin["name"] or extension.get("version") != plugin.get("version"):
		fail("gemini-extension.json must carry the plugin's name and version")

	return plugin.get("version", "0.0.0")


def clean_skill(file: Path) -> None:
	"""Keeps only the Agent Skills front matter fields and checks the name and description."""
	text = file.read_text()
	match = re.match(r"---\n(.*?)\n---\n", text, re.S)
	if not match:
		fail(f"{file} has no front matter")

	kept, fields = [], {}
	current = None
	for line in match.group(1).splitlines():
		key = re.match(r"^([A-Za-z_-]+):(.*)$", line)
		if key:
			current = key.group(1)
			fields[current] = key.group(2).strip()
		if current in SKILL_FIELDS:
			kept.append(line)

	name = fields.get("name", "").strip("'\"")
	if name != file.parent.name or not SKILL_NAME.match(name):
		fail(f"{file}: name {name!r} must match its folder and the Agent Skills naming rules")
	description = fields.get("description", "").strip("'\"").replace("''", "'")
	if not description or len(description) > MAX_DESCRIPTION:
		fail(f"{file}: description must be 1 to {MAX_DESCRIPTION} characters, is {len(description)}")

	file.write_text("---\n" + "\n".join(kept) + "\n---\n" + text[match.end():])


def main() -> None:
	version = check_manifests()

	if OUT.exists():
		shutil.rmtree(OUT)
	OUT.mkdir(parents=True)

	# mcp.json for Agent Plugins clients, mcp_config.json for Antigravity, gemini-extension.json for Gemini CLI.
	for name in ("plugin.json", "mcp.json", "mcp_config.json", "gemini-extension.json", "README.md"):
		shutil.copy2(SOURCE / name, OUT / name)
	shutil.copy2(ROOT / "LICENSE", OUT / "LICENSE")
	(OUT / "assets").mkdir()
	shutil.copy2(ROOT / "assets" / "whatagraph-mark-512.png", OUT / "assets" / "icon.png")
	shutil.copy2(ROOT / "assets" / "whatagraph-mark-512.png", OUT / "assets" / "logo.png")
	shutil.copytree(SOURCE / "rules", OUT / "rules")
	shutil.copytree(PLUGIN / "skills", OUT / "skills")
	# Antigravity and Gemini CLI load subagents from agents/; other Agent Plugins clients skip the folder.
	shutil.copytree(PLUGIN / "agents", OUT / "agents")

	neutralize(OUT)
	for file in sorted((OUT / "skills").glob("*/SKILL.md")):
		clean_skill(file)

	archive = DIST / f"whatagraph-agent-plugin-{version}.zip"
	with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zipped:
		for file in sorted(OUT.rglob("*")):
			if file.is_file() and file.name != ".DS_Store":
				zipped.write(file, str(file.relative_to(OUT)))

	connector_skills = DIST / "gemini-enterprise-skills"
	if connector_skills.exists():
		shutil.rmtree(connector_skills)
	connector_skills.mkdir()
	if len(GEMINI_ENTERPRISE_SKILLS) > 5:
		fail("a Gemini Enterprise connector takes at most five skills")
	for name in GEMINI_ENTERPRISE_SKILLS:
		skill = OUT / "skills" / name
		if not (skill / "SKILL.md").is_file():
			fail(f"Gemini Enterprise skill {name} is not in the package")
		with zipfile.ZipFile(connector_skills / f"whatagraph-{name}.zip", "w", zipfile.ZIP_DEFLATED) as zipped:
			for file in sorted(skill.rglob("*")):
				if file.is_file() and file.name != ".DS_Store":
					zipped.write(file, str(file.relative_to(skill)))

	skills = len(list((OUT / "skills").glob("*/SKILL.md")))
	print(f"{OUT}\n{archive}\n{connector_skills}\n{skills} skills, version {version}")


if __name__ == "__main__":
	main()

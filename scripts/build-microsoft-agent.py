#!/usr/bin/env python3
"""Builds the Microsoft 365 Copilot agent package from microsoft/appPackage/: a declarative agent whose one action is
the Whatagraph MCP server (RemoteMCPServer runtime, tools discovered at runtime), signed in with OAuth through the
auth config registered for it in Microsoft's Enterprise token store.

Output: dist/whatagraph-m365-agent-<version>.zip, the app package Partner Center and Teams accept.

The auth config id goes in at build time from WHATAGRAPH_MCP_AUTH_ID. Without it the package keeps the
${{WHATAGRAPH_MCP_AUTH_ID}} placeholder, which validates but cannot sign anyone in; such a build is for checks only.

Each JSON file is validated against the schema it declares (needs `pip install jsonschema`, and network to fetch the
schemas), and the icons are checked for the sizes the store requires.
"""
import json
import os
import struct
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "microsoft" / "appPackage"
DIST = ROOT / "dist"
PLACEHOLDER = "${{WHATAGRAPH_MCP_AUTH_ID}}"
FILES = ("manifest.json", "declarativeAgent.json", "ai-plugin.json", "color.png", "outline.png")
ICON_SIZES = {"color.png": (192, 192), "outline.png": (32, 32)}


def fail(message: str) -> None:
	sys.exit(f"microsoft agent: {message}")


def png_size(path: Path) -> tuple[int, int]:
	header = path.read_bytes()[:24]
	if header[:8] != b"\x89PNG\r\n\x1a\n":
		fail(f"{path.name} is not a PNG")
	return struct.unpack(">II", header[16:24])


def validate(name: str, document: dict) -> None:
	try:
		import jsonschema
	except ImportError:
		fail("pip install jsonschema to validate the package")

	url = document.get("$schema")
	if not url:
		fail(f"{name} declares no $schema")
	with urllib.request.urlopen(url, timeout=30) as response:
		schema = json.loads(response.read().decode("utf-8-sig"))
	validator = jsonschema.validators.validator_for(schema)(schema, format_checker=jsonschema.FormatChecker())
	errors = sorted(validator.iter_errors(document), key=lambda error: list(error.path))
	if errors:
		fail(f"{name} breaks {url}:\n  " + "\n  ".join(f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}" for e in errors))


def main() -> None:
	documents = {name: json.loads((SOURCE / name).read_text()) for name in FILES if name.endswith(".json")}
	auth_id = os.environ.get("WHATAGRAPH_MCP_AUTH_ID", "").strip()

	runtimes = documents["ai-plugin.json"]["runtimes"]
	if [runtime["auth"].get("reference_id") for runtime in runtimes] != [PLACEHOLDER]:
		fail(f"ai-plugin.json must have one runtime whose reference_id is {PLACEHOLDER}")
	if auth_id:
		runtimes[0]["auth"]["reference_id"] = auth_id

	manifest = documents["manifest.json"]
	agents = manifest["copilotAgents"]["declarativeAgents"]
	if [agent["file"] for agent in agents] != ["declarativeAgent.json"]:
		fail("manifest.json must point at declarativeAgent.json")
	if [action["file"] for action in documents["declarativeAgent.json"]["actions"]] != ["ai-plugin.json"]:
		fail("declarativeAgent.json must have ai-plugin.json as its one action")

	for name, document in documents.items():
		validate(name, document)
	for name, size in ICON_SIZES.items():
		if png_size(SOURCE / name) != size:
			fail(f"{name} must be {size[0]}x{size[1]}")

	DIST.mkdir(exist_ok=True)
	suffix = "" if auth_id else "-unregistered"
	archive = DIST / f"whatagraph-m365-agent-{manifest['version']}{suffix}.zip"
	with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zipped:
		for name in FILES:
			if name in documents:
				zipped.writestr(name, json.dumps(documents[name], indent=2) + "\n")
			else:
				zipped.write(SOURCE / name, name)

	print(f"{archive}\n{'auth config ' + auth_id if auth_id else 'no auth config yet: for checks only'}")


if __name__ == "__main__":
	main()

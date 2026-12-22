#!/bin/sh
# Builds the ChatGPT and Codex plugin package (a ZIP for platform.openai.com/plugins)
# from openai/ and the Claude plugin's skills, so both directories share one set of playbooks.
#
# Skills that need tools the ChatGPT listing does not have yet are left out. Remove a
# name from EXCLUDED once OpenAI publishes the tools it uses.
set -eu

ROOT=$(cd "$(dirname "$0")/.." && pwd)
SKILLS="$ROOT/plugins/whatagraph-marketing/skills"
EXCLUDED="schedule-in-whatagraph"
VERSION=$(python3 -c "import json;print(json.load(open('$ROOT/openai/plugin.json'))['version'])")
OUT="$ROOT/dist/whatagraph-openai-$VERSION.zip"
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

mkdir -p "$WORK/whatagraph/skills" "$ROOT/dist"
cp "$ROOT/openai/plugin.json" "$ROOT/openai/mcp.json" "$WORK/whatagraph/"
cp -R "$ROOT/openai/assets" "$WORK/whatagraph/assets"

for dir in "$SKILLS"/*/; do
	name=$(basename "$dir")
	case " $EXCLUDED " in *" $name "*) continue ;; esac
	cp -R "$dir" "$WORK/whatagraph/skills/$name"
done

# The ad playbooks say what happens "from Claude or ChatGPT". In this package it is always ChatGPT.
for name in edit-campaigns launch-campaign; do
	file="$WORK/whatagraph/skills/$name/SKILL.md"
	sed 's/rom Claude or ChatGPT/rom ChatGPT/' "$file" > "$WORK/skill" && mv "$WORK/skill" "$file"
done

# The skills name the assistant as Claude in a few places; ChatGPT users should not read that.
grep -rl "Claude" "$WORK/whatagraph/skills" | while read -r file; do
	echo "Skill text mentions Claude: $file" >&2
	exit 1
done

rm -f "$OUT"
(cd "$WORK/whatagraph" && zip -qr -X "$OUT" plugin.json mcp.json assets skills)
echo "$OUT"
unzip -l "$OUT" | tail -1

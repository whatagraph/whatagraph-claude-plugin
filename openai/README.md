# Whatagraph plugin for ChatGPT and Codex

This folder holds the parts of the OpenAI plugin package that differ from the Claude plugin. The skills are shared: `scripts/build-openai-package.sh` copies them from `plugins/whatagraph-marketing/skills`.

## Build

```sh
./scripts/build-openai-package.sh
```

The ZIP lands in `dist/` (not committed). Upload it at platform.openai.com/plugins, Whatagraph, Upload new version.

## What the package contains

- `plugin.json`: listing text, icons, onboarding skill, the commerce review answer, and release notes.
- `mcp.json`: the MCP server, its OAuth settings, and the 5 positive and 3 negative review test cases under the server entry (OpenAI asks for them there when the plugin has a registered MCP server).
- `mcp.json`: the remote server `https://mcp.whatagraph.com/mcp` with OAuth and dynamic client registration.
- `assets/`: the square Whatagraph W used as the logo and composer icon.
- `skills/`: every Claude plugin skill except the ones listed in `EXCLUDED` in the build script.

## Before uploading

- Skills that use tools OpenAI has not published yet are left out: `edit-campaigns` and `launch-campaign` (ad campaign tools) and `schedule-in-whatagraph` (agent schedule tools). Remove a name from `EXCLUDED` once its tools are live on the ChatGPT listing.
- Add `demo_recording_url` under `extensions.com.openai.review` once the walkthrough video exists. OpenAI requires it for MCP review. Leaving the field out keeps any value already saved in the portal.
- Enter the reviewer test account in the portal under Metadata & Skills, Review information. Credentials never go in the ZIP.
- Uploading starts a new review. The published version stays as it is until the new version is approved and published.

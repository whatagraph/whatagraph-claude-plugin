# Whatagraph plugin for ChatGPT and Codex

This folder holds the parts of the OpenAI plugin package that differ from the Claude plugin. The skills are shared: `scripts/build-openai-package.sh` copies them from `plugins/whatagraph-marketing/skills`.

## Build

```sh
./scripts/build-openai-package.sh
```

The ZIP lands in `dist/` (not committed). Upload it at platform.openai.com/plugins, Whatagraph, Upload new version.

## What the package contains

- `plugin.json`: the package `name`, which must stay `app-6a0db03032d081918aa53b131d9ee9ff` (the published plugin's package name), listing text, icons, onboarding skill, the 5 positive and 3 negative review test cases, the commerce review answer, and release notes.
- `mcp.json`: the remote server `https://mcp.whatagraph.com/mcp` with OAuth and dynamic client registration. OpenAI's upload check refuses a `registrationUrl` when `client.mode` is `dcr`, so it is left out; ChatGPT reads it from the server's metadata.
- `assets/`: the square Whatagraph W used as the logo and composer icon.
- `skills/`: every Claude plugin skill except the ones listed in `EXCLUDED` in the build script.

## Before uploading

- Skills that use tools OpenAI has not published yet are left out: `edit-campaigns` and `launch-campaign` (ad campaign tools) and `schedule-in-whatagraph` (agent schedule tools). Remove a name from `EXCLUDED` once its tools are live on the ChatGPT listing.
- Add `demo_recording_url` under `extensions.com.openai.review` once the walkthrough video exists. OpenAI requires it for MCP review. Leaving the field out keeps any value already saved in the portal.
- Enter the reviewer test account in the portal under Metadata & Skills, Review information. Credentials never go in the ZIP.
- Uploading starts a new review. The published version stays as it is until the new version is approved and published.

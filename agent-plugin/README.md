# Whatagraph agent plugin

The Whatagraph MCP server and the Whatagraph marketing playbooks as one package, in the
[Agent Plugins](https://agent-plugins.org/specification) format that Google's agent tools use.

- `mcp.json` connects to `https://mcp.whatagraph.com/mcp`. The client signs the user in with their
  Whatagraph account (OAuth with dynamic client registration), so no keys go in the package.
- `skills/` holds the playbooks: daily checks, budget pacing, weekly reports, tracking checks, a sweep
  across every client, live reports, scheduled checks and approved campaign edits.

The package is built from the Claude plugin in this repository by `scripts/build-agent-plugin.py`, so
every listing shares one set of playbooks. Campaign changes are always previewed first and applied only
after the user approves them.

Support: support@whatagraph.com

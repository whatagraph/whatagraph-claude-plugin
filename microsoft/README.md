# Whatagraph for Microsoft 365 Copilot

`appPackage/` is a declarative agent for Microsoft 365 Copilot. Its one action is the Whatagraph MCP server
(`RemoteMCPServer` runtime, tools discovered at runtime from `https://mcp.whatagraph.com/mcp`), and the agent's
instructions carry the same rules as the other listings: fetch numbers instead of estimating them, ask before
changing anything, and send campaign changes for approval in Whatagraph.

Users sign in with their own Whatagraph login. Microsoft keeps one OAuth client for the agent in its Enterprise token
store, registered once by Whatagraph through dynamic client registration; its id goes in `ai-plugin.json` as the
runtime's `reference_id`.

## Build

```bash
pip install jsonschema
WHATAGRAPH_MCP_AUTH_ID=<auth config id> python3 scripts/build-microsoft-agent.py
```

Without `WHATAGRAPH_MCP_AUTH_ID` the build validates everything and writes a `-unregistered` zip that cannot sign
anyone in; CI builds that one.

## Publish

1. The MCP server gives a client secret to Microsoft's callback (`https://teams.microsoft.com/api/platform/v1.0/oAuthRedirect`),
   and `https://teams.microsoft.com` is in the `mcp.redirect_domains` setting.
2. Register the auth config with dynamic client registration (Microsoft 365 Agents Toolkit or Work IQ Dev Tools,
   `--mcp-auth-type oauth-dynamic`), restricted to "Any Microsoft 365 organization", and build with its id.
3. Sideload the zip in a test tenant and run the conversation starters.
4. Submit the zip in Partner Center (Microsoft 365 and Copilot program) for validation and the Agent Store.

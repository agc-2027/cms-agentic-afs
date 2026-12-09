# Connecting Claude Code to the gateway

Every sprint from 1 on runs from a laptop through the MCP gateway of the facility. Sprint 0 connects directly to a session; its setup is in [`sprint-0-direct`](../../sprint-0-direct). The gateway starts the JupyterHub session at coffea.casa and reaches the other services for the user.

1. Sign in to the portal, https://mcp-portal.opendataaf-dev.flatiron.hollandhpc.org. Its Overview page shows the gateway address under "Connect to this endpoint".
2. On the laptop, from the repository folder:

```bash
claude mcp add --transport http cms-af <gateway address, with the trailing slash>
claude
```

3. In Claude Code run `/mcp`, choose `cms-af` and authenticate. The facility login opens in the browser.

No token is typed or stored in a file. If a service says an identity is not linked, link it once on the portal's Identities page.

[`SERVICES.md`](../../SERVICES.md) lists which services the gateway has and which the sprints still wait for.

# Connecting Claude Code to a coffea-casa session

Used in sprints 1, 2 and 5, before the gateway exists.
From sprint 3 the gateway replaces this, and no token sits on the laptop.

1. Start your server on the hub with the test image (the one with `jupyter-mcp-server` and `jupyter-mcp-tools`).
2. On the hub, open the Token page (File, Hub Control Panel, Token) and create a token with a short lifetime (one day is enough for a test).
3. On the laptop:

```bash
export COFFEA_CASA_HUB=https://<hub host>      # e.g. the opendataaf-dev hub, to confirm with UNL
export COFFEA_CASA_USER=<your hub user name>
export JUPYTERHUB_API_TOKEN=<the token>        # in the shell only, never in a file
cp common/mcp/mcp.json.example .mcp.json
claude                                          # run from the folder that holds .mcp.json
```

Claude Code expands the `${...}` variables in `.mcp.json` when it starts, so the token stays out of the file.
The token goes in a header, never in the URL.

The address `/user/<name>/mcp` is where `jupyter-mcp-server` listens inside the session, through the hub proxy.
Confirm it against the test image: this is item 2 of the UNL build order.

The `jupyter-mcp-tools` commands work only while a JupyterLab tab of the session is open in a browser.

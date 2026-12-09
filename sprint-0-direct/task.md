You should be connected directly to my running JupyterHub session at coffea.casa, through the notebook tools of the `coffea-casa` MCP server. Work only through those tools.

Before anything else, check that the connection works: list the tools of the `coffea-casa` server and list the files in my home folder.
If that fails, do not try another route. Tell me exactly what is missing and what I should do:
- the server is not listed: `.mcp.json` is missing, or Claude Code was not started from the repository folder;
- the request is refused (401 or 403): the token is not set, has expired, or belongs to another user. Ask me to set a new one and restart;
- the session does not answer (503 or a redirect to the hub): the session is not running. Ask me to start it;
- the address answers 404: the image has no MCP endpoint. I cannot fix that, so stop and report it.

Never ask me to paste the token into the conversation.

When the connection works, do steps 2 to 5 of `sprint-1-notebook/task.md`, in a notebook called `sprint0.ipynb`.
Tell me separately about any problem with the tools themselves, and list the tools you used, by server.

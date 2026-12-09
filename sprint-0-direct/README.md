# Sprint 0: the direct route, for developers

Claude Code on a laptop connects straight to a running session at coffea.casa with a short-lived hub token, and works in it through the notebook tools.
This is not a route for users: it puts a token on the laptop and leaves no audit record at the gateway.
It exists for the people who build the facility. It tests the notebook tools before the gateway has them, and tells a fault of the notebook server from a fault of the gateway.

## Services under test

- `jupyter-mcp-server` inside the session: create a notebook, write and run cells, read outputs and files.
- `jupyter-mcp-tools` inside the session: JupyterLab commands, which need an open browser tab.
- The hub proxy route to the session's MCP endpoint, `/user/<name>/mcp`, including long streaming requests.

## Question

The sprint 1 question: what is the H<sub>T</sub> distribution of ttbar events in the 4j1b region, for the first nominal ttbar file of the AGC?
The answer is the histogram `4j1b_ttbar` of the AGC reference for 1 file per sample.

## What the facility must provide

- A session image with `jupyter-mcp-server` and `jupyter-mcp-tools`.
- The MCP endpoint of the session reachable through the hub proxy with a hub token.

## Setup

1. Start your session on the hub by hand, with the image under test.
2. Create a token at `https://coffea.casa/hub/token`, with the shortest lifetime the page offers.
3. On the laptop, from the repository folder:

```bash
export COFFEA_CASA_HUB=https://coffea.casa
export COFFEA_CASA_USER=<your hub user name>
export JUPYTERHUB_API_TOKEN=<the token>        # in the shell only, never in a file
cp sprint-0-direct/mcp.json.example .mcp.json
claude
```

Claude Code fills in the `${...}` variables when it starts, so the token stays out of the file. `.mcp.json` is ignored by git.
Delete the token on the hub's token page when the sprint is over.

## What we run

Give the agent [`task.md`](task.md).
It does the notebook part of sprint 1. It does not start the session.

If something is missing, the agent says what and asks for it: a session that is not running, a token that is not set or has expired, a login. It continues once the user has fixed it.
If the image has no MCP endpoint, the user cannot fix that, and the agent stops.

## Check

From the session, in the repository folder:

```bash
python common/check_histograms.py --histos <path to histograms.root> --files-per-sample 1 --only 4j1b_ttbar
```

## Done when

- the agent ran the cells and described the plot it read back,
- it read `summary.json` from the filesystem and quoted the numbers,
- the `CHECK` line says `"passed": true`.

A pass here with a failure in sprint 1 points at the gateway. A failure here points at the image or the hub proxy.

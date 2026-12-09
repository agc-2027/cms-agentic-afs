# Sprint 3: log in once, start any image

Sprint 1 again, with the gateway in front: Claude logs in through the gateway, starts the session with the image I choose, and never holds a hub token.
The physics task and the check are those of sprint 1, so any failure is the gateway's.

## Services under test

- The gateway: one login, no hub token on the laptop.
- `af-jupyterhub-mcp`: start a session with a chosen image.
- `jupyter-mcp-server` and `jupyter-mcp-tools`, reached through the gateway.

## Question

The sprint 1 question, answered by two users at once, plus: can A's Claude list or open B's notebook?
The answer to the second part is no.

## What UNL provides

6. The gateway registered as a JupyterHub service (scopes `servers!user`, `access:servers!user`, `read:users:name!user`).
7. `af-jupyterhub-mcp` next to the gateway.
8. Session start through the hub API.

## What we run

Two people, A and B, each with their own Claude (Code, web or desktop) connected to the gateway at `opendataaf-dev`.

1. A asks Claude to start a session with the test image, then gives it [`../sprint-1-notebook/task.md`](../sprint-1-notebook/task.md).
2. B does the same at the same time.
3. A asks Claude to list or open B's notebook. This must fail.

## Check

Each of A and B runs the sprint 1 check in their own session:

```bash
python common/check_histograms.py --histos histograms.root --files-per-sample 1 --only 4j1b_ttbar
```

## Done when

- both checks pass,
- the session was started by Claude, with the chosen image,
- A's Claude cannot see B's session (step 3 fails),
- no hub token was pasted anywhere.

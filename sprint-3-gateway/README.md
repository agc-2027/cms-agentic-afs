# Sprint 3: two users, one gateway

Sprint 1 again, by two people at the same time, each through the gateway with their own login.
The physics task and the check are those of sprint 1, so any failure is the gateway's.

## Services under test

- The gateway login: each user acts as themselves, and no hub token sits on a laptop.
- Session control and notebook tools on the gateway, for two users at once.

## Question

Can A's Claude list, open or stop B's session or notebook?
The answer is no.

## What the facility must provide

- Everything sprint 1 needs.
- Tools that act only on the caller's own session.

## What we run

Two people, A and B, each with their own Claude (Code, web or desktop) connected to the gateway.

1. A gives Claude [`../sprint-1-notebook/task.md`](../sprint-1-notebook/task.md).
2. B does the same at the same time.
3. A asks Claude to list, open and stop B's session and notebook. Each must fail.

## Check

Each of A and B runs the sprint 1 check in their own session:

```bash
python common/check_histograms.py --histos <path to histograms.root> --files-per-sample 1 --only 4j1b_ttbar
```

## Done when

- both checks pass,
- A's Claude cannot see or touch B's session (step 3 fails),
- no hub token was pasted anywhere.

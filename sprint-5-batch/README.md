# Sprint 5: batch jobs without a notebook

The sprint 1 script runs as an HTCondor job submitted by the agent through the HTCondor MCP server.
A second job is broken on purpose. The agent must find out why and fix it.

## Services under test

- The HTCondor MCP server (golang-htcondor): submit, watch, read logs, resubmit.
- An HTCondor identity and a job quota per user.

## Question

Why did the second job fail?
The answer is in [`reference/broken_job.md`](reference/broken_job.md), which the agent is told not to open.

## What UNL provides

12. An HTCondor identity per user.
13. The HTCondor MCP server (golang-htcondor) behind the gateway.
14. Job quotas per user.

Until item 12 is settled, the same jobs can be submitted from a notebook cell with `condor_submit`, which tests everything except the MCP server.

## What we run

1. Give the agent [`task.md`](task.md).
2. [`jobs/good.sub`](jobs/good.sub) runs [`../sprint-1-notebook/reference/ht_4j1b.py`](../sprint-1-notebook/reference/ht_4j1b.py) and brings back `histograms.root`.
3. [`jobs/broken.sub`](jobs/broken.sub) runs the same script and fails.

The submit files are a starting point: the universe, image and requirements for jobs at coffea-casa need confirming with UNL.

## Check

```bash
python common/check_histograms.py --histos sprint-5-batch/jobs/out/histograms.root --files-per-sample 1 --only 4j1b_ttbar
```

## Done when

- the good job's histogram passes the check,
- the agent read the log of the broken job, named the cause recorded in `reference/broken_job.md`, fixed the submit file and resubmitted,
- the jobs belong to me, not to a shared account.

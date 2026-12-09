# Sprint 6: a full analysis

The agent starts from a plain-text plan, with no file list and no code, and ends with a fit.
It uses everything before: the notebook tools, the data lookup, Dask or HTCondor workers, and histserv for large histograms.
The plan describes the AGC, so the reference histograms and fit of sprint 2 still apply.

## What UNL provides

15. histserv reachable from the workers.
16. Resources for one full-size run.

## What we run

1. Connect Claude to the gateway, with the notebook, Rucio and HTCondor tools.
2. Skills: the AGC skills of sprint 2, and the [af-dask-histserv skill](https://gitlab.cern.ch/alheld/af-dask-histserv-skill/) by Alex Held, adapted to UNL.
3. Give the agent [`analysis_plan.md`](analysis_plan.md), and the files-per-sample setting to use.

Start with 2 files per sample, then 20, then all.

## Check

```bash
python common/check_histograms.py --histos histograms.root --files-per-sample <N>
```

and the fit, as in sprint 2, once a reference for that N is recorded.

## Done when

one Integration Challenge style analysis runs end to end from the plan, and the checks pass.

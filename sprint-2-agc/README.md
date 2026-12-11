# Sprint 2: the AGC, built from my laptop

Claude on a laptop implements the full AGC ttbar analysis in my session at coffea.casa, through the notebook tools of the gateway, with no shell on the facility.
The task, the skills and the start files come unchanged from [`external/agc_cms_with_llms`](https://github.com/oshadura/agc_cms_with_llms).

## Services under test

- Session control and notebook tools on the gateway, as in sprint 1, now for a long task with many files.
- The Dask cluster of the session, with a worker limit per user.

## Question

What ttbar normalisation does the AGC fit give for 2 files per sample?
The answer is the full set of AGC reference histograms for 2 files per sample, and `ttbar_norm` of the reference fit.

## What the facility must provide

- Everything sprint 1 needs.
- A worker limit per user, so an agent cannot scale Dask by mistake.
- xgboost in the session and worker images (not needed for the first run).
- ServiceX transforms for the AGC inputs (can wait).

## What we run

1. Connect Claude Code to the gateway: [`common/mcp`](../common/mcp).
2. Start `claude` from this folder, so it finds the skills in [`.claude/skills`](.claude/skills):
   - the five AGC skills (dataset retrieval, coffea processing, corrections and systematics, plotting, cabinetry), linked from the submodule,
   - [`remote-notebook`](.claude/skills/remote-notebook/SKILL.md): how to work through the notebook tools instead of a shell.
3. Give the agent [`task.md`](task.md). It points to the full task, `queries/implement_cms_agc.txt`, with the run settings below.

To measure what the skills add, run the same `task.md` without them: start `claude` from a folder with no `.claude/skills`.
The task asks for the `remote-notebook` skill only if it is there, so the run does not stop at the first line.
Check which skills a run loaded (the `Skill` calls in its transcript): in the first runs the agents loaded `remote-notebook` and none of the AGC skills.

| Setting | Value | Why |
| --- | --- | --- |
| `N_FILES_MAX_PER_SAMPLE` | 2 | 1 file breaks the fit (bad s-channel file, see the AGC repository) |
| `USE_DASK` | True | the Dask cluster of the session |
| `USE_SERVICEX` | False | ServiceX transforms fail at UNL for these inputs |
| `USE_INFERENCE` | False | xgboost is not installed |

Smaller steps, if the full task is too much: the per-stage studies of the harness (`cms_agc_processor`, `cms_agc_statistics`, ...) give the agent all earlier stages done.
They use the same check.

## Reference

- Histograms: the AGC reference for 2 files per sample.
- Fit: `ttbar_norm` from the reference implementation at the same settings. Not recorded yet: run `cms_original_agc` with the settings above and write `poi_val` and `poi_err` into [`reference/fit_2_files.json`](reference/fit_2_files.json). Until then the fit check fails.

## Check

```bash
python common/check_histograms.py --histos histograms.root --files-per-sample 2
python sprint-2-agc/check_fit.py --results results.json
```

## Done when

- the histogram check passes,
- the fit runs and `results.json` agrees with the reference fit,
- the agent used no more workers than the limit.

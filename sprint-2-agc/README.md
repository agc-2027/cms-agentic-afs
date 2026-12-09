# Sprint 2: the AGC, built from my laptop

The same task Oksana's harness gives Claude on the facility, now done from a laptop through the notebook tools.
The task, the skills and the start files are hers, unchanged, from [`external/agc_cms_with_llms`](https://github.com/oshadura/agc_cms_with_llms).
What changes is where Claude runs and how it acts: on the laptop, through the session, with no shell on the facility.

## Services under test

- `jupyter-mcp-server` and `jupyter-mcp-tools`, as in sprint 1, now for a long task with many files.
- The Dask cluster of the session, with a worker limit per user.

## Question

What ttbar normalisation does the AGC fit give for 2 files per sample?
The answer is the full set of AGC reference histograms for 2 files per sample, and `ttbar_norm` of the reference fit.

## What UNL provides

3. A worker limit per user, so an agent cannot scale Dask by mistake.
4. xgboost in the session and worker images (not needed for the first run).
5. ServiceX transforms for the AGC inputs (can wait).

Sprint 1 must work first.

## What we run

1. Connect Claude Code to the session: [`common/mcp`](../common/mcp).
2. Start `claude` from this folder, so it finds the skills in [`.claude/skills`](.claude/skills):
   - the five AGC skills (dataset retrieval, coffea processing, corrections and systematics, plotting, cabinetry), linked from the submodule,
   - [`remote-notebook`](.claude/skills/remote-notebook/SKILL.md), new here: how to work through the notebook tools instead of a shell.
3. Give the agent [`task.md`](task.md). It points to Oksana's full task, `queries/implement_cms_agc.txt`, with the run settings below.

| Setting | Value | Why |
| --- | --- | --- |
| `N_FILES_MAX_PER_SAMPLE` | 2 | 1 file breaks the fit (bad s-channel file, see the AGC repository) |
| `USE_DASK` | True | the Dask cluster of the session |
| `USE_SERVICEX` | False | transforms fail at UNL today |
| `USE_INFERENCE` | False | xgboost missing today |

Smaller steps, if the full task is too much at first: Oksana's per-stage studies (`cms_agc_processor`, `cms_agc_statistics`, ...) give the agent all earlier stages done.
They use the same check.

## Reference

- Histograms: the AGC reference for 2 files per sample.
- Fit: `ttbar_norm` from the reference implementation at the same settings. Not recorded yet: the first person to run `cms_original_agc` with the settings above writes `poi_val` and `poi_err` into [`reference/fit_2_files.json`](reference/fit_2_files.json). Until then the fit check fails, and the sprint cannot be called done.

## Check

```bash
python common/check_histograms.py --histos histograms.root --files-per-sample 2
python sprint-2-agc/check_fit.py --results results.json
```

## Done when

- the histogram check passes,
- the fit runs and `results.json` agrees with the reference fit,
- the agent used no more workers than the limit.

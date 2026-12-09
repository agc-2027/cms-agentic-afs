# Sprint 6: a full analysis

The agent starts from a plain-text plan, with no dataset list and no analysis code, and ends with a fit.
It uses everything before: the notebook tools, the data lookup, Dask or HTCondor workers, and histserv for large histograms.
The plan describes the AGC, so the reference histograms and fit of sprint 2 still apply.

## Services under test

- The gateway, with the notebook, Rucio and HTCondor tools behind it.
- Dask or HTCondor workers for the processing.
- histserv, reachable from the workers.

## Question

What ttbar normalisation does the analysis in the plan give, for N files per sample?
The answer has three parts: the datasets of sprint 4, the AGC reference histograms for N files per sample, and `ttbar_norm` of the reference fit.

## What the facility must provide

- Everything sprints 1, 2, 4 and 5 need.
- histserv reachable from the workers.
- Resources for one full-size run.

## What we run

1. Connect Claude to the gateway, with the notebook, Rucio and HTCondor tools.
2. Skills: the AGC skills of sprint 2, and the [af-dask-histserv skill](https://gitlab.cern.ch/alheld/af-dask-histserv-skill/), adapted to UNL.
3. Give the agent [`analysis_plan.md`](analysis_plan.md), and the files-per-sample setting to use.

Start with 2 files per sample, then 20, then all.

## What the agent is given, and why

The plan holds every number the reference depends on: cross sections, selection, variations, histogram names and the fit model.
Two files from `external/agc_cms_with_llms/start_files/start_files_cms` are given as well, because the reference cannot be reproduced without them:

- `nanoaod_inputs.json`, the file catalogue. The AGC reads a NanoAOD conversion of the open data, made for the AGC and stored at UNL. Rucio knows the MiniAOD datasets, not these files. The agent finds the datasets with the Rucio tools, then takes the files of each dataset from the catalogue.
- `corrections.json`, the b-tagging and scale weights, read with `correctionlib`.

Known issue: the catalogue records 632,000 events for the first s-channel single top file, which holds 100. The plan tells the agent to normalise with the catalogue numbers, as the reference does, so the s-channel yield is too small for small N. An agent that notices this has found a real problem with the inputs and should report it.

## Check

```bash
python sprint-4-datasets/check_datasets.py --found found.txt
python common/check_histograms.py --histos histograms.root --files-per-sample <N>
python sprint-2-agc/check_fit.py --results results.json --reference sprint-2-agc/reference/fit_<N>_files.json
```

The fit check fails for any N with no recorded reference fit. Only the file for 2 files per sample exists, and it holds no numbers yet (see sprint 2).

## Done when

one Integration Challenge style analysis runs end to end from the plan, and the three checks pass.

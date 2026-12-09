# Sprint 4: find the data

An agent turns a description of the analysis into the list of datasets it needs, using `rucio-mcp` and the agentic data lookup.
The answer is known: the samples the AGC reads.

## What UNL provides

9. `rucio-mcp` behind the gateway, read-only.
10. A Rucio credential per user.
11. CMS data readable from the session.

## What we run

Part A can start now, on a laptop, with nothing from UNL:

1. Run `rucio-mcp` locally with the CMS preset (`--site cms`) against CMS Rucio, with my own credential.
2. Give the agent [`task.md`](task.md) with one of the prompts in the benchmark folder.

Part B repeats it through the gateway once items 9 and 10 exist.

## Benchmark

[`benchmarks/cms/agc-cms-open-data-ttbar`](benchmarks/cms/agc-cms-open-data-ttbar) uses the layout of [agentic-data-lookup](https://github.com/agc-2027/agentic-data-lookup): `prompt<N>.txt` describe the analysis, `datasets.txt` lists the datasets used.
`datasets.txt` was written from `nanoaod_inputs.json` of the AGC: the folder names of the files it reads, which are CMS primary dataset names, with the CMS Open Data record number from the file names.
Its `benchmarks/cms` folder is empty today, so this can go upstream as the first CMS entry.

To settle with the data lookup team: the AGC reads NanoAOD converted from 2015 open data MiniAOD, so the full CMS names (`/PRIMARY/PROCESSED/MINIAODSIM`) still need confirming in DAS. The check compares primary names only, so this does not block the sprint.

## Check

```bash
python sprint-4-datasets/check_datasets.py --found found.txt
```

## Done when

every AGC dataset is found and nothing extra (`"passed": true`), from either prompt.

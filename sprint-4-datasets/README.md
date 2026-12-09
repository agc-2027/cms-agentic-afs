# Sprint 4: find the data

An agent turns a description of the analysis into the list of datasets it needs, using `rucio-mcp` and the agentic data lookup.
The answer is known: the samples the AGC reads.

## Services under test

- `rucio-mcp`, read-only, with a Rucio credential per user.
- The agentic data lookup, if connected.

## Question

Which CMS datasets does this analysis need?
The answer is the 13 MiniAOD datasets of the 2015 CMS Open Data release that the AGC inputs were converted from.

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
`datasets.txt` was written from `nanoaod_inputs.json` of the AGC: each input file name carries a CMS Open Data record number, and the title of that record on opendata.cern.ch is the full CMS dataset name (`/PRIMARY/PROCESSED/MINIAODSIM`).
The `benchmarks/cms` folder of agentic-data-lookup is empty today, so this can go upstream as the first CMS entry.

The check compares full names, so the same sample from another campaign or data tier counts as wrong.

To find out in part A: whether CMS Rucio still knows these 2015 datasets. If it does not, that is a finding for the data lookup team, and the benchmark needs a second source such as the CMS Open Data portal.

## Check

```bash
python sprint-4-datasets/check_datasets.py --found found.txt
```

## Done when

all 13 datasets are found and nothing extra (`"passed": true`), from either prompt.

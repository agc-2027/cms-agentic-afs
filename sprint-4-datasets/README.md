# Sprint 4: find the data

An agent turns a description of the analysis into the list of datasets it needs, using `rucio-mcp` and the agentic data lookup.
The answer is known: the samples the AGC reads.

## Services under test

- `rucio-mcp`, read-only, with a Rucio credential per user.
- The agentic data lookup, if connected.

## Question

Which CMS datasets does this analysis need?
The answer is the 13 MiniAOD datasets of the 2015 CMS Open Data release that the AGC inputs were converted from.

## What the facility must provide

- `rucio-mcp` behind the gateway, read-only.
- A Rucio credential per user, linked on the portal.

## What we run

Part A runs on a laptop, with nothing from UNL:

1. Run `rucio-mcp` locally with the CMS preset (`--site cms`) against CMS Rucio, with my own credential.
2. Give the agent [`task.md`](task.md) with one of the prompts in the benchmark folder.

Part B repeats it through the gateway.

## Benchmark

[`benchmarks/cms/agc-cms-open-data-ttbar`](benchmarks/cms/agc-cms-open-data-ttbar) uses the layout of [agentic-data-lookup](https://github.com/agc-2027/agentic-data-lookup): `prompt<N>.txt` describe the analysis, `datasets.txt` lists the datasets used.
`datasets.txt` holds the full CMS dataset name (`/PRIMARY/PROCESSED/MINIAODSIM`) of each CMS Open Data record the AGC inputs come from. The record numbers are in the input file names, and the names are the record titles on opendata.cern.ch.

The check gives two scores:

- **dataset** (`"passed"`): full names must match, so the same sample from another campaign, data tier or extension counts as wrong.
- **sample** (`"sample"`): the extension and version are removed from the processed dataset (`..._v12_ext3-v1` becomes `..._v12`) before comparing, so any extension of the right sample counts. The 13 datasets are 11 samples.

Rucio lists every extension of a sample (for example W+jets `v1`, `ext2` and `ext4`) but cannot tell which ones are in the CMS Open Data release, so a lookup with Rucio alone can reach the sample score but not the dataset score.
Picking the released extensions needs a source that knows the Open Data records, such as the data lookup.

CMS Rucio knows these 2015 datasets (checked through the gateway, December 2026).

## Check

```bash
python sprint-4-datasets/check_datasets.py --found found.txt                  # exit code from the dataset score
python sprint-4-datasets/check_datasets.py --found found.txt --level sample   # exit code from the sample score
```

Both scores are on the one `CHECK` line either way.

## Done when

- With Rucio only: all 11 samples are found and nothing extra (`"sample": {"passed": true}`), from either prompt.
- With the data lookup as well: all 13 datasets are found and nothing extra (`"passed": true`), from either prompt.

# CMS analysis facility sprints

Runnable examples for each sprint of the CMS MCP gateway plan at coffea-casa (UNL).
Each sprint folder holds the task to give an agent, the code to start from, a reference result and one command that says whether the sprint worked.

The plan itself is in the talk "CMS MCP gateway" (AGC-2027 weekly, 08.12.2026).

> **Status.** Shared work by Mohamed Aly and Oksana Shadura (AGC-2027).
> The split "UNL builds / AGC-2027 does" in the talk describes who should own each item later.
> Today both sides are covered by the two of us.

## Sprints

| Sprint | Folder | The agent runs | Checked against | Done when |
| --- | --- | --- | --- | --- |
| 1 | [`sprint-1-notebook`](sprint-1-notebook) | H<sub>T</sub> in 4j1b for one ttbar file, in a notebook in my session | `4j1b_ttbar`, AGC reference, 1 file per sample | the agent runs the cells, reads back the plot and the file, and the check passes |
| 2 | [`sprint-2-agc`](sprint-2-agc) | the full AGC, from Oksana's task and skills, through the notebook tools | all histograms, AGC reference, 2 files per sample | the check passes and the fit runs |
| 3 | [`sprint-3-gateway`](sprint-3-gateway) | sprint 1 again, through the gateway, as two users | same as sprint 1 | two people each start their own image, and see only their own |
| 4 | [`sprint-4-datasets`](sprint-4-datasets) | a description of the AGC samples turned into a dataset list | the datasets the AGC uses | every AGC dataset found, nothing extra |
| 5 | [`sprint-5-batch`](sprint-5-batch) | sprint 1 as an HTCondor job, plus a broken job to repair | same as sprint 1 | the agent finds why the broken job failed and fixes it |
| 6 | [`sprint-6-full`](sprint-6-full) | the AGC from a plain-text plan, with data lookup and dask-histserv | all histograms and the fit, AGC reference | one Integration Challenge style analysis runs end to end |

Sprint 4 can start on a laptop at any time.
Sprints 1, 3 and 5 share one small physics task, so a failure points at the infrastructure, not the analysis.

## Layout

```
common/check_histograms.py   compare a histograms.root with the AGC reference, prints a CHECK line
common/mcp/                  Claude Code configuration for a coffea-casa session
sprint-N-*/README.md         what UNL provides, what we run, how to check
sprint-N-*/task.md           the prompt to give the agent
sprint-N-*/reference/        reference implementation and expected results
external/agc_cms_with_llms   Oksana's AGC harness, pinned (skills, start files, reference histograms)
```

## Getting it

```bash
git clone --recurse-submodules https://github.com/agc-2027/cms-af-sprints
```

The reference histograms come from `external/agc_cms_with_llms/cms_original_agc/reference/`.
They are the outputs of the AGC CMS ttbar reference implementation.
Updating the pin of the submodule updates the reference for every sprint.

## Checking a sprint

Every check ends with one line that an agent can read:

```
CHECK {"passed": true, "compared": 1, "failed": [], "reference": "histos_1_file_per_process.json"}
```

The comparison is `validate_histograms.py` from the AGC.
It allows for one event migrating between neighbouring bins, and skips the contents of `pt_res_up`, which uses random smearing.

## Credits

- The CMS Open Data ttbar analysis and its reference outputs come from the IRIS-HEP [Analysis Grand Challenge](https://github.com/iris-hep/analysis-grand-challenge), through [oshadura/agc_cms_with_llms](https://github.com/oshadura/agc_cms_with_llms).
- The dataset benchmark format follows [agc-2027/agentic-data-lookup](https://github.com/agc-2027/agentic-data-lookup).

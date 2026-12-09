# CMS analysis facility sprints

Agent challenges for the CMS MCP gateway at coffea-casa (UNL).
An agent on a laptop reaches the facility only through the gateway, which starts sessions at coffea.casa and fronts the other services.
Each sprint folder holds the task to give an agent, the code to start from, a reference result and one command that says whether the sprint worked.

## Sprints

Every sprint is one small challenge with the same four parts: the services under test, one question with a known answer, a task to give the agent, and a check that prints a verdict.
The agent has to find and use the tools of the gateway itself, and report which ones it used.
When a service a sprint needs is missing, the agent stops and says what is missing. That report is a result of the sprint, not a failure of the agent.
[`SERVICES.md`](SERVICES.md) lists what each sprint needs and what the gateway has.

| Sprint | Folder | Services under test | Question | Checked against |
| --- | --- | --- | --- | --- |
| 0 | [`sprint-0-direct`](sprint-0-direct) | notebook tools inside the session, reached directly with a hub token | the sprint 1 question, in a session started by hand | same as sprint 1 |
| 1 | [`sprint-1-notebook`](sprint-1-notebook) | session start, notebook tools | H<sub>T</sub> in 4j1b for one ttbar file | `4j1b_ttbar`, AGC reference, 1 file per sample |
| 2 | [`sprint-2-agc`](sprint-2-agc) | session start, notebook tools, Dask | the fitted ttbar normalisation of the full AGC, 2 files per sample | all histograms of the AGC reference, and the reference fit |
| 3 | [`sprint-3-gateway`](sprint-3-gateway) | gateway login for two users | sprint 1 as two users; can one see the other's session? | same as sprint 1; the answer to the second part is no |
| 4 | [`sprint-4-datasets`](sprint-4-datasets) | Rucio tools, data lookup | which CMS datasets does the analysis need? | the 13 datasets the AGC inputs come from, by full name |
| 5 | [`sprint-5-batch`](sprint-5-batch) | batch tools | sprint 1 as a batch job; why did the second job fail? | same as sprint 1, and the recorded cause |
| 6 | [`sprint-6-full`](sprint-6-full) | all of the above, histserv | the fitted ttbar normalisation, from a plain-text plan | datasets, all histograms and the fit |

The histogram, fit and dataset checks are scripts.
Which tools the agent used, who owns a job and who can see a session are read from the agent's report and from the facility, by the person running the sprint.

Sprint 0 is for developers of the facility, not for users: it skips the gateway to test the notebook tools on their own.
Sprint 4 can also run on a laptop against a local `rucio-mcp`.
Sprints 0, 1, 3 and 5 share one small physics task, so a failure points at the infrastructure, not the analysis.

## Layout

```
common/check_histograms.py   compare a histograms.root with the AGC reference, prints a CHECK line
common/mcp/                  how to connect Claude Code to the gateway
SERVICES.md                  what each sprint needs, what UChicago has, what the CMS gateway has
sprint-N-*/README.md         services under test, question, what we run, how to check
sprint-N-*/task.md           the prompt to give the agent
sprint-N-*/reference/        reference implementation and expected results (not for the agent to open)
external/agc_cms_with_llms   the AGC harness, pinned (skills, start files, reference histograms)
```

## Getting it

```bash
git clone --recurse-submodules https://github.com/agc-2027/cms-agentic-afs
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

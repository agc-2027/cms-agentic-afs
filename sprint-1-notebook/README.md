# Sprint 1: an agent in my notebook

Claude Code on a laptop edits, runs and reads a notebook in my own coffea-casa session.
The physics is deliberately small: one histogram from one file, with an exact reference.

## Services under test

- `jupyter-mcp-server` in the session: create a notebook, write and run cells, read outputs and files.
- `jupyter-mcp-tools` in the session: JupyterLab commands, which need an open browser tab.
- xrootd read access to `xrootd-local.unl.edu` from the session.

## Question

What is the H<sub>T</sub> distribution of ttbar events in the 4j1b region, for the first nominal ttbar file of the AGC?
The answer is the histogram `4j1b_ttbar` of the AGC reference for 1 file per sample.

## What UNL provides

1. A test image with `jupyter-mcp-server` and `jupyter-mcp-tools` (Oksana is adding these now).
2. The route to `/user/<name>/mcp` working from outside, including long streaming requests through the proxy.

## What we run

1. Connect Claude Code to the session: [`common/mcp`](../common/mcp).
2. Give the agent [`task.md`](task.md).
3. The agent writes a notebook that rebuilds H<sub>T</sub> in the 4j1b region for the first nominal ttbar file of the AGC, runs it, and reads back the plot and the files it wrote.

No Dask, no coffea, no ServiceX: only `uproot`, `awkward`, `hist` and `matplotlib`, read over xrootd from `xrootd-local.unl.edu`.

## Reference

- [`reference/ht_4j1b.py`](reference/ht_4j1b.py): the reference implementation, a copy of the AGC selection and weight for this one histogram.
- The expected histogram is `4j1b_ttbar` in the AGC reference for 1 file per sample.

The reference script was tested against the AGC processor (coffea 2026.11) on a synthetic NanoAOD file: the two agree to 1e-15.
It has not yet been run on the real file at UNL. That run is the first thing to do in this sprint.

## Check

From the session, in the repository folder:

```bash
python common/check_histograms.py --histos <path to histograms.root> --files-per-sample 1 --only 4j1b_ttbar
```

## Done when

- the agent ran the cells and described the plot it read back,
- it read `summary.json` from the filesystem and quoted the numbers,
- the `CHECK` line says `"passed": true`.

Record what went wrong with the tools (timeouts, lost connection, a tool that needed a browser tab) in the sprint notes. Those are the findings for UNL.

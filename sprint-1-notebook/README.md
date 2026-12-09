# Sprint 1: an agent in my notebook

Claude Code on a laptop starts my session at coffea.casa through the gateway, then writes, runs and reads a notebook in it.
The physics is deliberately small: one histogram from one file, with an exact reference.

## Services under test

- Session control on the gateway: start a session with a chosen image, read its status.
- Notebook tools on the gateway: create a notebook in the session, write and run cells, read outputs and files.
- xrootd read access to `xrootd-local.unl.edu` from the session.

## Question

What is the H<sub>T</sub> distribution of ttbar events in the 4j1b region, for the first nominal ttbar file of the AGC?
The answer is the histogram `4j1b_ttbar` of the AGC reference for 1 file per sample.

## What the facility must provide

- Session start and status on the gateway.
- Notebook tools on the gateway that reach the session, and a session image they can work with.
- The session able to clone this repository and read the AGC inputs.

## What we run

1. Connect Claude Code to the gateway: [`common/mcp`](../common/mcp).
2. Give the agent [`task.md`](task.md), with the name of the image to start.
3. The agent starts the session, writes a notebook that rebuilds H<sub>T</sub> in the 4j1b region for the first nominal ttbar file of the AGC, runs it, and reads back the plot and the files it wrote.

No Dask, no coffea, no ServiceX: only `uproot`, `awkward`, `hist` and `matplotlib`, read over xrootd from `xrootd-local.unl.edu`.

## Reference

- [`reference/ht_4j1b.py`](reference/ht_4j1b.py): the reference implementation, a copy of the AGC selection and weight for this one histogram.
- The expected histogram is `4j1b_ttbar` in the AGC reference for 1 file per sample.

The reference script ran on the real file at coffea.casa in 52 seconds: 1334428 events read, 12693 selected, sum of weights 23450.734, which equals the sum of the reference histogram.
The bin-by-bin check has not been run on that output yet.

## Check

From the session, in the repository folder:

```bash
python common/check_histograms.py --histos <path to histograms.root> --files-per-sample 1 --only 4j1b_ttbar
```

## Done when

- the agent started the session itself, with the image it was given,
- it ran the cells and described the plot it read back,
- it read `summary.json` from the filesystem and quoted the numbers,
- the `CHECK` line says `"passed": true`.

If the agent stops because a service is missing, the sprint is not done, and its report of what is missing is the result.

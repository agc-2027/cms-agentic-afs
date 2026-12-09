---
name: remote-notebook
description: How to develop and run analysis code in a remote JupyterHub session (coffea-casa) through the notebook tools of the facility's MCP gateway, when you have no shell on the facility. Use with the AGC skills whenever the task says to work through the notebook tools.
---

# Working through the notebook tools

You run on the user's laptop. The analysis runs in the user's JupyterHub session at the facility.
Everything you do there goes through the notebook tools of the gateway: list and open notebooks, insert, edit and run cells, read their outputs.
If the gateway has no such tools, stop and say so. Do not look for another way in.
The local filesystem of the laptop is not the session's filesystem.

## Files

- Read and write files in the session from a notebook cell: `pathlib.Path(...).read_text()`, `write_text(...)`, or `%%writefile name.py` for a whole module.
- Run shell commands from a cell with `!command` or `subprocess.run(..., capture_output=True, text=True)` and print the output, so you can read it.
- To edit a long Python file, write it again with `%%writefile`, or patch it from a cell with a small Python replacement. Print the changed lines afterwards.

## Running long code

- Run the pipeline script from a cell with `!MPLBACKEND=Agg python ttbar_analysis_pipeline.py 2>&1 | tail -n 40`, so the cell output stays short.
- A cell that runs for many minutes can outlive the request. If a call times out, do not start the same run again: check in a new cell whether the process is still running (`!pgrep -af ttbar_analysis_pipeline`) and whether output files are being written.
- For a run that will take more than about ten minutes, start it in the background with output to a log file (`!nohup python ttbar_analysis_pipeline.py > run.log 2>&1 &`) and read `run.log` from later cells.

## Dask

- The session has a Dask scheduler at `tls://localhost:8786`; workers are added by an autoscaler and can take a few minutes to appear.
- Never ask for more workers than the task allows.

## Results

- Read plots by opening the saved `.png` with the tools, and describe what you see.
- Quote numbers from files you read back, not from memory of what the code should produce.

## Report

Keep two lists for the user: problems with the analysis, and problems with the tools or the facility (timeouts, lost connection, missing packages, files you could not read, permissions).

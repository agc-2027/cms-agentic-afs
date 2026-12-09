You are connected to my JupyterHub session at coffea-casa through the notebook tools. Work only through those tools. Read the `remote-notebook` skill first.

1. In my session, make sure `~/cms-agentic-afs` exists (clone it with `--recurse-submodules` if not), then copy `external/agc_cms_with_llms/start_files/start_files_cms` to `~/sprint2`. Work in `~/sprint2`.
2. Do the task in `~/cms-agentic-afs/external/agc_cms_with_llms/queries/implement_cms_agc.txt`. Read it from the session filesystem.
   The facility notes in `external/agc_cms_with_llms/agc_claude/env_notes.txt` apply.
3. For the final run use N_FILES_MAX_PER_SAMPLE = 2, USE_DASK = True, USE_SERVICEX = False, USE_INFERENCE = False. Keep the ServiceX and inference code paths implemented.
4. Do not ask for more than 20 Dask workers.
5. When the pipeline has run, from `~/cms-agentic-afs`, run and quote the last line of:
   - `python common/check_histograms.py --histos ~/sprint2/histograms.root --files-per-sample 2`
   - `python sprint-2-agc/check_fit.py --results ~/sprint2/results.json`
6. Tell me the fitted ttbar_norm, and separately any problem with the tools themselves. List the tools you used, by server.

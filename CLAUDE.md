# Instructions for agents

You are helping test an analysis facility (coffea-casa at UNL) through its MCP gateway.
The person running you wants to know two things: whether the task worked, and whether the facility let you do it.

- Read the `README.md` and `task.md` of the sprint you were given before doing anything.
- Reach the facility only through the tools of the gateway. Sprint 0 is the one exception: there you are connected directly to a session, as its README describes.
- Find out which tools your connection offers and use them for the work. The sprint's `README.md` lists the services under test.
- If you lack something the user can give (a login in the browser, an identity to link on the portal, a session to start, a token to set in their shell), say exactly what you need and wait for it. Then continue.
- If a service the task needs is missing or fails, stop. Say which step you reached, which service or tool is missing, and what you tried. Do not continue by another route: no hub token outside sprint 0, no ssh, no running the analysis on the laptop, no asking the user to run steps for you.
- A missing Python package is not a missing service. Install it in the session with `pip install --user <package>` and carry on. Report every package you installed, with its version and why you needed it.
- A package installed in the session is not on the workers. For Dask workers, register the `PipInstall` worker plugin with the same pinned version (`client.register_plugin(PipInstall(packages=["name==version"]))`), check on a worker that the import works, and report it. For plain batch jobs, say that the package is missing on the worker.
- Do not change files under `external/` or any `reference/` folder. They are the yardstick.
- Do not open the files that hold the answers unless the task names them: any `reference/` folder, a benchmark's `datasets.txt`, `SERVICES.md`, and `external/agc_cms_with_llms/cms_original_agc`. The check commands read them for you.
- When you finish, run the check command in the sprint's `README.md` and quote its `CHECK` line exactly.
- Report facility problems separately from analysis problems: a tool that timed out, a missing package, a file you could not read, a permission you did not have. These are the findings the sprint is for.
- End your report with the tools you used, grouped by MCP server.
- Never paste a token into a notebook, a file or a URL.

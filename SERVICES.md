# Services: what the sprints need, and where each one stands

Sprints 1 to 6 run from a laptop through one MCP gateway, which starts JupyterHub sessions at coffea.casa and reaches the other services for the user.
The gateway software is [af-mcp-platform](https://github.com/maniaclab/af-mcp-platform). Its reference deployment is the UChicago ATLAS Analysis Facility, which is the wishlist here: take what works for CMS, adapt the rest.

The column "At UChicago" is read from the public repositories and their documentation, not from a login.
The column "On the CMS gateway" is the tool list a signed-in Claude Code client showed on 2026-12-09: 14 tools.
Seven are the gateway's own (who am I, identity providers, link an identity, usage, list servers, search tools, rate limits), two are `info_facility_info` and `info_ping`, and five act on coffea.casa: `casa_start_server`, `casa_server_status`, `casa_stop_server`, `casa_disk_usage`, `casa_condor_q`.

## Connecting

```bash
claude mcp add --transport http cms-af https://<gateway host>/mcp/
```

The trailing slash is needed. The first tool call opens the facility login in a browser; the client then holds a gateway token that identifies the user and nothing else.
Credentials for the services behind the gateway (hub account, grid certificate) are linked once on the portal's Identities page and never reach the client.
The CMS portal is https://mcp-portal.opendataaf-dev.flatiron.hollandhpc.org. Its Overview page shows the gateway address under "Connect to this endpoint".

## Services

| Service | Sprints | What the sprint needs from it | At UChicago | On the CMS gateway | To make it work for CMS |
| --- | --- | --- | --- | --- | --- |
| Session control: [af-jupyterhub-mcp](https://github.com/maniaclab/af-jupyterhub-mcp) | 1, 2, 3, 6 | start a session on a chosen image, list, stop | 7 tools: `create_jupyter_server`, `list_jupyter_servers`, `get_jupyter_server`, `stop_jupyter_server`, `delete_jupyter_server`, `list_supported_images`, `list_sites` | `casa_start_server`, `casa_server_status`, `casa_stop_server`; no tool lists the images | point it at the coffea.casa hub; register the gateway as an OAuth client of that hub with scopes `servers!user`, `access:servers!user`, `read:users:name!user`; allow named servers; list the coffea-casa images |
| Notebook tools, through the same server | 0 (directly), 1, 2, 3, 6 | create a notebook, write and run cells, read outputs and files | 17 `nb_*` tools, forwarded to `jupyter-mcp-server` inside the session through the hub proxy | none | the session image must contain `jupyterhub-singleuser` and `jupyter-mcp-server` |
| JupyterLab commands, through the same server | 0 (directly), 1 | drive the open JupyterLab tab | 52 `nb_ui_*` tools, need `jupyter-mcp-tools` in the image and an open browser tab | none | add `jupyter-mcp-tools` to the image |
| Files: [af-filesystem-mcp](https://github.com/maniaclab/af-filesystem-mcp) | 5, 6 | read job logs and outputs without a session | 4 read-only tools: `fs_list`, `fs_read`, `fs_stat`, `fs_grep`, limited to the user's own home and data folders | `casa_disk_usage` only | mount the coffea.casa home storage where the server runs; map gateway users to their POSIX accounts |
| Data lookup: [rucio-mcp](https://github.com/kratsg/rucio-mcp) | 4, 6 | find datasets by description, read-only | deployed for ATLAS with an x509 proxy; a hosted server at `rucio-mcp.af.uchicago.edu` has a CMS endpoint | none | a CMS Rucio credential per user: an x509 proxy from the user's grid certificate, or a CMS IAM token |
| Batch: [golang-htcondor](https://github.com/bbockelm/golang-htcondor) MCP server | 5, 6 | submit, watch, read logs, resubmit, as the user | deployed; the gateway gets an HTCondor token for the user's POSIX identity from [condor-token-service](https://github.com/maniaclab/condor-token-service) | `casa_condor_q`, read-only; no submit | run the token service next to the coffea.casa pool; decide which access point the jobs are submitted from |
| ServiceX: [servicex-mcp](https://github.com/maniaclab/servicex-mcp) | 2, 6 (optional) | submit and follow transforms | 11 tools, among them `servicex_submit_query`, `servicex_get_transform_status`, `servicex_get_structure` | none | a ServiceX instance at coffea.casa that transforms the AGC inputs; the user's ServiceX refresh token linked on the portal |
| Dask | 2, 6 | scale the processing | no MCP server; used from inside the session | none | nothing on the gateway; a worker limit per user at the facility |
| histserv | 6 | hold large histograms outside the workers | not part of the UChicago deployment | none | not started; outside the wishlist |

## What follows for the sprints

- Sprint 0 needs no gateway service, only `jupyter-mcp-server` in the session image and the hub proxy route to it.
- What works through the CMS gateway now: log in, start a session, read its status, read disk usage, read the batch queue, stop the session. Nothing can yet be run inside the session from the laptop.
- Sprints 1 and 2 need the first two rows. Session control is there; the notebook tools are the missing piece.
- Sprint 3 needs nothing beyond sprint 1: every tool acts on the caller's own servers, and no tool takes an owner argument.
- Sprint 4 is the only sprint that can run with no CMS deployment, against a local `rucio-mcp`.
- Sprint 5 needs the batch row, and reads better with the files row.
- Sprint 6 needs every row except ServiceX.

## Checked in a session at coffea.casa

From `_temp/run_all.sh` on 2026-12-09, image `hub.opensciencegrid.org/coffea-casa/cc-dask-combine-alma9:2026.12.01`.

| What | Result |
| --- | --- |
| Analysis packages | uproot 5.7.7, awkward 2.14.0, hist 2.12.1, coffea 2026.11.0, dask 2026.8.0, cabinetry 0.6.0, pyhf 0.7.6, correctionlib 2.9.0, servicex 3.4.0, histserv 0.1.9 |
| xgboost | not installed |
| `jupyter-mcp-server`, `jupyter-mcp-tools` | not installed, so sprint 0 and the UChicago notebook tools cannot work with this image |
| Another MCP server in the image | the server extension `jupyter_server_mcp` 0.3.0 is enabled; how it is reached and what it offers is not known |
| AGC input over xrootd | the sprint 1 file opens, 1334428 events |
| Sprint 1 reference | runs in 52 seconds, sum of weights equals the reference |
| Dask | a scheduler answers at `tls://localhost:8786` with 0 workers; no worker came in 9 minutes, then the scheduler connection was lost |
| HTCondor from the session | `condor_submit` works, pool of 503 slots, 237 unclaimed; jobs run as `cms-jovyan`, the same account name in every session |
| Sprint 5 jobs as written | both held: the access point cannot read `transfer_input_files` from the session's home folder |
| Rucio | the `rucio` client is installed; no configuration file and no grid proxy in the session |
| ServiceX | client and `~/.servicex` present; no transform tried |
| Other users in the environment | the session's environment variables list the Dask services of other users by name |

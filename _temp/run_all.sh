#!/bin/bash
# Collects facts about the facility session, to check what the READMEs and tasks claim.
# Run in a terminal of the JupyterHub session, from anywhere:
#     bash _temp/run_all.sh
# Everything goes to _temp/output/report.txt. Send that file back.
# Quick steps come first. The last two are slow (batch jobs, a 2-files-per-sample AGC run);
# skip them with: SKIP_SLOW=1 bash _temp/run_all.sh
set -u
cd "$(dirname "$0")/.."
mkdir -p _temp/output
REPORT=_temp/output/report.txt
: > "$REPORT"

step() {  # step <time limit> <command...>
    local limit=$1
    shift
    echo "running: $*"
    {
        echo
        echo "================ $* (limit $limit)"
        timeout "$limit" "$@" 2>&1
        echo "---------------- exit code $?"
    } >> "$REPORT"
}

step 2m  python _temp/01_environment.py
step 5m  python _temp/02_packages.py
step 2m  bash   _temp/03_mcp_in_session.sh
step 5m  python _temp/04_xrootd.py
step 20m bash   _temp/05_sprint1_reference.sh
step 10m python _temp/06_dask.py
step 2m  bash   _temp/07_tools_present.sh
if [ "${SKIP_SLOW:-0}" != "1" ]; then
    step 20m bash _temp/08_htcondor_jobs.sh
    step 90m bash _temp/09_agc_reference_run.sh
fi
echo "done: $REPORT"

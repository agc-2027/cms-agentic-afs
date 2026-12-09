#!/bin/bash
# Collects facts about the facility session, to check what the READMEs and tasks claim.
# Run in a terminal of the JupyterHub session, from anywhere:
#     bash _temp/run_all.sh
# Everything goes to _temp/output/report.txt. Send that file back.
# Quick steps come first. The last two are slow (batch jobs, a 2-files-per-sample AGC run);
# skip them with: SKIP_SLOW=1 bash _temp/run_all.sh
# Ctrl-C stops the run and keeps what the report has so far.
set -u
cd "$(dirname "$0")/.."
if [ ! -f external/agc_cms_with_llms/cms_original_agc/validate_histograms.py ]; then
    echo "The submodule is missing. Run this first, then start again:"
    echo "    git submodule update --init"
    exit 1
fi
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
    } >> "$REPORT"
    # In the background, so that Ctrl-C reaches this script at once instead of after the step.
    timeout "$limit" "$@" >> "$REPORT" 2>&1 &
    STEP_PID=$!
    wait "$STEP_PID"
    echo "---------------- exit code $?" >> "$REPORT"
    STEP_PID=
}

stop() {
    echo
    echo "interrupted, stopping the running step"
    if [ -n "$STEP_PID" ]; then
        # timeout leads its own process group, so this ends the step and everything it started
        kill -TERM -- "-$STEP_PID" 2>/dev/null
        kill -TERM "$STEP_PID" 2>/dev/null
    fi
    echo "---------------- interrupted by the user" >> "$REPORT"
    echo "partial report: $REPORT"
    exit 130
}
STEP_PID=
trap stop INT TERM

step 2m  python _temp/01_environment.py
step 5m  python _temp/02_packages.py
step 5m  python _temp/03_xrootd.py
step 20m bash   _temp/04_sprint1_reference.sh
step 10m python _temp/05_dask.py
step 2m  bash   _temp/06_tools_present.sh
if [ "${SKIP_SLOW:-0}" != "1" ]; then
    step 20m bash _temp/07_htcondor_jobs.sh
    step 90m bash _temp/08_agc_reference_run.sh
fi
echo "done: $REPORT"

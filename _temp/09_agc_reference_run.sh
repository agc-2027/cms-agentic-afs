#!/bin/bash
# Run the AGC reference implementation on 2 files per sample in a fresh copy, then check its histograms.
# The fit result printed at the end is the number that belongs in sprint-2-agc/reference/fit_2_files.json.
repo=$(pwd)
run=$(mktemp -d ~/agc_reference_run.XXXXXX)
cp -r external/agc_cms_with_llms/cms_original_agc/. "$run"
cd "$run" || exit 1
sed -i \
    -e 's/^N_FILES_MAX_PER_SAMPLE = .*/N_FILES_MAX_PER_SAMPLE = 2/' \
    -e 's/^USE_DASK = .*/USE_DASK = True/' \
    -e 's/^USE_SERVICEX = .*/USE_SERVICEX = False/' \
    -e 's/^USE_INFERENCE = .*/USE_INFERENCE = False/' \
    ttbar_analysis_pipeline.py
echo "run folder: $run"
grep -n -E '^(N_FILES_MAX_PER_SAMPLE|USE_DASK|USE_SERVICEX|USE_INFERENCE) = ' ttbar_analysis_pipeline.py
start=$(date +%s)
MPLBACKEND=Agg python ttbar_analysis_pipeline.py > run.log 2>&1
echo "pipeline exit code: $?"
echo "run time: $(( $(date +%s) - start )) seconds"
grep -n 'fit result for ttbar_norm' run.log
echo "--- last 30 lines of run.log"
tail -n 30 run.log
cd "$repo" && python common/check_histograms.py --histos "$run/histograms.root" --files-per-sample 2 2>&1 | tail -n 12

#!/bin/bash
# Run the sprint 1 reference on the real file and check it against the AGC reference histogram.
out=_temp/output/sprint1
mkdir -p "$out"
start=$(date +%s)
python sprint-1-notebook/reference/ht_4j1b.py --outdir "$out" 2>&1 | tail -n 25
echo "run time: $(( $(date +%s) - start )) seconds"
python common/check_histograms.py --histos "$out/histograms.root" --files-per-sample 1 --only 4j1b_ttbar 2>&1 | tail -n 5

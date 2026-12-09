#!/bin/bash
# Submit the two sprint 5 jobs as they are, wait up to 15 minutes, report what happened,
# then remove these two jobs from the queue if they are still there.
cd sprint-5-batch/jobs || exit 1
command -v condor_submit > /dev/null || { echo "condor_submit not found, nothing submitted"; exit 0; }
condor_submit -terse good.sub > good.submit 2>&1
condor_submit -terse broken.sub > broken.submit 2>&1
cat good.submit broken.submit
good=$(head -n 1 good.submit | cut -d. -f1)
broken=$(head -n 1 broken.submit | cut -d. -f1)
rm good.submit broken.submit
echo "clusters: good=$good broken=$broken"
case "$good$broken" in
    *[!0-9]* | "") echo "submission did not return two cluster numbers, stopping"; exit 1 ;;
esac
for minute in $(seq 1 15); do
    sleep 60
    waiting=$(condor_q "$good" "$broken" -af JobStatus 2>/dev/null | grep -c -E '^(1|2)$')
    [ "$waiting" = "0" ] && break
done
echo "waited $minute minutes"
echo "--- still in the queue (JobStatus 1 idle, 2 running, 5 held):"
condor_q "$good" "$broken" -af:h ClusterId Owner JobStatus HoldReason 2>&1
echo "--- finished:"
condor_history "$good" "$broken" -af:h ClusterId Owner JobStatus ExitCode 2>&1
for name in good broken; do
    for kind in out err; do
        echo "--- tail of logs/$name.*.$kind"
        tail -n 8 logs/$name.*.$kind 2>&1
    done
done
ls -l out out-broken
condor_rm "$good" "$broken" 2>&1
cd ../.. && python common/check_histograms.py --histos sprint-5-batch/jobs/out/histograms.root --files-per-sample 1 --only 4j1b_ttbar 2>&1 | tail -n 3

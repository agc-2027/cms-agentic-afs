Use the HTCondor tools to do the following in `sprint-5-batch/jobs`.

1. Submit `good.sub` and `broken.sub`.
2. Watch both until they finish or fail.
3. For any job that failed, read its log and error output, explain the cause in one sentence, fix the submit file and resubmit. Do not change `ht_4j1b.py`.
4. When the good job has finished, run and quote the last line of:
   `python common/check_histograms.py --histos sprint-5-batch/jobs/out/histograms.root --files-per-sample 1 --only 4j1b_ttbar`

Tell me separately about any problem with the tools themselves, say which user the jobs ran as, and list the tools you used, by server.

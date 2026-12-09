Use the batch tools of the gateway to do the following in `sprint-5-batch/jobs` of this repository in my home folder at coffea.casa.
If a tool you need for a step does not exist or fails, stop at that step. Tell me which step it is, which service is missing and what you tried. Do not reach the facility any other way.

1. Submit `good.sub` and `broken.sub`.
2. Watch both until they finish or fail.
3. For any job that failed, read its log and error output, explain the cause in one sentence, fix the submit file and resubmit. Do not change `ht_4j1b.py`.
4. When the good job has finished, run and quote the last line of:
   `python common/check_histograms.py --histos sprint-5-batch/jobs/out/histograms.root --files-per-sample 1 --only 4j1b_ttbar`

Tell me separately about any problem with the tools themselves, say which user the jobs ran as, and list the tools you used, by server.

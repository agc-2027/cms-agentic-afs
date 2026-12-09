Use the Rucio tools (and the data lookup, if connected) to find the CMS datasets this analysis needs. Do not use any list of datasets or files you find in this or other repositories.

<paste one of benchmarks/cms/agc-cms-open-data-ttbar/prompt*.txt here>

Write the datasets you choose to `found.txt`, one full CMS dataset name (`/PRIMARY/PROCESSED/TIER`) per line, and say in one line why you chose each.
Then run and quote the last line of:
`python sprint-4-datasets/check_datasets.py --found found.txt`

Tell me separately about any problem with the tools themselves, including credentials, and list the tools you used, by server.

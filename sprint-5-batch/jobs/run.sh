#!/bin/bash
# Runs the sprint 1 reference script on one file. Arguments are passed through to ht_4j1b.py.
set -euo pipefail
python3 ht_4j1b.py --outdir . "$@"

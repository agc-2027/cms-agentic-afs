"""Score a list of datasets found by an agent against a benchmark's datasets.txt.

Entries are compared by CMS primary dataset name, the first part of /PRIMARY/PROCESSED/TIER,
so a MiniAOD name found in Rucio or DAS matches the NanoAOD folder the AGC reads.
Lines may carry a comment after '#'.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def primary(name: str) -> str:
    return name.split("#")[0].strip().strip("/").split("/")[0]


def read(path: Path) -> set[str]:
    return {primary(line) for line in path.read_text().splitlines() if primary(line)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--found", required=True, help="text file, one dataset per line")
    parser.add_argument("--benchmark", default=str(Path(__file__).parent / "benchmarks/cms/agc-cms-open-data-ttbar"))
    args = parser.parse_args()

    expected = read(Path(args.benchmark) / "datasets.txt")
    found = read(Path(args.found))
    verdict = {
        "passed": found == expected,
        "recall": round(len(found & expected) / len(expected), 3),
        "precision": round(len(found & expected) / len(found), 3) if found else 0.0,
        "missing": sorted(expected - found),
        "extra": sorted(found - expected),
    }
    print("CHECK " + json.dumps(verdict))
    return 0 if verdict["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())

"""Score a list of datasets found by an agent against a benchmark's datasets.txt.

Entries are compared by full CMS dataset name, /PRIMARY/PROCESSED/TIER,
so the same sample from another campaign or data tier does not match.
Lines may carry a comment after '#'.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def dataset(line: str) -> str:
    return line.split("#")[0].strip()


def read(path: Path) -> set[str]:
    return {dataset(line) for line in path.read_text().splitlines() if dataset(line)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--found", required=True, help="text file, one full dataset name per line")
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

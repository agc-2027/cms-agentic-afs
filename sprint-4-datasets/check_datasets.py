"""Score a list of datasets found by an agent against a benchmark's datasets.txt.

Two scores:

- dataset (the verdict's "passed"): full CMS dataset names, /PRIMARY/PROCESSED/TIER,
  must match exactly, so the same sample from another campaign, data tier or
  extension does not match.
- sample (the verdict's "sample"): names are compared with the extension and
  version removed from the processed dataset (..._v12_ext3-v1 -> ..._v12), so
  any extension of the right sample counts. Rucio lists every extension of a
  sample but cannot tell which ones are in the CMS Open Data release, so this
  is the score a Rucio-only lookup can reach.

Lines may carry a comment after '#'. The exit code follows --level.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

_EXTENSION = re.compile(r"(_ext\d+)?-v\d+$")


def dataset(line: str) -> str:
    return line.split("#")[0].strip()


def read(path: Path) -> set[str]:
    return {dataset(line) for line in path.read_text().splitlines() if dataset(line)}


def sample(name: str) -> str:
    """The dataset name without the extension and version of its processed dataset."""
    parts = name.split("/")
    if len(parts) == 4:
        parts[2] = _EXTENSION.sub("", parts[2])
    return "/".join(parts)


def score(found: set[str], expected: set[str]) -> dict:
    return {
        "passed": found == expected,
        "recall": round(len(found & expected) / len(expected), 3),
        "precision": round(len(found & expected) / len(found), 3) if found else 0.0,
        "missing": sorted(expected - found),
        "extra": sorted(found - expected),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--found", required=True, help="text file, one full dataset name per line")
    parser.add_argument("--benchmark", default=str(Path(__file__).parent / "benchmarks/cms/agc-cms-open-data-ttbar"))
    parser.add_argument("--level", choices=["dataset", "sample"], default="dataset",
                        help="which score sets the exit code (default: dataset)")
    args = parser.parse_args()

    expected = read(Path(args.benchmark) / "datasets.txt")
    found = read(Path(args.found))
    verdict = score(found, expected)
    verdict["sample"] = score({sample(d) for d in found}, {sample(d) for d in expected})
    print("CHECK " + json.dumps(verdict))
    passed = verdict["passed"] if args.level == "dataset" else verdict["sample"]["passed"]
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())

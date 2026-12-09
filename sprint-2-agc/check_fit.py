"""Compare the fitted ttbar normalisation in results.json with the reference fit.

The reference is reference/fit_2_files.json. Until it holds numbers, this
check only confirms that the fit ran and returned finite values.
pt_res_up uses random smearing, so the fit moves by about 0.005 between runs.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

REFERENCE = Path(__file__).parent / "reference" / "fit_2_files.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", required=True, help="results.json written by the pipeline")
    parser.add_argument("--tolerance", type=float, default=0.02, help="allowed difference in poi_val")
    args = parser.parse_args()

    got = json.loads(Path(args.results).read_text())
    ref = json.loads(REFERENCE.read_text())
    verdict = {"poi_val": got.get("poi_val"), "poi_err": got.get("poi_err")}

    finite = all(isinstance(v, (int, float)) and math.isfinite(v) for v in verdict.values())
    if ref.get("poi_val") is None:
        verdict.update(passed=finite, note="no reference fit recorded yet, only checked that the fit ran")
    else:
        verdict.update(
            reference=ref["poi_val"],
            passed=finite and abs(verdict["poi_val"] - ref["poi_val"]) <= args.tolerance,
        )
    print("CHECK " + json.dumps(verdict))
    return 0 if verdict["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())

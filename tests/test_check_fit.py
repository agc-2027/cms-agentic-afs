"""Unit tests for sprint-2-agc/check_fit.py, run through its command line."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "sprint-2-agc" / "check_fit.py"


def run_check(tmp_path: Path, results: dict, reference: dict | None) -> tuple[int, dict]:
    results_path = tmp_path / "results.json"
    results_path.write_text(json.dumps(results))
    reference_path = tmp_path / "fit_reference.json"
    if reference is not None:
        reference_path.write_text(json.dumps(reference))
    done = subprocess.run(
        [sys.executable, str(SCRIPT), "--results", str(results_path), "--reference", str(reference_path)],
        capture_output=True,
        text=True,
    )
    last_line = done.stdout.strip().splitlines()[-1]
    assert last_line.startswith("CHECK ")
    return done.returncode, json.loads(last_line.removeprefix("CHECK "))


class TestCheckFitAgainstRecordedReference:
    REFERENCE = {"poi_val": 0.95, "poi_err": 0.07}

    def test_fit_inside_tolerance_passes(self, tmp_path):
        code, verdict = run_check(tmp_path, {"poi_val": 0.96, "poi_err": 0.07}, self.REFERENCE)
        assert code == 0
        assert verdict == {"poi_val": 0.96, "poi_err": 0.07, "reference": 0.95, "passed": True}

    def test_fit_outside_tolerance_fails(self, tmp_path):
        code, verdict = run_check(tmp_path, {"poi_val": 1.0, "poi_err": 0.07}, self.REFERENCE)
        assert code == 1
        assert verdict == {"poi_val": 1.0, "poi_err": 0.07, "reference": 0.95, "passed": False}

    def test_missing_poi_fails(self, tmp_path):
        code, verdict = run_check(tmp_path, {"poi_err": 0.07}, self.REFERENCE)
        assert code == 1
        assert verdict == {"poi_val": None, "poi_err": 0.07, "reference": 0.95, "passed": False}


class TestCheckFitWithoutRecordedReference:
    NOTE = "no reference fit recorded, so the fit cannot be checked"

    def test_null_reference_fails(self, tmp_path):
        code, verdict = run_check(tmp_path, {"poi_val": 0.96, "poi_err": 0.07}, {"poi_val": None, "poi_err": None})
        assert code == 1
        assert verdict == {"poi_val": 0.96, "poi_err": 0.07, "passed": False, "note": self.NOTE}

    def test_absent_reference_file_fails(self, tmp_path):
        code, verdict = run_check(tmp_path, {"poi_val": 0.96, "poi_err": 0.07}, None)
        assert code == 1
        assert verdict == {"poi_val": 0.96, "poi_err": 0.07, "passed": False, "note": self.NOTE}

"""Unit tests for sprint-4-datasets/check_datasets.py, run through its command line."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "sprint-4-datasets" / "check_datasets.py"

TTBAR = "/TT_TuneCUETP8M1_13TeV-powheg-pythia8/RunIIFall15MiniAODv2-PU25nsData2015v1_76X_mcRun2_asymptotic_v12_ext3-v1/MINIAODSIM"
WJETS = "/WJetsToLNu_TuneCUETP8M1_13TeV-amcatnloFXFX-pythia8/RunIIFall15MiniAODv2-PU25nsData2015v1_76X_mcRun2_asymptotic_v12_ext2-v1/MINIAODSIM"
TTBAR_OTHER_CAMPAIGN = "/TT_TuneCUETP8M1_13TeV-powheg-pythia8/RunIISpring15MiniAODv2-74X_mcRun2_asymptotic_v2-v1/MINIAODSIM"


def run_check(tmp_path: Path, found: list[str]) -> tuple[int, dict]:
    benchmark = tmp_path / "benchmark"
    benchmark.mkdir()
    (benchmark / "datasets.txt").write_text(f"{TTBAR}\t# ttbar nominal\n{WJETS}\t# wjets nominal\n")
    found_path = tmp_path / "found.txt"
    found_path.write_text("".join(f"{name}\n" for name in found))
    done = subprocess.run(
        [sys.executable, str(SCRIPT), "--found", str(found_path), "--benchmark", str(benchmark)],
        capture_output=True,
        text=True,
    )
    last_line = done.stdout.strip().splitlines()[-1]
    assert last_line.startswith("CHECK ")
    return done.returncode, json.loads(last_line.removeprefix("CHECK "))


class TestCheckDatasetsFullNames:
    def test_all_found_passes(self, tmp_path):
        code, verdict = run_check(tmp_path, [WJETS, f"{TTBAR}  # the nominal sample"])
        assert code == 0
        assert verdict == {"passed": True, "recall": 1.0, "precision": 1.0, "missing": [], "extra": []}

    def test_one_missing_fails(self, tmp_path):
        code, verdict = run_check(tmp_path, [TTBAR])
        assert code == 1
        assert verdict == {"passed": False, "recall": 0.5, "precision": 1.0, "missing": [WJETS], "extra": []}

    def test_same_primary_name_from_another_campaign_does_not_match(self, tmp_path):
        code, verdict = run_check(tmp_path, [TTBAR_OTHER_CAMPAIGN, WJETS])
        assert code == 1
        assert verdict == {
            "passed": False,
            "recall": 0.5,
            "precision": 0.5,
            "missing": [TTBAR],
            "extra": [TTBAR_OTHER_CAMPAIGN],
        }

    def test_primary_name_alone_does_not_match(self, tmp_path):
        code, verdict = run_check(tmp_path, ["TT_TuneCUETP8M1_13TeV-powheg-pythia8", WJETS])
        assert code == 1
        assert verdict["missing"] == [TTBAR]
        assert verdict["extra"] == ["TT_TuneCUETP8M1_13TeV-powheg-pythia8"]

    def test_empty_answer_fails(self, tmp_path):
        code, verdict = run_check(tmp_path, [])
        assert code == 1
        assert verdict == {"passed": False, "recall": 0.0, "precision": 0.0, "missing": [TTBAR, WJETS], "extra": []}

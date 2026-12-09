"""Sprint 1 reference implementation.

H_T of the selected jets in the 4j1b region, for the first nominal ttbar file of
the AGC CMS Open Data ttbar analysis.
The selection and the weight are copied from TtbarAnalysis.process in
external/agc_cms_with_llms/cms_original_agc/ttbar_analysis_pipeline.py,
nominal variation only.
It needs only uproot, awkward, hist and matplotlib, so it runs in a plain
notebook with no Dask and no coffea.

The result must equal the histogram "4j1b_ttbar" in
reference/histos_1_file_per_process.json of the AGC.

Outputs, written to --outdir:
    histograms.root  one histogram, named 4j1b_ttbar
    ht_4j1b.png      the plot
    summary.json     events read, events selected, sum of weights
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import awkward as ak
import hist
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import uproot  # noqa: E402

# First file of ttbar / nominal in nanoaod_inputs.json, read over xrootd as on coffea-casa
FILE = (
    "root://xrootd-local.unl.edu:1094//store/user/AGC/nanoAOD/TT_TuneCUETP8M1_13TeV-powheg-pythia8/"
    "cmsopendata2015_ttbar_19980_PU25nsData2015v1_76X_mcRun2_asymptotic_v12_ext3-v1_00000_0000.root"
)
NEVTS_TOTAL = 1334428  # nevts of that file in nanoaod_inputs.json
XSEC = 396.87 + 332.97  # pb, ttbar in utils/file_input.py
LUMI = 3378  # /pb
B_TAG_THRESHOLD = 0.5
TIGHT_LEPTON_VETO_BIT = 2  # Jet_jetId bit used by coffea's isTightLeptonVeto

BRANCHES = [
    "Electron_pt", "Electron_eta", "Electron_cutBased", "Electron_sip3d",
    "Muon_pt", "Muon_eta", "Muon_tightId", "Muon_sip3d", "Muon_pfRelIso04_all",
    "Jet_pt", "Jet_eta", "Jet_jetId", "Jet_btagCSVV2",
]


def select_4j1b(ev: ak.Array) -> ak.Array:
    """Return H_T of the selected jets, for events in the 4j1b region."""
    good_el = (ev.Electron_pt > 30) & (abs(ev.Electron_eta) < 2.1) & (ev.Electron_cutBased == 4) & (ev.Electron_sip3d < 4)
    good_mu = (
        (ev.Muon_pt > 30) & (abs(ev.Muon_eta) < 2.1) & ev.Muon_tightId
        & (ev.Muon_sip3d < 4) & (ev.Muon_pfRelIso04_all < 0.15)
    )
    good_jet = (ev.Jet_pt > 30) & (abs(ev.Jet_eta) < 2.4) & ((ev.Jet_jetId & (1 << TIGHT_LEPTON_VETO_BIT)) != 0)

    jet_pt = ev.Jet_pt[good_jet]
    n_btag = ak.sum(ev.Jet_btagCSVV2[good_jet] > B_TAG_THRESHOLD, axis=1)
    n_lep = ak.sum(good_el, axis=1) + ak.sum(good_mu, axis=1)

    in_region = (n_lep == 1) & (ak.num(jet_pt) >= 4) & (n_btag == 1)
    return ak.sum(jet_pt[in_region], axis=1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=FILE, help="NanoAOD file (default: the AGC ttbar file at UNL)")
    parser.add_argument("--nevts-total", type=int, default=NEVTS_TOTAL)
    parser.add_argument("--outdir", default=".")
    args = parser.parse_args()

    weight = XSEC * LUMI / args.nevts_total
    h = hist.Hist.new.Reg(25, 50, 550, name="observable", label="observable [GeV]").Weight()

    n_read = n_selected = 0
    for ev in uproot.iterate(f"{args.input}:Events", BRANCHES, step_size="100 MB"):
        ht = select_4j1b(ev)
        h.fill(observable=ht, weight=np.full(len(ht), weight))
        n_read += len(ev)
        n_selected += len(ht)

    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    with uproot.recreate(out / "histograms.root") as f:
        f["4j1b_ttbar"] = h

    fig, ax = plt.subplots()
    h.plot1d(ax=ax, histtype="fill")
    ax.set_xlabel(r"$H_T$ [GeV]")
    ax.set_title("ttbar, 4j1b, one file")
    fig.savefig(out / "ht_4j1b.png", dpi=120)

    summary = {"events_read": n_read, "events_selected": n_selected, "sum_of_weights": float(h.sum(flow=True).value)}
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()

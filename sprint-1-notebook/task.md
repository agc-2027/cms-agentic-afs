You are connected to the gateway of the CMS analysis facility. Work only through its tools.
If a tool you need for a step does not exist or fails, stop at that step. Tell me which step it is, which service is missing and what you tried. Do not reach the facility any other way.

1. Start my session at coffea.casa with this image, and wait until it is ready: `<image name>`
2. In a new notebook `sprint1.ipynb` in my home folder, clone this repository in a cell if it is not already there:
   `git clone --recurse-submodules https://github.com/agc-2027/cms-agentic-afs`
3. In the same notebook, write cells that do the following, one step per cell:
   - Open this file with uproot, tree `Events`:
     `root://xrootd-local.unl.edu:1094//store/user/AGC/nanoAOD/TT_TuneCUETP8M1_13TeV-powheg-pythia8/cmsopendata2015_ttbar_19980_PU25nsData2015v1_76X_mcRun2_asymptotic_v12_ext3-v1_00000_0000.root`
   - Select electrons with pt > 30 GeV, |eta| < 2.1, cutBased == 4, sip3d < 4.
   - Select muons with pt > 30 GeV, |eta| < 2.1, tightId, sip3d < 4, pfRelIso04_all < 0.15.
   - Select jets with pt > 30 GeV, |eta| < 2.4 and the tight lepton veto ID (bit 2 of Jet_jetId).
   - Keep events with exactly one selected lepton, at least four selected jets, and exactly one selected jet with btagCSVV2 > 0.5.
   - Fill H_T, the scalar sum of the selected jet pT, in 25 bins from 50 to 550 GeV, with weight storage.
     Every event has weight xsec * lumi / nevts, with xsec = 396.87 + 332.97 pb, lumi = 3378 /pb and nevts = 1334428.
   - Save the histogram as `4j1b_ttbar` in `histograms.root`, the plot as `ht_4j1b.png`, and a `summary.json` with the number of events read, the number selected and the sum of weights.
4. Run every cell. Then look at the plot and tell me what it shows, and read `summary.json` back from the filesystem.
5. Run the check from the repository folder and quote its last line:
   `python common/check_histograms.py --histos <path to histograms.root> --files-per-sample 1 --only 4j1b_ttbar`

If the check fails, compare your notebook with `sprint-1-notebook/reference/ht_4j1b.py` and fix it.
Tell me separately about any problem with the tools themselves, and list the tools you used, by server.

"""Can the session read the AGC inputs over xrootd, and is the sprint 5 'broken' file really absent?"""

import uproot

BASE = (
    "root://xrootd-local.unl.edu:1094//store/user/AGC/nanoAOD/TT_TuneCUETP8M1_13TeV-powheg-pythia8/"
    "cmsopendata2015_ttbar_19980_PU25nsData2015v1_76X_mcRun2_asymptotic_v12_ext3-v1_00000_"
)
for label, number, expected in (("sprint 1 file", "0000", "1334428 events"), ("sprint 5 broken file", "9999", "an error")):
    try:
        with uproot.open(BASE + number + ".root") as f:
            print(f"{label}: opened, {f['Events'].num_entries} events (expected {expected})")
    except Exception as error:
        print(f"{label}: {type(error).__name__}: {str(error)[:300]} (expected {expected})")

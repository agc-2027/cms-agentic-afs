# Analysis plan: ttbar cross section in lepton+jets, CMS 2015 open data

Measure the normalisation of top quark pair production relative to the prediction, in CMS proton-proton collisions at 13 TeV from 2015 (integrated luminosity 3378 /pb).

## Samples

Simulation only: nominal ttbar; ttbar with another matrix-element generator, another parton shower, and scale up and down; single top in the s-channel, t-channel and tW; W+jets with a leptonic W decay.
Find the datasets yourself. Normalise each sample to its cross section and the luminosity.

## Selection

- Exactly one electron or muon with pT > 30 GeV and |eta| < 2.1, tight identification, small impact parameter significance, and for muons relative isolation below 0.15.
- At least four jets with pT > 30 GeV, |eta| < 2.4, tight ID with lepton veto.
- Control region 4j1b: exactly one b-tagged jet (CSVv2 > 0.5). Observable: H_T of the selected jets.
- Signal region 4j2b: at least two b-tagged jets. Observable: the mass of the three-jet combination with at least one b-tag and the largest pT.
- 25 bins from 50 to 550 GeV in both regions.

## Uncertainties

Jet energy scale up by 3 %, jet energy resolution smearing, four b-tagging weight variations, a W+jets scale variation, and the alternative ttbar samples as two-point variations.

## Result

Build pseudodata as the average of the two alternative-generator ttbar samples (matrix element and parton shower) plus W+jets, fit the ttbar normalisation with cabinetry and pyhf, and save the histograms to `histograms.root` and the result to `results.json` as `{"poi_val": ..., "poi_err": ...}`.
Use histserv for the histograms if they do not fit in memory on the workers.

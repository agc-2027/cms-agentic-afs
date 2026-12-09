# Analysis plan: ttbar cross section in lepton+jets, CMS 2015 open data

Measure the normalisation of top quark pair production relative to the prediction, in CMS proton-proton collisions at 13 TeV from 2015 (integrated luminosity 3378 /pb).

Work only through the tools of the facility gateway. If a tool you need for a step does not exist or fails, stop at that step. Tell me which step it is, which service is missing and what you tried. Do not reach the facility any other way.

## Samples

Simulation only: nominal ttbar; ttbar with another matrix-element generator, another parton shower, and scale up and down; single top in the s-channel, t-channel (top and antitop) and tW (top and antitop); W+jets with a leptonic W decay.

1. Find the CMS datasets yourself with the Rucio tools. Write their full names to `found.txt`, one per line, and run `python sprint-4-datasets/check_datasets.py --found found.txt`.
2. The analysis reads a NanoAOD conversion of these datasets, stored at UNL in one folder per primary dataset name. The file catalogue is `external/agc_cms_with_llms/start_files/start_files_cms/nanoaod_inputs.json`. It groups the files by process and variation, and gives the number of events of each file.
3. For each process and variation use the first N files in catalogue order, where N is the files-per-sample setting you were given. Read them as `root://xrootd-local.unl.edu:1094/...`, tree `Events`.

Every event of a sample has the weight cross section x luminosity / number of events, where the number of events is the sum over the files used, taken from the catalogue.

| Process name | Cross section [pb] |
| --- | --- |
| `ttbar` (all variations) | 396.87 + 332.97 |
| `single_top_s_chan` | 2.0268 + 1.2676 |
| `single_top_t_chan` | (36.993 + 22.175) / 0.252 |
| `single_top_tW` | 37.936 + 37.906 |
| `wjets` | 61457 x 0.252 |

## Selection

- Electrons: pT > 30 GeV, |eta| < 2.1, `cutBased == 4`, `sip3d < 4`.
- Muons: pT > 30 GeV, |eta| < 2.1, `tightId`, `sip3d < 4`, `pfRelIso04_all < 0.15`.
- Jets: pT > 30 GeV, |eta| < 2.4, tight ID with lepton veto (bit 2 of `jetId`).
- Events: exactly one selected lepton (electron or muon) and at least four selected jets.
- Control region `4j1b`: exactly one selected jet with `btagCSVV2 > 0.5`. Observable: H_T, the scalar sum of the selected jet pT.
- Signal region `4j2b`: at least two such jets. Observable: the mass of the three-jet combination with the largest pT, among combinations of selected jets with at least one b-tagged jet.
- 25 bins from 50 to 550 GeV in both regions, with weighted storage.

## Variations

For the nominal sample of every process:

| Name | What changes |
| --- | --- |
| `pt_scale_up` | every jet pT x 1.03, before the selection |
| `pt_res_up` | every jet pT x a random number from a normal distribution with mean 1 and width 0.05, before the selection |
| `btag_var_0_up` and `_down`, ... `btag_var_3_up` and `_down` | event weight x (1 +- 0.075 x pT / 50 GeV), with pT of selected jet number 0, 1, 2 or 3 in the order of the file |
| `scale_var_up` and `_down`, `wjets` only | event weight x (1 +- 0.025) |

The weight variations are the `event_systematics` correction in `external/agc_cms_with_llms/start_files/start_files_cms/corrections.json`.
The alternative ttbar samples are filled as they are, under the names `ME_var`, `PS_var`, `scaleup` and `scaledown`.

## Histograms

Save one histogram per region, process and variation to `histograms.root`, named `<region>_<process>` for nominal and `<region>_<process>_<variation>` otherwise, for example `4j1b_ttbar`, `4j2b_ttbar_ME_var`, `4j1b_wjets_scale_var_up`.
Add pseudodata per region as `<region>_pseudodata`: the average of the `ME_var` and `PS_var` ttbar histograms, plus nominal `wjets`.
Use histserv for the histograms if they do not fit in memory on the workers.

## Fit

Fit the ttbar normalisation to the pseudodata with cabinetry and pyhf.

- Both regions, from 110 GeV up, with neighbouring bins merged in pairs (11 bins of 40 GeV).
- Samples: `ttbar`, `wjets`, `single_top_s_chan`, `single_top_t_chan`, `single_top_tW`.
- Free parameter: `ttbar_norm` on `ttbar`, nominal 1, bounds 0 to 10.
- Normalisation and shape uncertainties on `ttbar`: `ME_var` and `PS_var`, each symmetrised; `scaleup` and `scaledown`.
- Normalisation and shape uncertainties on all samples: `pt_scale_up` and `pt_res_up`, each symmetrised; the four b-tagging variations.
- Normalisation and shape uncertainty on `wjets`: `scale_var`.
- Luminosity: 3 % normalisation uncertainty on all samples.

Save the result to `results.json` as `{"poi_val": ..., "poi_err": ...}`.

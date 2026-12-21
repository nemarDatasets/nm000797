[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000797-blue)](https://doi.org/10.82901/nemar.nm000797)

# Public Speaking Anxiety (fNIRS)

VR fNIRS recordings during public speaking anxiety (ECNU, VRLab).

In short: fNIRS during public speaking anxiety (ECNU 2020).

NEMAR BIDS release of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). Please cite the original release.

## Original description (repository metadata, shortened)

Public speaking anxiety VR project raw

## Citation and contact

ECNU, VRLab (2020). "Public Speaking Anxiety" (Version 3). Mendeley Data, `doi:10.17632/j7cncgsvr5.3` (https://data.mendeley.com/datasets/j7cncgsvr5/3, CC-BY-4.0).

The dataset `Name` in `dataset_description.json` and the heading of this README are both `Public Speaking Anxiety (fNIRS)`. The upstream record title is `"Public Speaking Anxiety"`, which is 23 characters, below NEMAR's 25-character minimum; the upstream title is therefore cited here verbatim and not used as `Name`.

## Source

- Repository: mendeley (mendeley:j7cncgsvr5, version 3, published 2020-09-03)
- Dataset DOI: https://doi.org/10.17632/j7cncgsvr5.3
- URL: https://data.mendeley.com/datasets/j7cncgsvr5/3
- Creators (repository metadata): ECNU, VRLab
- Publication year: 2020
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)

## Licence and ethics status

- Licence recorded for this deposit: CC-BY-4.0 (confirmed by the upstream Mendeley Data v3 record https://doi.org/10.17632/j7cncgsvr5.3).
- Ethics approvals recorded in dataset_description.json: ethics committee of East China Normal University.

## At a glance

- 24 participants; 48 SNIRF recordings (5.18 hours); task: `publicspeaking`; sampling 10.0 Hz; 44 channels per recording (22 source-detector pairs x 2 wavelengths), 2112 channels in total across the 48 recordings. Converted from Mendeley Data `10.17632/j7cncgsvr5.3` Version 3; details in Conversion below.

## Directory layout

- `dataset_description.json`, `participants.tsv`, `participants.json`, `task-publicspeaking_events.json`, `README`, `CHANGES`, `LICENSE`: BIDS metadata and CC-BY-4.0 license.
- `sub-01` ... `sub-24/nirs/`: per subject, `_coordsystem.json`, `_optodes.tsv`, and for each of the two probes (`acq-Probe1`, `acq-Probe2`) `_channels.tsv`, `_events.tsv`, `_nirs.json` and `_nirs.snirf`.
- `sourcedata/`: `README` (provenance and the list of excluded source files) and `LICENCE-source.txt` (licence of the original release). No original data files are included.
- `derivatives/neuralreport/`: `README.md`, `dataset_description.json`, `summary.json`, `report.html` (automated signal quality control).
- `code/`: `README`, `conversion/` (converter, inputs, run script), `pipeline/`, `processing/`, `qc/`, `review/`, `summary.json`.
- `.bidsignore`, `.gitattributes`, `.gitignore`, `.github/`, `.nemar/`: repository configuration.

## Contents of this copy

- Recordings converted: 48 of 48 selected (table files in the release); subjects: 24; total duration: 5.177 h.
- fNIRS recording files found by the census, by format: {'table': 48}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 1}. They stay available from the source repository.
- ratings.csv (per-subject scores) is not copied as a file; its values are in participants.tsv. The 48 *_MES_Probe<k>.csv files are the converted recordings.
- Tasks (BIDS task labels): publicspeaking.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 2112}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 24 converted subjects. Columns PRCS, performance, performance_rater1, performance_rater2, performance_rater3, performance_rater4 come from the source participants.tsv or the recording file headers (24 subjects).
- Columns PRCS, performance and performance_rater1-4 are copied unchanged from the release file ratings.csv (one row per subject, key 'sub' = source subject number). The release does not define the scales; the column names are as given in that file.
- Census value, population: clinical: anxiety (source: metadata text).

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- Hitachi ETG MES csv exports (File Version 2.11, Mode 3x5, two probes per subject, 22 channels each): 40 header lines ending with 'Data', then 'Probe1,CH1(702),CH1(828),...,CH22(...),Mark,Time,BodyMovement,RemovalMark,PreScan' and one row per sample; CH<k>(<wavelength>) are raw light intensities (unit not stated). Each probe file is converted as its own recording with acq-Probe1 / acq-Probe2.
- Subject labels: BIDS participants `sub-01` through `sub-24` correspond one-to-one by zero-padded index to the numbered public Mendeley v3 filenames `sub1_MES_Probe{1,2}.csv` through `sub24_MES_Probe{1,2}.csv` (`1..24 -> 01..24`). The source-to-BIDS subject mapping file is excluded from this public release.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- Excluded from this release: the 49 original CSV files of the upstream release (48 Hitachi ETG recording exports whose headers carry acquisition timestamps, plus `ratings.csv`, whose values are in `participants.tsv`) and the source-to-BIDS subject mapping file. They are not under `sourcedata/`, so their original timestamps and source identifiers are not published here. They remain available from the source repository.
- Notes from the readers: signal table without a probe layout: source/detector indices are the table channel numbers; time = sample index / 10 Hz (file header 'Sampling Period[s],0.1' (all 48 files)).

## Known issues

- Raw light intensity as released contains zero or negative samples in 5 of 48 runs (8 of 2112 channel recordings; 0.071% of all samples). Light intensity is positive, so these are dark or disconnected channels, or values from which the device or export subtracted an offset; the release does not say which. The values are kept as released, so a logarithmic optical-density conversion is undefined for these samples.

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 240 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Events come from the Mark column (codes 1-5 in most files; files of sub21-sub24 carry only code 1, five to six times; sub3 lacks code 2, sub12/sub15 repeat codes). The meaning of the codes is not stated in the release; trial_type is the raw code and durations are unknown.

## Known gaps

- Related paper: `ReferencesAndLinks` lists doi:10.1007/s11682-020-00387-3 (Kuai, Liang, He and Wu, "Higher anxiety rating does not mean poor speech performance: dissociation of the neural mechanisms of anticipation and delivery of public speaking", Brain Imaging and Behavior, 2021). This copy has not verified that the paper analyses these recordings, so it is listed as a related reference, not confirmed as the source paper.
- the two 3x5 probes of each subject are one simultaneous recording but are converted as two recordings (acq-Probe1, acq-Probe2); source/detector pairs of the ETG 3x5 layout are not reconstructed: S<k>_D<k> = channel k of that probe.
- Mark codes not described in the release.
- intensity unit not stated.
- per-channel measured wavelengths (700-703, 827-830 nm) are stored as the nominal 695/830 nm.
- BodyMovement, RemovalMark and PreScan columns are not converted.
- recording headers state analysis settings (Moving Average 0.5 s) and per-channel 'Exception Ch' flags whose meaning is not stated; channel status is not derived from them.
- the recording headers state sex per subject; it is not carried into participants.tsv by the table reader.

## Source provenance, code and quality checks

- `sourcedata/README`: provenance note pointing to the upstream Mendeley Data v3 release (`doi:10.17632/j7cncgsvr5.3`, https://data.mendeley.com/datasets/j7cncgsvr5/3). The excluded source files are listed in the Conversion section above.
- `derivatives/neuralreport/`: 4-file automated signal quality-control summary (`report.html`, `summary.json`, `dataset_description.json`, `README.md`) generated with `NeuralReport`.
- `code/`: the conversion scripts, inputs, and QC summaries (`code/qc/`) used for this BIDS conversion.
- `code/processing/`: one-command fNIRS processing (`python code/processing/fnirs_pipeline.py --config code/processing/config.py`), see code/processing/README.
- `code/qc/`: unit check OK (raw (note): 5% of channels have non-positive samples, 0% a median <= 0 (dark / disconnected channels or a device offset; most channels positive)); channel layout CONSISTENT, 0 outlier recordings.

## SNIRF container notes

- Optode positions are stored as NaN in the SNIRF probe: the conversion kept only positions stored inside the original recording files, and these carried none (earlier versions of these files held zeros, which are not positions). Positions kept elsewhere in the original release (for example probe or layout files) may still be recovered.
- All 48 files open with `mne.io.read_raw_snirf` (MNE-Python 1.13.2) and pass the pysnirf2 validator; the data arrays are identical to the previous version.

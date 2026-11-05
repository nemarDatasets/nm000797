# Review packet: mendeley_j7cncgsvr5

- cid: mendeley:j7cncgsvr5 | family: table | census format: generic:csv | device: unknown | licence: CC-BY-4.0 | census hours 2.59 | census participants 24
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/mendeley_j7cncgsvr5/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/855021f909/scripts/fnirs_bids (commit 855021f909)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/855021f909/scripts/fnirs_bids/configs/mendeley_j7cncgsvr5.json

## Gate report
```json
{
 "id": "mendeley_j7cncgsvr5",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 1226,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 1008,
   "warning:JSON_KEY_RECOMMENDED": 217,
   "warning:TOO_FEW_AUTHORS": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 48,
  "ok": 48,
  "data_exact": 48,
  "n_times_ok": 48,
  "time_equal": 48,
  "mne_ok": 48
 },
 "events": {
  "expected": 240,
  "tsv": 240,
  "src_stim_rows": 240,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 246,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 246,
 "bytes": 73580522,
 "subjects": 24,
 "hours": 5.177,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 48, 'duplicates_by_fingerprint': 0}; selected 48; ok 48; fail 0; subjects 24 (census measured 24); hours 5.177; subject rules {'regex': 48}
- errors: 0
- first and last recordings (of 48):
  - {"bids": "sub-10/nirs/sub-10_task-publicspeaking_acq-Probe1_nirs.snirf", "n_times_src": 3826, "n_times_out": 3826, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 5, "events_tsv": 5, "events_from": "reader_stim", "fs": 10.0, "duration_s": 382.6, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (file header 'Sampling Period[s],0.1' (all 48 files))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-10/nirs/sub-10_task-publicspeaking_acq-Probe2_nirs.snirf", "n_times_src": 3826, "n_times_out": 3826, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 5, "events_tsv": 5, "events_from": "reader_stim", "fs": 10.0, "duration_s": 382.6, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (file header 'Sampling Period[s],0.1' (all 48 files))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-11/nirs/sub-11_task-publicspeaking_acq-Probe1_nirs.snirf", "n_times_src": 3736, "n_times_out": 3736, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 5, "events_tsv": 5, "events_from": "reader_stim", "fs": 10.0, "duration_s": 373.6, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (file header 'Sampling Period[s],0.1' (all 48 files))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-09/nirs/sub-09_task-publicspeaking_acq-Probe1_nirs.snirf", "n_times_src": 3783, "n_times_out": 3783, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 5, "events_tsv": 5, "events_from": "reader_stim", "fs": 10.0, "duration_s": 378.3, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (file header 'Sampling Period[s],0.1' (all 48 files))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-09/nirs/sub-09_task-publicspeaking_acq-Probe2_nirs.snirf", "n_times_src": 3783, "n_times_out": 3783, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 5, "events_tsv": 5, "events_from": "reader_stim", "fs": 10.0, "duration_s": 378.3, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (file header 'Sampling Period[s],0.1' (all 48 files))"], "types": {"NIRSCWAMPLITUDE": 44}}
- aggregates over recordings: {'data_exact': 48, 'time_equal': 48, 'mne_ok': 48, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 48, 'events_from_reader_stim': 48}

## Tree (top level + first subject; tree total 246 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- sub-17
- sub-18
- sub-19
- sub-20

## dataset_description.json
```
{
  "Name": "Public Speaking Anxiety (fNIRS)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "ECNU, VRLab"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17632/j7cncgsvr5",
    "https://data.mendeley.com/datasets/j7cncgsvr5"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "855021f909",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17632/j7cncgsvr5",
      "URL": "https://data.mendeley.com/datasets/j7cncgsvr5"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release (see SourceDatasets)."
}

```
## participants.tsv
```
participant_id	PRCS	performance	performance_rater1	performance_rater2	performance_rater3	performance_rater4
sub-01	15	14	15	15	12	13
sub-02	13	17.6	18	19	17	16
sub-03	17	17	17	18	17	16
sub-04	17	20.75	20	21	21	21
sub-05	12	14.4	16	15	14	13
sub-06	6	18.4	17	20	17	17
sub-07	11	15.25	15	16	15	15
sub-08	14	24.25	23	25	25	24
sub-09	22	19	20	18	20	19
sub-10	20	19.6	19	20	20	20
sub-11	9	16	17	15	14	16
sub-12	19	21	21	22	20	21
sub-13	18	15.8	16	16	16	15
sub-14	7	16	16	17	16	15
sub-15	13	21.75	22	21	21	23
sub-16	25	11.66	12	11	12	12
sub-17	15	15.75	12	17	17	17
sub-18	14	15	14	13	19	14
sub-19	6	20.5	20	21	20	21
sub-20	17	20.5	17	24	20	21
sub-21	24	17	16	15	17	19
sub-22	2	19.8	18	18	20	23
sub-23	10	22.8	23	22	19	25
sub-24	23	14.2	17	11	9	17

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "PRCS": {
    "Description": "PRCS as given in the source per-subject table or folder layout"
  },
  "performance": {
    "Description": "performance as given in the source per-subject table or folder layout"
  },
  "performance_rater1": {
    "Description": "performance_rater1 as given in the source per-subject table or folder layout"
  },
  "performance_rater2": {
    "Description": "performance_rater2 as given in the source per-subject table or folder layout"
  },
  "performance_rater3": {
    "Description": "performance_rater3 as given in the source per-subject table or folder layout"
  },
  "performance_rater4": {
    "Description": "performance_rater4 as given in the source per-subject table or folder layout"
  }
}

```
## README
```
# Public Speaking Anxiety (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Public speaking anxiety VR project raw

## Source

- Repository: mendeley (mendeley:j7cncgsvr5)
- Dataset DOI: https://doi.org/10.17632/j7cncgsvr5
- URL: https://data.mendeley.com/datasets/j7cncgsvr5
- Creators (repository metadata): ECNU, VRLab
- Publication year: 2020
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)

## Contents of this copy

- Recordings converted: 48 of 48 selected (table files in the release); subjects: 24; total duration: 5.177 h.
- fNIRS recording files found by the census, by format: {'table': 48}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 49}. They stay available from the source repository.
- ratings.csv (per-subject scores) is not copied as a file; its values are in participants.tsv. The 48 *_MES_Probe<k>.csv files are the converted recordings.
- Tasks (BIDS task labels): publicspeaking.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 2112}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 24 converted subjects. Columns PRCS, performance, performance_rater1, performance_rater2, performance_rater3, performance_rater4 come from the source participants.tsv or the recording file headers (24 subjects).
- Columns PRCS, performance and performance_rater1-4 are copied unchanged from the release file ratings.csv (one row per subject, key 'sub' = source subject number). The release does not define the scales; the column names are as given in that file.
- Census value, population: clinical: anxiety (source: metadata text).

## Conversion

- signal tables were written to SNIRF 1.1. Hemoglobin columns became processed channels (SNIRF dataType 99999 with dataTypeLabel HbO/HbR/HbT; BIDS types NIRSCWHBO/NIRSCWHBR, HbT as MISC); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- Hitachi ETG MES csv exports (File Version 2.11, Mode 3x5, two probes per subject, 22 channels each): 40 header lines ending with 'Data', then 'Probe1,CH1(702),CH1(828),...,CH22(...),Mark,Time,BodyMovement,RemovalMark,PreScan' and one row per sample; CH<k>(<wavelength>) are raw light intensities (unit not stated). Each probe file is converted as its own recording with acq-Probe1 / acq-Probe2.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 48 of 48 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: signal table without a probe layout: source/detector indices are the table channel numbers; time = sample index / 10 Hz (file header 'Sampling Period[s],0.1' (all 48 files)).

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 240 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Events come from the Mark column (codes 1-5 in most files; files of sub21-sub24 carry only code 1, five to six times; sub3 lacks code 2, sub12/sub15 repeat codes). The meaning of the codes is not stated in the release; trial_type is the raw code and durations are unknown.

## Known gaps

- no associated paper identified.
- the two 3x5 probes of each subject are one simultaneous recording but are converted as two recordings (acq-Probe1, acq-Probe2); source/detector pairs of the ETG 3x5 layout are not reconstructed: S<k>_D<k> = channel k of that probe.
- Mark codes not described in the release.
- intensity unit not stated.
- per-channel measured wavelengths (700-703, 827-830 nm) are stored as the nominal 695/830 nm.
- BodyMovement, RemovalMark and PreScan columns are not converted.
- recording headers state analysis settings (Moving Average 0.5 s) and per-channel 'Exception Ch' flags whose meaning is not stated; channel status is not derived from them.
- the recording headers state sex per subject; it is not carried into participants.tsv by the table reader.


```
## sample sub-01/nirs/sub-01_task-publicspeaking_acq-Probe1_nirs.json
```
{
  "TaskName": "publicspeaking",
  "SamplingFrequency": 10.0,
  "NIRSChannelCount": 44,
  "NIRSSourceOptodeCount": 22,
  "NIRSDetectorOptodeCount": 22,
  "RecordingDuration": 382.9,
  "RecordingType": "continuous"
}

```
## sample sub-01/nirs/sub-01_task-publicspeaking_acq-Probe1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 695	NIRSCWAMPLITUDE	S1	D1	695.0	n/a	good
S1_D1 830	NIRSCWAMPLITUDE	S1	D1	830.0	n/a	good
S2_D2 695	NIRSCWAMPLITUDE	S2	D2	695.0	n/a	good
S2_D2 830	NIRSCWAMPLITUDE	S2	D2	830.0	n/a	good
S3_D3 695	NIRSCWAMPLITUDE	S3	D3	695.0	n/a	good
S3_D3 830	NIRSCWAMPLITUDE	S3	D3	830.0	n/a	good
S4_D4 695	NIRSCWAMPLITUDE	S4	D4	695.0	n/a	good
S4_D4 830	NIRSCWAMPLITUDE	S4	D4	830.0	n/a	good
S5_D5 695	NIRSCWAMPLITUDE	S5	D5	695.0	n/a	good
S5_D5 830	NIRSCWAMPLITUDE	S5	D5	830.0	n/a	good
S6_D6 695	NIRSCWAMPLITUDE	S6	D6	695.0	n/a	good
S6_D6 830	NIRSCWAMPLITUDE	S6	D6	830.0	n/a	good
S7_D7 695	NIRSCWAMPLITUDE	S7	D7	695.0	n/a	good
S7_D7 830	NIRSCWAMPLITUDE	S7	D7	830.0	n/a	good
S8_D8 695	NIRSCWAMPLITUDE	S8	D8	695.0	n/a	good
S8_D8 830	NIRSCWAMPLITUDE	S8	D8	830.0	n/a	good
S9_D9 695	NIRSCWAMPLITUDE	S9	D9	695.0	n/a	good
S9_D9 830	NIRSCWAMPLITUDE	S9	D9	830.0	n/a	good
S10_D10 695	NIRSCWAMPLITUDE	S10	D10	695.0	n/a	good
S10_D10 830	NIRSCWAMPLITUDE	S10	D10	830.0	n/a	good
S11_D11 695	NIRSCWAMPLITUDE	S11	D11	695.0	n/a	good
S11_D11 830	NIRSCWAMPLITUDE	S11	D11	830.0	n/a	good
S12_D12 695	NIRSCWAMPLITUDE	S12	D12	695.0	n/a	good
S12_D12 830	NIRSCWAMPLITUDE	S12	D12	830.0	n/a	good
S13_D13 695	NIRSCWAMPLITUDE	S13	D13	695.0	n/a	good
S13_D13 830	NIRSCWAMPLITUDE	S13	D13	830.0	n/a	good
S14_D14 695	NIRSCWAMPLITUDE	S14	D14	695.0	n/a	good
S14_D14 830	NIRSCWAMPLITUDE	S14	D14	830.0	n/a	good
S15_D15 695	NIRSCWAMPLITUDE	S15	D15	695.0	n/a	good
S15_D15 830	NIRSCWAMPLITUDE	S15	D15
```
## sample sub-01/nirs/sub-01_task-publicspeaking_acq-Probe1_events.tsv
```
onset	duration	trial_type	value
17.2	n/a	1	1.0
77.1	n/a	2	1.0
257.2	n/a	3	1.0
317.2	n/a	4	1.0
377.2	n/a	5	1.0

```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/a	n/a	n/a	n/a	n/a
D9	detector	n/a	n/a	n/a	n/a	n/a	n/a
D10	detector	n/a	n/a	n/a	n/a	n/a	n/a
D11	detector	n/a	n/a	n/a	n/a	n/a	n/a
D12	detector	n/a	n/a	n/a	n/a	n/a	n/a
D13	detector	n/a	n/a	n/a	n/a	n/a	n/a
D14	detector	n/a	n/a	n/a	n/a	n/a	n/a
D15	detector	n/a	n/a	n/a	n/a	n/a	n/a
D16	detector	n/a	n/a	n/a	n/a	n/a	n/a
D17	detector	n/a	n/a	n/a	n/a	n/a	n/a
D18	detector	n/a	n/a	n/a	n/a	n/a	n/a
D19	detector	n/a	n/a	n/a	n/a	n/a	
```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```

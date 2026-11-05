VERDICT: FIX

# QA review: mendeley_j7cncgsvr5 (tree converted 05:01Z, converter ee5138b20f, reader `table`)

## Summary
48 Hitachi ETG MES csv files (24 subjects x 2 simultaneous 3x5 probes, 22 ch x 695/830 nm, 10 Hz) became 48 SNIRF files (acq-Probe1/2). For the 4 files I re-checked independently, data, time, wavelength assignment, fs and Mark events match the source. Subject grouping (sub<N> -> sub-<NN>, 24 subjects) is correct. Privacy is clean: the header `ID` field holds personal names and did not reach the tree; MeasurementDate is `unknown`. One P1: the release's per-subject table `ratings.csv` (anxiety/performance scores for sub 1-24, the main covariate of this "public speaking anxiety" release) is neither converted nor named. The README also says, wrongly, that all 49 csv were left out and that no per-subject table exists. A config change fixes it (PROPOSED_CONFIG below).

## Findings

P1-1 ratings.csv (per-subject scores) left out; README hides it
- Evidence: the release has `ratings.csv` (census inventory: 49 csv = 48 recordings + ratings.csv). It has 24 rows keyed `sub` = 1..24 and columns PRCS, Performance, Performance_rater1..4 (numeric scores; no names). participants.tsv has only participant_id. README Participants says "No per-subject demographic table was found in the release". README Contents says "Other files in the release, not converted ... {'csv': 49}", but 48 of those were converted and the one left out (ratings.csv) is never named.
- Fix (config): `participants_csv` {path `ratings.csv`, id_col `sub`, id_regex `^(\d+)$`}. convert.py:813 maps 1 -> 01 through zfill(2), which matches subject_map (source `1` -> `01`). Add a `participants_note` saying where the columns come from and that the release does not define the scales. Add a `not_converted_note` for ratings.csv (values carried into participants.tsv; file itself not copied).

P2-1 Sex is stated in every recording header but not used (NEEDS_CODE)
- Evidence: the header field `Sex` is Female/Male in all 48 files and is the same for Probe1 and Probe2 of every subject (16 F, 8 M). `Age` is `0y` (placeholder) in 46 files, so it is unusable. The table reader ignores header fields.
- Fix: let readers_table read a configured whitelist of header fields (`Sex` only; never `ID`/`Name`/`Comment`/`Date`) into participants `sex`, labelled "as given in the recording file header". Treat `0y` as n/a.

P2-2 Two simultaneous probes as separate recordings, with fake S/D topology (NEEDS_CODE; already in the fixer notes)
- Evidence: SNIRF measurementList has source = detector = channel (1..22). nirs.json has NIRSSourceOptodeCount 22 and NIRSDetectorOptodeCount 22. ETG 3x5 is 8 sources / 7 detectors per probe. A single sub-01_optodes.tsv (S1..S22/D1..D22) serves both acq-Probe1 and acq-Probe2, although they are different physical optodes. All of this is disclosed in Known gaps.
- Fix: as in the fixer notes, group `_MES_Probe<k>.csv` pairs and read them with `mne.io.read_raw_hitachi([p1, p2])`, which has the real 3x5 pairs. Keep events from `Mark`. Never copy the MNE `subject_info` (the header `ID` field holds names): add the header ID/Name values to forbidden_tokens.txt for that route.

P3-1 README boilerplate about hemoglobin columns does not apply
- The README Conversion bullet 1 says Hb columns became dataType 99999. This dataset has only raw intensities (NIRSCWAMPLITUDE x44 per file). Fix in dataset_text.py: emit the sentence only when Hb kinds exist.

P3-2 Measured wavelengths and analysis header settings not kept in the tree
- Per-channel measured wavelengths (701-703 / 827-830 nm, from the column labels) are stored only as the nominal 695/830 (header `Wave[nm]`). This is disclosed. BIDS channels.tsv has the optional `wavelength_actual` column, which could hold them. The header `Moving Average[s],0.5` and the per-channel `Exception Ch` flags are not mentioned. Fix: fill `wavelength_actual`, or add a known_gaps line for the header analysis settings (meaning not stated; channel status not inferred).

P3-3 privacy gate had no tokens for this dataset
- forbidden_tokens.txt is empty (gate `tokens_checked: 0`), although the source headers hold names in `ID`. The tree is clean (my check below), but only because the table reader drops headers. Fix: have the table reader (or stage) add header `ID`/`Name` values to forbidden_tokens.txt, so that a future reader route that copies headers is caught by the gate.

## Checks performed
- Read the BRIEF (all addenda), fix_configs/g3 notes, the packet (05:02Z), the config in snapshot ee5138b20f, gate.log, conversion_report, subject_map (labels only), the census rec, and convert.py:795-825 (participants_csv/group_regex) plus dataset_text.py:335-350.
- Gate: validator 0 errors (1226 recommended-key warnings). Round trip 48/48 data_exact/time_equal/mne_ok. Events 240 = 240 = source Mark rows.
- Independent comparison (sub1 Probe1+2, sub24 Probe2, sub3 Probe1): source `CH*` columns (44) array_equal to SNIRF dataTimeSeries. probe/wavelengths [695, 830]. Every channel's wavelengthIndex agrees with its column label (7xx -> 695, 8xx -> 830). Mark rows (sample index/10 Hz) = SNIRF stim onsets = events.tsv. Irregular codes (sub3 lacks 2; sub24 only code 1 x5) match the README events note.
- Privacy: tallied header fields over 48 files (ID alphabetic in all; Name = subject code; Comment empty; Age mostly placeholder; Sex F/M; Date filled). I searched every tree text file plus SNIRF metaDataTags and stim names for all header ID/Name/Age/Sex tokens and dates. The only hits are subject codes (`subN`) in the README events note, which are filename codes, not identifiers. 0 hits for ID-field tokens or dates. MeasurementDate/Time `unknown`; no scans.tsv, no sourcedata.
- dataset_description: CC-BY-4.0 (source), Authors as repository creators, links, GeneratedBy, SourceDatasets present. No paper is stated (README Known gaps says so).

## Not covered
- MNE/mne_bids load check (coordinator).
- The other 44 files were not re-read sample by sample (the gate round trip covers them).
- I did not check whether the 0.5 s moving-average setting was applied to the exported samples.

## PROPOSED_CONFIG
```json
{
 "reader": "table",
 "include_regex": "^sub\\d+_MES_Probe[12]\\.csv$",
 "table": {
  "kind": "csv",
  "sep": ",",
  "skiprows": 40,
  "header": true,
  "time_col": null,
  "fs": 10,
  "fs_source": "file header 'Sampling Period[s],0.1' (all 48 files)",
  "columns": "^CH\\d+\\(\\d+(?:\\.\\d+)?\\)$",
  "kind_map": {
   "raw:695": "\\((?:6[5-9]\\d|7[0-4]\\d)(?:\\.\\d+)?\\)",
   "raw:830": "\\((?:8[0-6]\\d)(?:\\.\\d+)?\\)"
  },
  "channel_regex": "^CH(\\d+)\\(",
  "marker_col": "Mark"
 },
 "subject_regex": "^sub(\\d+)_MES_",
 "acq_regex": "_MES_(Probe[12])\\.csv$",
 "subjects_expected": 24,
 "subjects_evidence": "release files sub1..sub24, each with _MES_Probe1.csv and _MES_Probe2.csv (48 files; the two probes of a subject have identical sample counts, i.e. one simultaneous recording); catalogue participant count 24; ratings.csv has rows sub 1..24",
 "task": "publicspeaking",
 "wavelengths_evidence": "file header 'Wave[nm],695,830' (Hitachi ETG nominal wavelengths) in every file; per-channel measured wavelengths in the column labels are 700-703 nm and 827-830 nm and are mapped to the nominal 695/830",
 "table_note": "Hitachi ETG MES csv exports (File Version 2.11, Mode 3x5, two probes per subject, 22 channels each): 40 header lines ending with 'Data', then 'Probe1,CH1(702),CH1(828),...,CH22(...),Mark,Time,BodyMovement,RemovalMark,PreScan' and one row per sample; CH<k>(<wavelength>) are raw light intensities (unit not stated). Each probe file is converted as its own recording with acq-Probe1 / acq-Probe2.",
 "events_note": "Events come from the Mark column (codes 1-5 in most files; files of sub21-sub24 carry only code 1, five to six times; sub3 lacks code 2, sub12/sub15 repeat codes). The meaning of the codes is not stated in the release; trial_type is the raw code and durations are unknown.",
 "participants_csv": {
  "path": "ratings.csv",
  "id_col": "sub",
  "id_regex": "^(\\d+)$",
  "cols": {
   "PRCS": "PRCS",
   "Performance": "performance",
   "Performance_rater1": "performance_rater1",
   "Performance_rater2": "performance_rater2",
   "Performance_rater3": "performance_rater3",
   "Performance_rater4": "performance_rater4"
  }
 },
 "participants_note": [
  "Columns PRCS, performance and performance_rater1-4 are copied unchanged from the release file ratings.csv (one row per subject, key 'sub' = source subject number). The release does not define the scales; the column names are as given in that file."
 ],
 "not_converted_note": "ratings.csv (per-subject scores) is not copied as a file; its values are in participants.tsv. The 48 *_MES_Probe<k>.csv files are the converted recordings.",
 "known_gaps": [
  "the two 3x5 probes of each subject are one simultaneous recording but are converted as two recordings (acq-Probe1, acq-Probe2); source/detector pairs of the ETG 3x5 layout are not reconstructed: S<k>_D<k> = channel k of that probe",
  "Mark codes not described in the release",
  "intensity unit not stated",
  "per-channel measured wavelengths (700-703, 827-830 nm) are stored as the nominal 695/830 nm",
  "BodyMovement, RemovalMark and PreScan columns are not converted",
  "recording headers state analysis settings (Moving Average 0.5 s) and per-channel 'Exception Ch' flags whose meaning is not stated; channel status is not derived from them",
  "the recording headers state sex per subject; it is not carried into participants.tsv by the table reader"
 ]
}
```

## NEEDS_CODE
- readers_table: an opt-in header-field whitelist (here `Sex`) -> participants (P2-1). Header ID/Name values -> forbidden_tokens.txt (P3-3).
- readers_vendor/convert.py: MES probe-pair grouping read through `read_raw_hitachi([p1, p2])` with real 3x5 pairs. Never copy subject_info (P2-2).
- dataset_text.py: drop the Hb sentence when there are no Hb kinds (P3-1). Do not count converted files under "Other files ... not converted" (P1-1 README part).

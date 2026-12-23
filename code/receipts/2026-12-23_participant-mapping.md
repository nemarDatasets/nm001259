# Segment labels are DREAM Case IDs; Records.csv gives their participant

**Claim.** The 324 `sub-*` labels of nm001259 are the upstream Case IDs (one 60 s segment before one awakening), not participants. The deposit's `Records.csv` gives the participant (`Subject ID`) of every Case ID: 10 participants with 31-35 segments each. `participants.tsv` `source_participant` holds that `Subject ID`.

**Source.**
- figshare 10.6084/m9.figshare.24058740.v1, `Noreika_DATA1.zip` (md5 equal to the figshare API `computed_md5`; sha256 below): `Noreika_DATA1/Records.csv` (`Case ID`, `Subject ID`, `Filename` = `ID_<case>_S<subject>_N<night>_A<awakening>.edf`), `Noreika_DATA1/Data/Reports.csv` (`Experimental night`, `Awakening`), `Noreika_DATA1/Data/PSG/*.edf`. `Records-README.txt` defines `Subject ID` as the "Unique ID of this sample's subject".
- nm001259 `main` 7de87c6ca0baaa77150e0d27195079218c679ea0: every `sub-*/eeg/*_eeg.edf` (annex objects from NEMAR's public S3 bucket, sha256 checked against the key) and its file name. Read at PR commit 1cc9898 (`participants.tsv` with the new column; the PR changes no other file read here).

**Method** (`2026-12-23_participant-mapping.py`, pandas, hashlib).
- `sub-<label>` = `Case ID`; the `ID` and `S` of the source file name = `Case ID` and `Subject ID`; BIDS task `n<night>a<awakening>` = the `N` and `A` of the file name = `Reports.csv` night and awakening.
- NEMAR EDF vs source EDF: same size and identical data records (the bytes after the EDF header; the NEMAR conversion anonymised header fields only).
- `participants.tsv` `source_participant` = `Subject ID`.

**Result** (script output):

```
nm001259 HEAD: 1cc98987b7c88afd5da2de831016eb2a58381a8c | origin/main: 7de87c6ca0baaa77150e0d27195079218c679ea0
Noreika_DATA1.zip: 1614575476 B, md5 6534806c2d0862cbedfdf6f7b91d7ddd, sha256 62571a352b998fa135490435fe1d96407fc171eec719186d20358bb33c90404d
Records.csv rows 324, Subject IDs 10; participants.tsv rows 324

segments (EDF) checked: 324
- label = Case ID: 324/324
- file name ID/S = Case ID/Subject ID: 324/324
- task = n<night>a<awakening> (file name and Reports.csv): 324/324
- annex key sha256 = object: 324/324
- data records = source member: 324/324
- source_participant = Subject ID: 324/324

| source_participant (Subject ID) | segments | nights | participant_id labels (sub-) |
|---|---|---|---|
| 2 | 32 | 4 | 021-026, 076-083, 100-110, 177-183 |
| 4 | 34 | 4 | 068-075, 092-099, 194-201, 284-293 |
| 5 | 35 | 4 | 010-019, 041-049, 058-067, 171-176 |
| 8 | 33 | 4 | 001-009, 027-034, 084-091, 140-147 |
| 11 | 31 | 4 | 035-040, 050-057, 210-218, 250-257 |
| 12 | 31 | 4 | 112-116, 131-139, 234-242, 303-310 |
| 13 | 33 | 4 | 157-164, 202-209, 227-233, 258-267 |
| 14 | 31 | 4 | 117-122, 148-156, 244-249, 294-302, 500 |
| 15 | 32 | 4 | 123-130, 165-170, 184-193, 219-226 |
| 16 | 32 | 4 | 268-283, 311-326 |
```

**Coverage.** 324 of 324 EDFs (every `sub-*` label) and 324 of 324 `Records.csv` rows.

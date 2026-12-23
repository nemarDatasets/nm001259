[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001259-blue)](https://doi.org/10.82901/nemar.nm001259)

# Early-Night Serial Awakenings Sleep EEG Dataset (DREAM Noreika_DATA1, Noreika et al., 2023)

## What this dataset is

BIDS (raw) EEG dataset converted from upstream Figshare DREAM deposit `Noreika_DATA1`. This deposit contains 10 source participants across 324 EEG segments (one BIDS `sub-*` folder per segment, `sub-001`..`sub-324`, because the upstream Figshare v1 release does not supply a reusable participant-to-segment mapping); 324 EEG recording(s); task(s): n1a1, n1a10, n1a2, n1a3, n1a4, n1a5, n1a6, n1a7, n1a8, n1a9, n2a1, n2a2, n2a3, n2a4, n2a5, n2a6, n2a7, n2a8, n2a9, n3a1, n3a10, n3a11, n3a2, n3a3, n3a4, n3a5, n3a6, n3a7, n3a8, n3a9, n4a1, n4a10, n4a2, n4a3, n4a4, n4a5, n4a6, n4a7, n4a8, n4a9. Source record: https://figshare.com/articles/dataset/Noreika_DATA1/24058740/1.
Dream EEG and Mentation (DREAM) dataset======================================== Dataset information--------------------- Common name: Noreika_DATA1- Full name: N/A- Authors: Valdas Noreika, Mila Oravecz, Lisa Svartsjö- Location: N/A- Year: N/A- Set ID: 16- Amendment: 0- Corresponding author ID: 2 Previous publications: Wong, W., Noreika, V., Móró, L., Revonsuo, A., Windt, J., Valli, K., & Tsuchiya, N. (2020). The Dream Catcher experiment: blinded analyses failed to detect markers of dreaming consciousness in EEG spectral power. Neuroscience of consciousness, 2020(1), niaa006. https://academic.oup.com/nc/article/2020/1/niaa006/5871813 Noreika, V., Valli, K., Lahtela, H., & Revonsuo, A. (2009). Early-night serial awakenings as a new paradigm for studies on NREM dreaming. International Journal of Psychophysiology, 74(1), 14-18. https://doi.org/10.1016/j.ijpsycho.2009.06.002 Correspondence: For enquiries, please contact Valdas Noreika valnoreika@gmail.com or v.noreika@qmul.ac.uk Metadata--------- Key ID: 17- Date entered: 2022-06-10T12:37:31+00:00- Number of samples: 324- Number of subjects: 10- Proportion REM: 13%- Proportion N1: 0%- Proportion N2: 27%- Proportion W: 1%- Proportion ex

This BIDS dataset contains 324 EEG segments (324 EDF) from 10 source participants, 5.4 h of data in total (measured from the file headers). The per-segment BIDS labels (`sub-001`..`sub-324`) are segment identifiers, not participant IDs, and participant-level splits cannot be verified.


## Citation and contact

Valdas Noreika. "Noreika_DATA1". https://figshare.com/articles/dataset/Noreika_DATA1/24058740/1. This deposit packages that release into BIDS format.

## Source
Upstream record: Noreika_DATA1 (Noreika et al., 2023), https://doi.org/10.6084/m9.figshare.24058740.v1 (version 1, CC-BY-4.0), retrieved 2026-12-06.
Associated publication: https://doi.org/10.1093/nc/niaa006
Participant count: the upstream record text mentions 10 participants (counts as the authors wrote them, possibly per group, experiment or analysis), while the upstream file and folder names carry 324 distinct subject labels. The labels are used as-is; no mapping of labels to participants was added or inferred.

## What was converted
- Every EEG/physiological recording in EDF format found in the upstream record, one BIDS recording per upstream file. Subject, session, task and run labels come from the upstream file and folder names.
- EDF/BDF files are copied unmodified (no filtering, resampling or channel removal); only the header date, patient and recording fields were anonymised.

## What was left out
Files of the upstream record that are not recordings are not part of this deposit: everything in the 1 upstream archive(s) other than the recording files. See the upstream record above for those files. No per-subject demographics were added: `participants.tsv` lists the subject labels only.

## Conversion

Packaged as BIDS EEG (`DatasetType`: `raw`) with BIDS sidecars with original recordings packaged into BIDS. Sidecar sampling frequency: 2000.0 Hz.

## Licence and ethics status (2026-12-06)

- Licence recorded for this deposit: CC-BY-4.0 (matching the open licence stated by the source record).
- Ethics approvals recorded in dataset_description.json: The study protocol was approved by the Ethical Board of the University of Turku; all participants signed informed consent following the Declaration of Helsinki.

## At a glance

- 10 source participants across 324 segments (recording-level labels, not 324 independent people); 324 EEG recording(s); task(s): n1a1, n1a10, n1a2, n1a3, n1a4, n1a5, n1a6, n1a7, n1a8, n1a9, n2a1, n2a2, n2a3, n2a4, n2a5, n2a6, n2a7, n2a8, n2a9, n3a1, n3a10, n3a11, n3a2, n3a3, n3a4, n3a5, n3a6, n3a7, n3a8, n3a9, n4a1, n4a10, n4a2, n4a3, n4a4, n4a5, n4a6, n4a7, n4a8, n4a9; device (sidecar): n/a; sampling 2000.0 Hz (raw recordings packaged into BIDS; details in Conversion above).

## Licence basis

The Figshare API record states no licence; the licence of this deposit (CC-BY-4.0) is taken from the DataCite rights of the record's DOI 10.6084/m9.figshare.24058740.v1.

## Participant of each segment (added in 1.0.7)

The `sub-*` labels are the upstream Case IDs (324 labels: `sub-001` to `sub-326` without `sub-020`, `sub-111`, `sub-243`, plus `sub-500`), one per 60 s segment. The deposit's `Records.csv` gives the participant (`Subject ID`) of every Case ID; `participants.tsv` holds it as `source_participant`: 10 participants with 31-35 segments each. This supersedes the two statements above that the release supplies no participant-to-segment mapping and that none was added. Receipt: `code/receipts/2026-12-23_participant-mapping.md`.

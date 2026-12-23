"""nm001259 segment labels vs the DREAM participants of Noreika_DATA1 (receipt).

python 2026-12-23_participant-mapping.py <nm001259 clone> <Noreika_DATA1.zip> <dir of nm001259 EDF annex objects>

Reads only the paths given. Prints labels and counts, no signal values.
"""

import hashlib
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd

clone, zpath, objects = (Path(p) for p in sys.argv[1:4])


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout.strip()


def data_records(edf: bytes) -> bytes:
    return edf[int(edf[184:192]) :]  # after the header, whose length is header bytes 184-191


def ranges(labels: list[int]) -> str:
    out, start = [], labels[0]
    for prev, cur in zip(labels, [*labels[1:], None]):
        if cur != prev + 1:
            out.append(f"{start:03d}" if start == prev else f"{start:03d}-{prev:03d}")
            start = cur
    return ", ".join(out)


print("nm001259 HEAD:", git("rev-parse", "HEAD"), "| origin/main:", git("rev-parse", "origin/main"))
md5, sha = hashlib.md5(), hashlib.sha256()
with zpath.open("rb") as f:
    while chunk := f.read(1 << 24):
        md5.update(chunk)
        sha.update(chunk)
print(f"{zpath.name}: {zpath.stat().st_size} B, md5 {md5.hexdigest()}, sha256 {sha.hexdigest()}")
archive = zipfile.ZipFile(zpath)
root = "Noreika_DATA1/"
records = pd.read_csv(archive.open(root + "Records.csv")).set_index("Case ID")
reports = pd.read_csv(archive.open(root + "Data/Reports.csv")).dropna(subset="Filename").set_index("Case ID")
participants = pd.read_csv(clone / "participants.tsv", sep="\t", dtype=str).set_index("participant_id")
print(f"Records.csv rows {len(records)}, Subject IDs {records['Subject ID'].nunique()}; participants.tsv rows {len(participants)}")

checks = dict.fromkeys(
    ["label = Case ID", "file name ID/S = Case ID/Subject ID", "task = n<night>a<awakening> (file name and Reports.csv)",
     "annex key sha256 = object", "data records = source member", "source_participant = Subject ID"], 0)
by_subject: dict[int, list[int]] = {}
nights: dict[int, set[int]] = {}
edfs = git("ls-files", "sub-*/eeg/*_eeg.edf").splitlines()
for path in edfs:
    label, task = re.fullmatch(r"sub-(\d+)/eeg/sub-\d+_task-(n\d+a\d+)_eeg\.edf", path).groups()
    case = int(label)
    record = records.loc[case]
    case_f, subject_f, night, awakening = map(int, re.fullmatch(r"ID_(\d+)_S(\d+)_N(\d+)_A(\d+)\.edf", record.Filename).groups())
    subject = int(record["Subject ID"])
    report = reports.loc[case]
    checks["label = Case ID"] += case in records.index
    checks["file name ID/S = Case ID/Subject ID"] += (case_f, subject_f) == (case, subject)
    checks["task = n<night>a<awakening> (file name and Reports.csv)"] += (
        task == f"n{night}a{awakening}" == f"n{int(report['Experimental night'])}a{int(report['Awakening'])}")
    key = git("cat-file", "-p", f"HEAD:{path}").rsplit("/", 1)[-1]
    nemar = (objects / key).read_bytes()
    checks["annex key sha256 = object"] += key == f"SHA256E-s{len(nemar)}--{hashlib.sha256(nemar).hexdigest()}.edf"
    source = archive.read(f"{root}Data/PSG/{record.Filename}")
    checks["data records = source member"] += len(source) == len(nemar) and data_records(source) == data_records(nemar)
    checks["source_participant = Subject ID"] += int(participants.loc[f"sub-{label}", "source_participant"]) == subject
    by_subject.setdefault(subject, []).append(case)
    nights.setdefault(subject, set()).add(night)

print(f"\nsegments (EDF) checked: {len(edfs)}")
for name, n in checks.items():
    print(f"- {name}: {n}/{len(edfs)}")
print("\n| source_participant (Subject ID) | segments | nights | participant_id labels (sub-) |\n|---|---|---|---|")
for subject in sorted(by_subject):
    cases = sorted(by_subject[subject])
    print(f"| {subject} | {len(cases)} | {len(nights[subject])} | {ranges(cases)} |")

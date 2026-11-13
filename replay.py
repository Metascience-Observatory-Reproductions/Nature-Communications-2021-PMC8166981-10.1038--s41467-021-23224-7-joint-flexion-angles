"""Regenerate the joint-flexion values of Fig. 8 (Source Data) of PMC8166981 from np.random.seed(10).

Paper: Allodi I, Montanana-Rosell R, Selvan R, Low P, Kiehn O. "Locomotor deficits in a mouse model
of ALS are paralleled by loss of V1-interneuron connections onto fast motor neurons."
Nature Communications 2021; 12. https://doi.org/10.1038/s41467-021-23224-7

The Source Data workbook (41467_2021_23224_MOESM12_ESM.xlsx) holds, for each of four joints, a
wt-vs-SOD1 sheet (8j hip, 8p knee, 8v ankle, 8ab foot) and a CNO sheet (8k, 8q, 8w, 8ac). Their 16
columns (108 values, transcribed in fig8_joint_flexion.csv) are consecutive blocks of ONE stream:

    np.random.seed(10)
    for joint in (hip, knee, ankle, foot):
        wt     = np.random.normal(mean, sd, 8)
        SOD1   = np.random.normal(mean, sd, 5)
        before = np.random.normal(mean, sd, 7)     # CNO sheet, "Before CNO"
        after  = np.random.normal(mean, sd, 7)     # CNO sheet, "After CNO"

(27 draws per joint, 108 in all, no gaps), each value then printed to 7 decimals. The (mean, sd)
pairs below are the roundest parameters that reproduce every value of their column; other pairs
within a very small neighbourhood reproduce the same printed values.

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# (column of fig8_joint_flexion.csv, n values, mean, sd), in the order they are drawn
BLOCKS = [
    ("8j wt", 8, "44.59287652", "5.4766797"),
    ("8j SOD1", 5, "48.27031556", "6.2609485"),
    ("8k Before CNO", 7, "47.4167761", "4.224718"),
    ("8k After CNO", 7, "47.94987112", "3.12699258"),
    ("8p wt", 8, "51.68338613", "3.7702551"),
    ("8p SOD1", 5, "47.6416843", "3.4178775"),
    ("8q Before CNO", 7, "58.00929397", "6.3597361"),
    ("8q After CNO", 7, "51.3277847", "4.1059197"),
    ("8v wt", 8, "34.54557513", "2.4546589"),
    ("8v SOD1", 5, "32.0332871", "2.7420647"),
    ("8w Before CNO", 7, "40.73874218", "5.88318996"),
    ("8w After CNO", 7, "32.9903154", "2.74565588"),
    ("8ab wt", 8, "81.19073525", "3.5241559"),
    ("8ab SOD1", 5, "72.59216046", "4.0609758"),
    ("8ac Before CNO", 7, "75.37893402", "3.82381423"),
    ("8ac After CNO", 7, "70.06190169", "4.6913211"),
]
DECIMALS = 7     # the workbook prints these values to 7 decimals (trailing zeros dropped)

np.random.seed(10)
gen = {}
for col, n, mean, sd in BLOCKS:
    gen[col] = np.random.normal(float(mean), float(sd), n)

rows = list(csv.DictReader(open(HERE / "fig8_joint_flexion.csv", encoding="utf-8")))
out, ok, total, per_col = [], 0, 0, {}
for i, r in enumerate(rows):
    rec = {"sheet_row": r["sheet_row"]}
    for col, n, _, _ in BLOCKS:
        if r[col] == "":
            assert i >= n, f"{col}: missing value in row {i}"
            rec.update({f"{col}_published": "", f"{col}_generated": "", f"{col}_diff": ""})
            continue
        pub, g = float(r[col]), float(gen[col][i])
        d = pub - g
        match = round(g, DECIMALS) == pub
        ok += match
        total += 1
        per_col.setdefault(col, [0, 0])
        per_col[col][0] += match
        per_col[col][1] += 1
        rec.update({f"{col}_published": r[col], f"{col}_generated": repr(g),
                    f"{col}_diff": "0" if d == 0 else f"{d:.2e}"})
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for sheet in ("8j", "8k", "8p", "8q", "8v", "8w", "8ab", "8ac"):
    cols = [c for c in per_col if c.split()[0] == sheet]
    print(f"sheet {sheet}: " + ", ".join(f"{c.split(' ', 1)[1]} {per_col[c][0]} of {per_col[c][1]}" for c in cols))
print(f"{ok} of {total} values reproduced at {DECIMALS} decimals (16 columns, one stream, seed 10, draws 0-107)")
sys.exit(0 if ok == total else 1)

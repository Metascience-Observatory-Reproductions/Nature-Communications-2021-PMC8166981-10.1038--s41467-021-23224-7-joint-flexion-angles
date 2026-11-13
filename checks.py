"""Consistency checks for PMC8166981's Fig. 8 Source Data joint-flexion values.

Checks 1-6 need only fig8_joint_flexion.csv (plus numpy and scipy). Checks 7-8 also need the
Source Data workbook in sources/ (and openpyxl); they are skipped if it is not there.

    python checks.py
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "fig8_joint_flexion.csv", encoding="utf-8")))
COLS = [c for c in rows[0] if c != "sheet_row"]
V = {c: np.array([float(r[c]) for r in rows if r[c] != ""]) for c in COLS}
N = {c: len(V[c]) for c in COLS}
offs, pos = {}, 0
for c in COLS:
    offs[c] = pos
    pos += N[c]
Z = np.random.RandomState(10).standard_normal(pos)


def fit(c, z=None):
    z = Z[offs[c]:offs[c] + N[c]] if z is None else z
    A = np.c_[np.ones(len(z)), z]
    coef = np.linalg.lstsq(A, V[c], rcond=None)[0]
    return coef, np.abs(A @ coef - V[c]).max()


print("1. Stream layout (np.random.seed(10), normal draws in order)")
print("   values per column:", ", ".join(f"{c}={N[c]}" for c in COLS[:4]), "(same for the other 3 joints)")
per_joint = [sum(N[c] for c in COLS[i:i + 4]) for i in range(0, 16, 4)]
print(f"   draws per joint: {per_joint}; total {sum(per_joint)}; each column starts where the previous ended")

print("\n2. Linear fit value = a + b * draw to the draws at those positions (least squares)")
resid = {}
for c in COLS:
    (a, b), r = fit(c)
    resid[c] = r
    print(f"   {c:15s} n={N[c]} a={a:10.6f} b={b:9.6f}  max |residual| = {r:.2e}")
print(f"   largest residual over all 16 columns: {max(resid.values()):.2e} "
      f"(printed values have 7 decimals, so a rounding step of 1e-7)")

print("\n3. The same positions under other seeds (seeds 0-1999 except 10)")
n_close = 0
best = {c: (9e9, None) for c in COLS}
for s in range(2000):
    if s == 10:
        continue
    zs = np.random.RandomState(s).standard_normal(pos)
    for c in COLS:
        r = fit(c, zs[offs[c]:offs[c] + N[c]])[1]
        n_close += r < 1e-6
        if r < best[c][0]:
            best[c] = (r, s)
print(f"   (seed, column) pairs with a fit residual below 1e-6: {n_close} of {1999 * 16}")
c5 = [c for c in COLS if N[c] == 5]
print("   smallest residual under any other seed, 5-value columns: "
      + ", ".join(f"{c} {best[c][0]:.2f}" for c in c5))

print("\n4. Are (a, b) the sample mean and SD of the published column?")
for c in COLS[:4]:
    (a, b), _ = fit(c)
    print(f"   {c:15s} a={a:8.4f} vs sample mean {V[c].mean():8.4f};  b={b:7.4f} vs sample SD {V[c].std(ddof=1):7.4f}")
diffs = [abs(fit(c)[0][0] - V[c].mean()) for c in COLS]
print(f"   |a - sample mean| over 16 columns: min {min(diffs):.3f}, max {max(diffs):.3f}")

print("\n5. The paper's t-tests, recomputed from the published values")
REPORTED = {  # sheet: (t, P, df) from the Fig. 8 legend / Results
    "8j": (1.344, 0.2059, 11), "8p": (2.729, 0.0196, 11), "8v": (2.221, 0.0483, 11), "8ab": (3.469, 0.0052, 11),
    "8k": (0.2722, 0.7901, 12), "8q": (2.650, 0.0212, 12), "8w": (2.873, 0.0140, 12), "8ac": (3.239, 0.0071, 12)}
agree = 0
for sheet, (t, p, df) in REPORTED.items():
    a, b = [V[c] for c in COLS if c.split()[0] == sheet]
    r = stats.ttest_ind(a, b)
    dfc = len(a) + len(b) - 2
    ok = abs(abs(r.statistic) - t) < 6e-4 and abs(r.pvalue - p) < 6e-5 and dfc == df
    agree += ok
    extra = ""
    if len(a) == len(b):
        rp = stats.ttest_rel(a, b)
        extra = f"; paired t = {abs(rp.statistic):.3f}, P = {rp.pvalue:.4f}, df = {len(a) - 1}"
    print(f"   {sheet:3s} reported t={t}, P={p}, df={df} | independent t = {abs(r.statistic):.4f}, "
          f"P = {r.pvalue:.4f}, df = {dfc}{extra}  {'match' if ok else 'DIFFERENT'}")
print(f"   {agree} of {len(REPORTED)} reported tests (t, P and df) equal the independent two-sample t-test")

print("\n6. 'Before CNO' vs 'After CNO' (same 7 mice, 7 rows each): correlation across rows")
for sheet in ("8k", "8q", "8w", "8ac"):
    a, b = [V[c] for c in COLS if c.split()[0] == sheet]
    r = stats.pearsonr(a, b)
    print(f"   {sheet:3s} Pearson r = {r[0]:6.3f} (n=7, P = {r[1]:.2f})")

try:
    import openpyxl
    wb = openpyxl.load_workbook(HERE / "sources" / "41467_2021_23224_MOESM12_ESM.xlsx", data_only=True)
except Exception as e:   # noqa: BLE001
    print(f"\n7-8. skipped (needs openpyxl and sources/41467_2021_23224_MOESM12_ESM.xlsx): {type(e).__name__}")
    raise SystemExit(0)

print("\n7. Transcription check: fig8_joint_flexion.csv equals the workbook's cells")
bad = 0
for c in COLS:
    sheet, group = c.split(" ", 1)
    ws = wb[sheet]
    j = 0 if group in ("wt", "Before CNO") else 1
    cells = [r[j] for r in ws.iter_rows(min_row=5, max_row=12, values_only=True)]
    vals = [float(x) for x in cells if x is not None]
    bad += vals != list(V[c])
print(f"   {16 - bad} of 16 columns identical")

print("\n8. Per-mouse flexion vs the mean angle traces on the neighbouring sheets (8f-8i, 8l-8o, 8r-8u, 8x-8aa)")
print("   Those sheets hold, per group, the mean and SD of the angle at 51 points of a normalised step cycle.")
TR = {"8j": ("8f", "8g"), "8k": ("8h", "8i"), "8p": ("8l", "8m"), "8q": ("8n", "8o"),
      "8v": ("8r", "8s"), "8w": ("8t", "8u"), "8ab": ("8x", "8y"), "8ac": ("8z", "8aa")}
for sheet, tr in TR.items():
    cols = [c for c in COLS if c.split()[0] == sheet]
    for c, t in zip(cols, tr):
        m = np.array([r[0] for r in wb[t].iter_rows(min_row=7, values_only=True) if isinstance(r[0], (int, float))])
        print(f"   {c:15s} mean per-mouse flexion {V[c].mean():6.2f} | range of group mean trace ({t}) {m.max() - m.min():6.2f}")

print("\n9. Seed-10 normal and uniform streams against every other numeric column of the workbook")
from numpy.lib.stride_tricks import sliding_window_view as swv   # noqa: E402
S = {"normal": np.random.RandomState(10).standard_normal(6000), "uniform": np.random.RandomState(10).random_sample(6000)}
hits, scanned = [], 0
for n in wb.sheetnames[1:]:
    ws = wb[n]
    data = list(ws.iter_rows(values_only=True))
    for j in range(ws.max_column):
        run = []
        for r in data + [(None,) * ws.max_column]:
            v = r[j] if j < len(r) else None
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                run.append(v)
                continue
            if len(run) >= 5 and len(set(run)) > 2 and n not in TR:
                x = np.array(run, float)
                xc = x - x.mean()
                scanned += 1
                for name, z in S.items():
                    W = swv(z, len(x))
                    Wc = W - W.mean(1, keepdims=True)
                    rr = (Wc @ xc) / np.sqrt((Wc ** 2).sum(1) * (xc ** 2).sum() + 1e-300)
                    p = int(np.argmax(np.abs(rr)))
                    if abs(rr[p]) > 1 - 1e-9:
                        hits.append((n, j, len(x), name, p))
            run = []
print(f"   runs of >= 5 values scanned (all sheets except the 8 flexion sheets): {scanned}; "
      f"exact linear matches at any offset 0-5999: {len(hits)}")
for h in hits:
    print("   match:", h)

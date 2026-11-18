# Reproducing data in "Locomotor deficits in a mouse model of ALS are paralleled by loss of V1-interneuron connections onto fast motor neurons" with a random number generator

**Summary**

- All **108 values in 16 columns** of the Fig. 8 Source Data (hindlimb joint "flexion" for hip, knee, ankle and foot: sheets 8j, 8k, 8p, 8q, 8v, 8w, 8ab, 8ac) are reproduced to their printed 7 decimals by one stream of NumPy's legacy normal generator, `np.random.seed(10)`, draws 0–107, consumed in order with no gaps.
- Each column is `np.random.normal(mean, sd, n)` with non-round `mean` and `sd` that appear nowhere in the paper and are not the published columns' own means and SDs.
- The paper presents these values as per-animal measurements from DeepLabCut tracking. It does not say they were simulated.
- All eight t-tests reported for these panels (t, df and P in the Fig. 8 legend) are reproduced from these values. The CNO comparisons use an independent two-sample test (df = 12) although they are described as the same 7 mice before and after CNO.

## Paper

Allodi I., Montañana-Rosell R., Selvan R., Löw P., Kiehn O. "Locomotor deficits in a mouse model of ALS are paralleled by loss of V1-interneuron connections onto fast motor neurons." *Nature Communications* 2021; 12: 3251.
[doi:10.1038/s41467-021-23224-7](https://doi.org/10.1038/s41467-021-23224-7) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC8166981).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The values are in the Source Data workbook (`41467_2021_23224_MOESM12_ESM.xlsx`), one sheet per panel. Sheets 8j, 8p, 8v and 8ab ('Hip flexion: wt vs SOD1 (degrees)' and the same for knee, ankle and foot) hold 8 wild-type and 5 SOD1 G93A values. Sheets 8k, 8q, 8w and 8ac ('Hip flexion: CNO (degrees)', etc.) hold 7 values "Before CNO" and 7 "After CNO". `fig8_joint_flexion.csv` transcribes the 16 columns, named `<sheet> <header>`.

What the paper says they are (Methods, *Lateral kinematics*): "The difference between the maximum and minimum angles within each step cycle was estimated to report the average joint angles per animal in Fig. 8." and "We used 15 complete cycles per animal to compute the average difference in the maximum and minimum joint angles." The Fig. 8 legend gives "wt N = 8 mice, SOD1 G93A N = 5 mice" and "N = 7 independent mice" for the CNO comparison, and says "data are presented as mean values ± SEM. Source data are provided as a Source Data file." The Data availability statement says "The data that support the findings of this study are available from the corresponding authors upon reasonable request. Source data are provided with this paper." The paper says nothing about simulated or synthetic values.

## Finding

```python
import numpy as np

np.random.seed(10)                                            # one stream, 108 draws in all

# Hip: sheets 8j (wt, SOD1) and 8k (before, after CNO)
hip_wt     = np.random.normal(44.59287652, 5.4766797, 8)      # 8j wt
hip_sod1   = np.random.normal(48.27031556, 6.2609485, 5)      # 8j SOD1
hip_before = np.random.normal(47.4167761, 4.224718, 7)        # 8k Before CNO
hip_after  = np.random.normal(47.94987112, 3.12699258, 7)     # 8k After CNO

# Knee: sheets 8p and 8q
knee_wt     = np.random.normal(51.68338613, 3.7702551, 8)     # 8p wt
knee_sod1   = np.random.normal(47.6416843, 3.4178775, 5)      # 8p SOD1
knee_before = np.random.normal(58.00929397, 6.3597361, 7)     # 8q Before CNO
knee_after  = np.random.normal(51.3277847, 4.1059197, 7)      # 8q After CNO

# Ankle: sheets 8v and 8w
ankle_wt     = np.random.normal(34.54557513, 2.4546589, 8)    # 8v wt
ankle_sod1   = np.random.normal(32.0332871, 2.7420647, 5)     # 8v SOD1
ankle_before = np.random.normal(40.73874218, 5.88318996, 7)   # 8w Before CNO
ankle_after  = np.random.normal(32.9903154, 2.74565588, 7)    # 8w After CNO

# Foot: sheets 8ab and 8ac
foot_wt     = np.random.normal(81.19073525, 3.5241559, 8)     # 8ab wt
foot_sod1   = np.random.normal(72.59216046, 4.0609758, 5)     # 8ab SOD1
foot_before = np.random.normal(75.37893402, 3.82381423, 7)    # 8ac Before CNO
foot_after  = np.random.normal(70.06190169, 4.6913211, 7)     # 8ac After CNO

columns = {
    "8j wt": hip_wt, "8j SOD1": hip_sod1,
    "8k Before CNO": hip_before, "8k After CNO": hip_after,
    "8p wt": knee_wt, "8p SOD1": knee_sod1,
    "8q Before CNO": knee_before, "8q After CNO": knee_after,
    "8v wt": ankle_wt, "8v SOD1": ankle_sod1,
    "8w Before CNO": ankle_before, "8w After CNO": ankle_after,
    "8ab wt": foot_wt, "8ab SOD1": foot_sod1,
    "8ac Before CNO": foot_before, "8ac After CNO": foot_after,
}
for name, values in columns.items():                          # each value printed to 7 decimals
    print(name, " ".join(f"{v:.7f}" for v in values))
```

- **Ranges.** Means run from 32.0 to 81.2 and SDs from 2.5 to 6.4 (hip 44.6–48.3, knee 47.6–58.0, ankle 32.0–40.7, foot 70.1–81.2).
- **Stream positions.** The 16 columns take draws 0–107 in sheet order (8j, 8k, 8p, 8q, 8v, 8w, 8ab, 8ac), wt, SOD1, before, after within each joint. The four wt columns start at draws 0, 27, 54 and 81.
- **Derived columns.** None. Every column is a direct draw.
- **Parameters.** `replay.py` uses the roundest `(mean, sd)` that reproduce every value of a column (7–8 decimals each). They are not unique: nearby pairs print the same values.
- **Disclosure.** The paper does not say these values were simulated.

Run `python replay.py` (NumPy only). It regenerates every value, writes `compare.csv` and exits non-zero on any mismatch. Its last line is:

    108 of 108 values reproduced at 7 decimals (16 columns, one stream, seed 10, draws 0-107)

## Published vs generated values

First two and last rows of each column (generated values rounded to 7 decimals; `compare.csv` has all 108 pairs with the unrounded generated value and the difference).

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2"></th><th colspan="2">Hip (sheet 8j)</th><th colspan="2">Knee (sheet 8p)</th><th colspan="2">Ankle (sheet 8v)</th><th colspan="2">Foot (sheet 8ab)</th></tr>
<tr><th>wt</th><th>SOD1</th><th>wt</th><th>SOD1</th><th>wt</th><th>SOD1</th><th>wt</th><th>SOD1</th></tr>
<tr><td>5</td><td>published</td><td align="right">51.8855493</td><td align="right">48.297184</td><td align="right">56.9541891</td><td align="right">48.3082158</td><td align="right">36.6129496</td><td align="right">35.128489</td><td align="right">87.3397323</td><td align="right">64.4929756</td></tr>
<tr><td></td><td>generated</td><td align="right">51.8855493</td><td align="right">48.297184</td><td align="right">56.9541891</td><td align="right">48.3082158</td><td align="right">36.6129496</td><td align="right">35.128489</td><td align="right">87.3397323</td><td align="right">64.4929756</td></tr>
<tr><td>6</td><td>published</td><td align="right">48.5102304</td><td align="right">47.1771526</td><td align="right">50.660712</td><td align="right">49.009553</td><td align="right">35.0452965</td><td align="right">30.1198468</td><td align="right">74.6492482</td><td align="right">77.0905368</td></tr>
<tr><td></td><td>generated</td><td align="right">48.5102304</td><td align="right">47.1771526</td><td align="right">50.660712</td><td align="right">49.009553</td><td align="right">35.0452965</td><td align="right">30.1198468</td><td align="right">74.6492482</td><td align="right">77.0905368</td></tr>
<tr><td>12</td><td>published</td><td align="right">45.187362</td><td align="right">–</td><td align="right">56.6166634</td><td align="right">–</td><td align="right">33.3140018</td><td align="right">–</td><td align="right">81.9564115</td><td align="right">–</td></tr>
<tr><td></td><td>generated</td><td align="right">45.187362</td><td align="right">–</td><td align="right">56.6166634</td><td align="right">–</td><td align="right">33.3140018</td><td align="right">–</td><td align="right">81.9564115</td><td align="right">–</td></tr>
</table>

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2"></th><th colspan="2">Hip (sheet 8k)</th><th colspan="2">Knee (sheet 8q)</th><th colspan="2">Ankle (sheet 8w)</th><th colspan="2">Foot (sheet 8ac)</th></tr>
<tr><th>Before CNO</th><th>After CNO</th><th>Before CNO</th><th>After CNO</th><th>Before CNO</th><th>After CNO</th><th>Before CNO</th><th>After CNO</th></tr>
<tr><td>5</td><td>published</td><td align="right">51.7609441</td><td align="right">41.7655295</td><td align="right">62.2081924</td><td align="right">52.6095294</td><td align="right">32.3931076</td><td align="right">33.854521</td><td align="right">78.101333</td><td align="right">61.1134089</td></tr>
<tr><td></td><td>generated</td><td align="right">51.7609441</td><td align="right">41.7655295</td><td align="right">62.2081924</td><td align="right">52.6095294</td><td align="right">32.3931076</td><td align="right">33.854521</td><td align="right">78.101333</td><td align="right">61.1134089</td></tr>
<tr><td>6</td><td>published</td><td align="right">48.3826739</td><td align="right">42.4983589</td><td align="right">55.7778413</td><td align="right">53.6482562</td><td align="right">38.6060906</td><td align="right">39.765636</td><td align="right">78.8902247</td><td align="right">65.732238</td></tr>
<tr><td></td><td>generated</td><td align="right">48.3826739</td><td align="right">42.4983589</td><td align="right">55.7778413</td><td align="right">53.6482562</td><td align="right">38.6060906</td><td align="right">39.765636</td><td align="right">78.8902247</td><td align="right">65.732238</td></tr>
<tr><td>11</td><td>published</td><td align="right">42.854905</td><td align="right">48.25991</td><td align="right">55.8524515</td><td align="right">54.2354329</td><td align="right">46.5576433</td><td align="right">38.4406746</td><td align="right">75.8281391</td><td align="right">74.0411206</td></tr>
<tr><td></td><td>generated</td><td align="right">42.854905</td><td align="right">48.25991</td><td align="right">55.8524515</td><td align="right">54.2354329</td><td align="right">46.5576433</td><td align="right">38.4406746</td><td align="right">75.8281391</td><td align="right">74.0411206</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Other seeds fail.** The same positions under seeds 0–1999 other than 10 give no linear fit below 1e-6 (0 of 31,984 seed-column pairs). For the 5-value columns the best other-seed residual is 0.37–0.63, against at most 2.5e-8 for seed 10.
2. **The paper's tests follow from these values.** An independent two-sample t-test on the published columns gives the reported t, df and P in all 8 cases (for example foot, wt vs SOD1: t = 3.4695, P = 0.0052, df = 11; foot, CNO: t = 3.2388, P = 0.0071, df = 12).
3. **The CNO comparison is unpaired.** The legend says "N = 7 independent mice" for both conditions, but the reported df is 12. If the rows are the same mice in the same order, the before/after columns are uncorrelated (Pearson r from −0.37 to 0.16, P ≥ 0.41) and a paired test would give P = 0.82 (hip), 0.030 (knee), 0.022 (ankle), 0.032 (foot), against the reported 0.79, 0.021, 0.014, 0.0071.
4. **The parameters are not the columns' statistics.** The fitted mean differs from the published column's mean by 0.12–2.25, and the fitted sd from its sample SD (for example 8j wt: 5.48 against 4.89). No (mean, sd) pair is printed in the paper.
5. **Per-mouse flexion against the mean traces.** The neighbouring sheets (8f–8i and so on) give group mean angle traces at 51 normalised step-cycle points. Their range is 14.6–37.4 degrees, always below the mean per-mouse flexion in the matching column (32.5–80.3). A per-cycle maximum minus minimum is expected to exceed the range of an averaged curve, so this is not by itself an inconsistency; see Open checks.

## Not explained

- **Where the parameters come from.** The `(mean, sd)` pairs have no counterpart in the paper's text or figures that we found. Possible explanations include summary statistics from an earlier dataset or analysis, or a script written with placeholder values.
- **The rest of the workbook.** The screen reported only these four wt-vs-SOD1 sheets directly (the 5- and 7-value CNO columns were found by following the stream). A scan of the seed-10 normal and uniform streams (offsets 0–5,999) against every other run of five or more numeric values in the workbook, including the 51-point trace sheets, finds no other exact linear match (`python checks.py`, check 9). Other seeds and generators were not scanned beyond the screen's own output.
- **The trace sheets** (8f–8i, 8l–8o, 8r–8u, 8x–8aa) are not reproduced by seed 10.

## Open checks

- Compare with the authors' analysis code (stated to be at github.com/kiehnlab/Locomotor-Allodi2021) and the DeepLabCut tracks, which were not downloaded here.
- Look for an earlier version of the kinematic data (a thesis or preprint by the first author); none was searched for.
- Confirm that the journal's Source Data file equals the PMC copy used here.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-09).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- The generator is NumPy's legacy `RandomState` (`numpy_legacy:normal:even` in `rngdetect` naming). Its normals come from the polar Box–Muller method, which produces two values per round and caches the second, so successive `normal(..., n)` calls with odd `n` continue the same stream; the 16 calls are the same as `standard_normal(108)` scaled column by column.
- Blocks of odd length (5 and 7) leave a cached value for the next block, so block boundaries are not pair boundaries. The total of 108 draws is even.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2021_23224_MOESM12_ESM.xlsx [8ab], column 'Figure' | `np.random.seed(10)`, then `np.random.normal(81.19073524, 3.52415591, 89)` | — | 81–88 | 8 of 8 |
| F2B1 | 41467_2021_23224_MOESM12_ESM.xlsx [8j], column 'Figure' | `np.random.seed(10)`, then `np.random.normal(44.59287652, 5.47667972, 8)` | — | 0–7 | 8 of 8 |
| F3B1 | 41467_2021_23224_MOESM12_ESM.xlsx [8p], column 'Figure' | `np.random.seed(10)`, then `np.random.normal(51.68338613, 3.7702551, 35)` | — | 27–34 | 8 of 8 |
| F4B1 | 41467_2021_23224_MOESM12_ESM.xlsx [8v], column 'Figure' | `np.random.seed(10)`, then `np.random.normal(34.54557513, 2.45465891, 62)` | — | 54–61 | 8 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `fig8_joint_flexion.csv` | the 16 columns of the eight Source Data sheets, transcribed |
| `replay.py` | regenerates all 108 values with NumPy, writes `compare.csv`, exits non-zero on a mismatch |
| `compare.csv` | published, generated (exact) and diff for every value |
| `checks.py` | stream-specificity, t-test, correlation and workbook-scan checks |
| `checks_output.txt` | saved output of `python checks.py` |
| `requirements.txt` | `numpy`, `scipy`; `openpyxl` only for checks 7–9 |
| `sources/` | the Source Data workbook (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by the Lundbeck Foundation (I.A.), the Björklund foundation (I.A.), the A.P. Møller foundation (I.A.), the Novo Nordisk Laureate Program (O.K., NNF15OC0014186), The Lundbeck Foundation (O.K.), the Louis-Hansen foundation (R.M.R.) and The Faculty of Health and Medical Sciences (O.K.)."

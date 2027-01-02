# Results: Audit of the T-5592 Single-Microphone Judge (`twice <= 0.5`) Against Four-Microphone SADEON Ground Truth

Date: 2027-01-02
Owner: @antonakulov
Status: **Exploratory methodological audit on already-published repository tables** ([`plan.md`](plan.md) locked in commit C1 before scoring; full verified output in [`summary.txt`](summary.txt); zero modifications to `plan.md` or shared project ledgers; does not move the translation progress bar).

## Executive Summary and Locked Verdicts

Using 100% local repository tables (<0.6 MB compressed) and pure Python 3 stdlib, we reproduced [`known.txt`](../california-four/known.txt) and [T-5592 (`count.txt`)](../six-regions/new/count.txt) to exact published integers, measured separate four-microphone confusion matrices for version 3 (`old`), mended version 4 with 3 mends (`new_3mends`), and mended version 4 with Mend 5 (`no_beat.drop`) replayed (`new_with_nobeat`), evaluated Rogan-Gladen deconvolution across all four T-5592 regions with joint two-sample cluster bootstrap (`B = 10,000`), and mapped why `twice > 0.5` discards 25-26% of four-microphone-backed lines on SADEON.

| Locked Verdict ([`plan.md`](plan.md) Section 4) | Outcome | Primary Quantitative Basis ([`summary.txt`](summary.txt)) |
| --- | --- | --- |
| **Verdict A (Judge symmetry & circularity)** | **`CIRCULARITY_AND_UNEQUAL_JUDGE_CONFIRMED`** | Replaying Mend 5 (`no_beat.drop`) on SADEON algebraically inflates `new`'s judge `TPR` by **`+10.85 pp`** (`+2.78` to `+18.37`, `p = 0.00010`) and `FPR` by **`+4.07 pp`** (`+0.71` to `+7.83`, `p = 0.00010`) while leaving `PPV` identically unchanged (`dPPV = +0.00 pp`). In T-5592, `twice > 0.5` rejects `33.49%` of `follow`-passing `old` lines vs `5.05%` of `new` lines (`+28.44 pp`, `p = 0.00010`); applying `no_beat.drop` symmetrically to `old` eliminates **`114.8%`** of T-5592's `+15.10 pp` per-line confirmation gain (`73.40%` `old_with_nobeat` vs `71.17%` `new`, **`-2.23 pp`**, 95% CI `-9.64` to `+5.43`, `p = 0.539`). |
| **Verdict B (Deconvolved precision gain in T-5592)** | **`PRECISION_GAIN_UNVERIFIED_NON_TRANSPORTABLE`** (ALL and all 4 regions) | **Every single one of the 50 deconvolution cells** (5 calibration regimes x 2 judge rules x 5 targets) fails the identifiability/transportability gate (`gate = FAIL`). Under `follow + twice <= 0.5`, T-5592's observed confirmation rates (`71.17%` overall; `63.42%-78.63%` by region) exceed SADEON's `TPR` (`50.81%` 3-mend, `61.66%` with Mend 5, `65.22%` deep strict-elevation), producing raw Rogan-Gladen estimates of `108%-292%` (`UPPER_BOUNDARY_VIOLATION` in `76.4%-98.9%` of joint bootstrap draws for `new`). All clipped joint 95% CIs for `new - old` precision include `0.00 pp`. |
| **Verdict C (Mechanisms of SADEON `twice > 0.5` true-line loss)** | **H1 `SECONDARY_CONTRIBUTOR`**, **H2 `PRIMARY_DRIVER`**, **H3 `PRIMARY_DRIVER`** (see signed nuance below), **H4 `NOT_SUPPORTED`** (both `old` and `new_3mends`) | **71.9% (`old`) to 75.3% (`new_3mends`)** of SADEON `four == 1` (`follow >= 0.15`) lines dropped by `twice > 0.5` are **azimuth-only (`side == 1, answer != 1`)** (`59.41%` / `52.61%` drop rate vs `14.93%` / `15.94%` on strict elevated surface echoes `answer == 1`; `OR = 8.34` / `5.86`, `p <= 0.00070`). On strict `answer == 1` whale echoes, drop rate is driven by long delays (`>= 250 ms`), high `delay / t_2way` (`Cliff's delta = +0.58` to `+0.60`), `2x` harmonics (`50%-55%` drop rate), and stationary multi-line combs (`lines_within_15s` median `9-14` vs `2`, `abs_way = 0.000`) — **NOT** multi-whale sperm-whale crowding (signed `multi_whale_min >= 2` diff is **negative**, `-15.63 pp` / `-6.69 pp`, and `click_rate_s` Cliff's delta is **negative**, `-0.54` / `-0.33`). |

**Crucial distinction between per-line precision and half-minute yield:** This audit refutes the claim that T-5592's `+15.10 pp` confirmed-line precision advantage (`71.2%` vs `56.1%`) reflects higher intrinsic precision of `new` over `old` — that precision gap vanishes completely (`-2.23 pp`) once `old` receives the exact same `no_beat.drop` beat-cluster post-filter. At the same time, applying `no_beat.drop` symmetrically to `old` removes `457` beat-cluster `old` lines (`316` half-minutes inflated by uncleaned beats under `follow`-only), leaving `new` with a substantial **half-minute yield advantage** (`+61.5%`, 95% CI `+40.2%` to `+90.4%` under `follow + twice <= 0.5`; and `+53.2%`, `+33.9%` to `+78.7%` under `follow`-only). Because even `follow`-only has a `45.7%-55.3%` SADEON `FPR` (`25.0%-29.4%` in deep SADEON `four`), single-microphone judging cannot certify how many of `new`'s extra lines are true whale echoes versus false positives without multi-microphone ground truth.

---

## 1. Exact Baseline Reproduction

All 9 tabular inputs and 2 reference files matched their locked SHA-256 checksums, `known_lines.csv.gz` joined 1-to-1 with `mended/atlantic-lines.csv.gz` (`5,307 / 5,307` rows) with `four == backed(answer, side)` on 100% of rows, and every published figure in [`known.txt`](../california-four/known.txt) and [`six-regions/new/count.txt`](../six-regions/new/count.txt) reproduced exactly:

- **SADEON [`known.txt`](../california-four/known.txt):**
  - `old` (`1,819` lines, wrong `4.01%`): backed `853` (`81.24%` follow, `54.98%` follow+twice, `-26.26 pp` drop); not backed `559` (`55.28%` -> `37.39%`); cannot be asked `407` (`65.85%` -> `44.72%`).
  - `new` (`3,488` lines, 3 mends, wrong `5.33%`): backed `1,722` (`76.48%` follow, `50.81%` follow+twice, `-25.67 pp` drop); not backed `933` (`45.98%` -> `36.33%`); cannot be asked `833` (`42.14%` -> `36.97%`).
- **T-5592 [`count.txt`](../six-regions/new/count.txt) (`120` whale recordings, `96` recorder-weeks, `117` calendar dates, `257 / 3,621` ship half-minutes removed):**
  - `follow + twice <= 0.5`: `old` `1,112 / 1,983` (`56.08%`), `new` `2,143 / 3,011` (`71.17%`), gap **`+15.10 pp`** (`+4.45` to `+24.26`); half-minutes `995 - 18` vs `1,624 - 24` = **`+63.8%`** (`+41.9` to `+94.3`).
  - `follow`-only: `old` `1,672 / 1,983` (`84.32%`), `new` `2,257 / 3,011` (`74.96%`), gap **`-9.36 pp`** (`-16.29` to `-1.77`); half-minutes `1,397 - 20` vs `1,679 - 31` = **`+19.7%`** (`-2.0` to `+46.8`).
  - With ships retained: `old` `1,225 / 2,313` (`52.96%`), `new` `2,486 / 3,580` (`69.44%`), half-minutes `1,081 - 18` vs `1,753 - 32` (`+61.9%`).

---

## 2. Equal-Judge Breakdown, Algebraic Circularity, and Symmetric `no_beat.drop` Counterfactual

### 2.1. Separate SADEON 4-Mic Confusion Matrices (152 Calendar-Date Clusters)

| Truth | Judge Rule | Finder Arm | TP | FN | FP | TN | TPR (95% CI) | FPR (95% CI) | PPV | Youden J (95% CI) | Amp `1/J` |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- | ---: | --- | ---: |
| `four` | `follow_and_twice` | `old` | 469 | 384 | 209 | 350 | 54.98% (43.87-70.09) | 37.39% (26.46-46.74) | 69.17% | 17.59 pp (0.19-40.68) | 5.68x |
| `four` | `follow_and_twice` | `new_3mends` | 875 | 847 | 339 | 594 | 50.81% (41.65-62.32) | 36.33% (25.90-44.66) | 72.08% | 14.48 pp (0.35-33.19) | 6.91x |
| `four` | `follow_and_twice` | `new_with_nobeat` | 875 | 544 | 339 | 500 | **61.66%** (53.88-69.85) | **40.41%** (27.30-50.96) | 72.08% | 21.26 pp (7.14-38.23) | 4.70x |
| `four` | `follow_and_twice` | `old_with_nobeat` | 469 | 215 | 209 | 282 | **68.57%** (59.18-77.87) | **42.57%** (28.24-56.43) | 69.17% | 26.00 pp (11.69-42.41) | 3.85x |
| `four` | `follow_only` | `old` | 693 | 160 | 309 | 250 | 81.24% (70.25-89.58) | 55.28% (38.62-68.97) | 69.16% | 25.97 pp (16.56-39.05) | 3.85x |
| `four` | `follow_only` | `new_3mends` | 1317 | 405 | 429 | 504 | 76.48% (68.12-83.37) | 45.98% (31.81-57.02) | 75.43% | 30.50 pp (21.67-41.38) | 3.28x |
| `four` | `follow_only` | `new_with_nobeat` | 1023 | 396 | 383 | 456 | 72.09% (64.59-79.00) | 45.65% (31.63-56.87) | 72.76% | 26.44 pp (17.08-38.66) | 3.78x |
| `answer_strict` | `follow_and_twice` | `old` | 359 | 196 | 293 | 499 | 64.68% (53.19-76.40) | 36.99% (30.59-44.04) | 55.06% | 27.69 pp (14.49-40.86) | 3.61x |
| `answer_strict` | `follow_and_twice` | `new_3mends` | 575 | 358 | 580 | 989 | 61.63% (51.84-71.97) | 36.97% (30.52-43.36) | 49.78% | 24.66 pp (14.05-36.73) | 4.05x |
| `answer_strict` | `follow_and_twice` | `new_with_nobeat` | 575 | 297 | 580 | 666 | 65.94% (56.46-75.46) | **46.55%** (38.41-53.91) | 49.78% | 19.39 pp (9.06-30.93) | 5.16x |

**Algebraic Circularity Mechanism:** Because [`no_beat.py:drop()`](../california-four/no_beat.py) removes strictly a subset of lines with `twice > 0.50` — every one of which is guaranteed to fail the `follow + twice <= 0.50` judge (`J = 0`) — adding Mend 5 to a finder **never removes a single `TP` or `FP`** (`TP = 875`, `FP = 339`, `dPPV = +0.00 pp` identically) and removes **only `FN` and `TN`**. Therefore, Mend 5 mechanically inflates BOTH `TPR` and `FPR` of the judge on any finder that uses it:
- On SADEON `four` truth (`follow + twice`): `new_with_nobeat - new_3mends` shifts `dTPR = +10.85 pp` (`+2.78` to `+18.37`, `p = 0.00010`) and `dFPR = +4.07 pp` (`+0.71` to `+7.83`, `p = 0.00010`).
- On SADEON `answer_strict` truth (`follow + twice`): `new_with_nobeat - new_3mends` inflates `dFPR` by **`+9.58 pp`** (`+2.76` to `+15.66`, `p = 0.00010`) — more than twice its `dTPR` shift (`+4.31 pp`, `p = 0.01110`) — actively **reducing** judge Youden J by `-5.27 pp` (`-10.52` to `-0.65`) and pushing `new_with_nobeat - old` `dFPR` to **`+9.55 pp`** (`+1.61` to `+17.86`, `p = 0.01030`).
- Under `follow_only` on SADEON `four`, `new_with_nobeat` already differs sharply from `old`: `dTPR = -9.15 pp` (`-14.65` to `-2.36`, `p = 0.00710`) and `dFPR = -9.63 pp` (`-16.09` to `-0.92`, `p = 0.03170`).
- Cluster-unit sensitivity (`129` recorder-weeks and `160` recorder-days vs `152` calendar dates) leaves all conclusions unchanged; notably, under `129` recorder-weeks, SADEON `Youden J` 95% CIs for `old` (`-4.56` to `+43.81 pp`) and `new_3mends` (`-2.63` to `+36.83 pp`) even cross zero!

### 2.2. Model-Free T-5592 Symmetric-Filter Counterfactual (`old_with_nobeat` vs `new`)

Replaying `no_beat.drop` per `(recording, piece)` before ship exclusion inside T-5592 confirms **0 / 3,580** `new` lines retrigger `no_beat.drop` (verifying exact parity with [`read_here.py`](../six-regions/read_here.py)), while dropping `648` `old` lines total (`468` in non-ship half-minutes: `457` of which had `follow >= 0.15` and `0` of which were confirmed under `follow + twice <= 0.5`).

| Region | Published `follow + twice` (`old` vs `new`) | Gap | Symmetric `old_with_nobeat` vs `new` (`follow + twice`) | Residual Gap (95% CI; `p_boot`) | Gap Reduction | Symmetric `old_with_nobeat` vs `new` (`follow`-only) | Symmetric HM Gain (`follow+twice` / `follow`-only) |
| --- | --- | ---: | --- | --- | ---: | --- | --- |
| **ALL (4 regions)** | 56.08% vs 71.17% | +15.10 pp | **73.40%** (1112/1515) vs 71.17% | **-2.23 pp** (-9.64 to +5.43; p=0.53885) | **114.8%** | 80.20% vs 74.96% (**-5.24 pp**, p=0.185) | **+61.5%** (+40.2 to +90.4) / **+53.2%** (+33.9 to +78.7) |
| American Samoa | 50.90% vs 63.42% | +12.51 pp | 54.34% (282/519) vs 63.42% | +9.08 pp (-1.33 to +15.12; p=0.14289) | 27.4% | 63.58% vs 69.88% (+6.30 pp, p=0.657) | +86.3% / +70.9% |
| Blake Plateau | 43.93% vs 78.63% | +34.70 pp | **83.28%** (264/317) vs 78.63% | **-4.65 pp** (-13.56 to +6.75; p=0.35306) | **113.4%** | 90.22% vs 83.52% (**-6.70 pp**, p=0.019) | +44.2% / +36.5% |
| Onslow Bay | 51.18% vs 68.11% | +16.93 pp | **85.39%** (152/178) vs 68.11% | **-17.28 pp** (-33.88 to +2.32; p=0.08009) | **202.0%** | 90.45% vs 70.38% (**-20.07 pp**, p=0.019) | +106.2% / +99.4% |
| Point Sur | 77.97% vs 75.50% | -2.47 pp | **82.63%** (414/501) vs 75.50% | **-7.14 pp** (-13.85 to +0.71; p=0.07389) | -189.1% | 87.43% vs 76.86% (**-10.57 pp**, p=0.006) | +33.6% / +28.5% |

**Takeaway:** The apparent per-line confirmation gain of `new` over `old` in T-5592 (`+15.10 pp` overall; `+34.70 pp` at Blake Plateau; `+16.93 pp` at Onslow Bay) is driven overwhelmingly by `old` carrying `468` uncleaned beat-cluster lines (`284` at Blake Plateau, `119` at Onslow Bay) that `new` had already deleted with `no_beat.drop`. Once both finders undergo the same cluster filter, `old_with_nobeat` equals or exceeds `new` in per-line confirmation rate overall (`73.40%` vs `71.17%`) and in three of four regions, while `new` retains a large half-minute yield advantage (`+53.2%` to `+61.5%`).

---

## 3. Rogan-Gladen Deconvolution, Uncertainty Decomposition, and Non-Transportability

### 3.1. Why SADEON Calibration Does Not Transport Even Within SADEON

Stratifying SADEON by water depth exposes massive environment dependence in the single-microphone judge BEFORE even leaving the US Atlantic:

| SADEON Depth Stratum | Truth | Rule | Arm | N1 | N0 | TPR (95% CI) | FPR (95% CI) | Youden J (95% CI) |
| --- | --- | --- | --- | ---: | ---: | --- | --- | --- |
| **Deep (`>= 460 m`, BLE/SAV/WIL)** | `four` | `follow_and_twice` | `old` | 422 | 124 | 64.22% (51.07-77.62) | **20.16%** (8.67-36.67) | **44.06 pp** (26.01-60.83) |
| **Deep (`>= 460 m`, BLE/SAV/WIL)** | `four` | `follow_and_twice` | `new_with_nobeat` | 765 | 233 | 66.54% (56.41-76.28) | **23.61%** (14.28-33.72) | **42.93 pp** (33.34-53.25) |
| **Shallow (`< 300 m`, VAC/HAT/GoM)** | `four` | `follow_and_twice` | `old` | 431 | 435 | 45.94% (33.47-72.80) | **42.30%** (29.97-52.47) | **3.64 pp** (-15.61-39.71) |
| **Shallow (`< 300 m`, VAC/HAT/GoM)** | `four` | `follow_and_twice` | `new_with_nobeat` | 654 | 606 | 55.96% (44.80-69.08) | **46.86%** (29.76-58.99) | **9.10 pp** (-8.62-33.71) |

Moving from shallow (`212-291 m`) to deep (`460-868 m`) SADEON sites reduces `four` `FPR` by **`-19.88` to `-23.26 pp`** (`p = 0.0099-0.0349`) under `follow + twice` (and `-22.76` to `-38.91 pp` under `follow`-only), raising judge separation `Youden J` from near-zero (`2.66-9.10 pp`, practically blind in shallow water) to `34.92-44.06 pp`. In addition, Manski extreme bounds for the `22%-24%` unaskable `four == -1` lines (`407` `old`, `833` `new_3mends`) shift pooled `Youden J` down to `9.97-14.51 pp`.

### 3.2. Rogan-Gladen Deconvolution Results Across T-5592 Regions

Because T-5592's four regions are both deeper (`750-1,412 m`) and ship-filtered (`row < 4.41`), their observed confirmation rates `p_obs` routinely **exceed SADEON's `TPR`**, driving raw Rogan-Gladen estimates `p_raw = (p_obs - FPR) / (TPR - FPR)` above `100%` (`UPPER_BOUNDARY_VIOLATION`):

| Calibration Regime | Rule | Target | `p_obs` (old, new) | `p_raw` (old, new) | `p_clip` old / new | `d_clip` Joint 95% CI | Target-only CI | Cal-only CI | New % OOB >100% | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | --- |
| `cal_separate_nobeat` | `follow+twice` | **ALL** | 56.1%, 71.2% | 106.2%, **144.7%** | 100.0% / 100.0% | +0.00 pp (+0.00 to +66.60) | +0.00 to +60.91 | +0.00 to +39.29 | **95.0%** | **FAIL** |
| `cal_separate_nobeat` | `follow+twice` | American Samoa | 50.9%, 63.4% | 76.8%, **108.3%** | 76.8% / 100.0% | +23.19 pp (-1.09 to +71.78) | +0.00 to +62.16 | -6.89 to +53.57 | **59.6%** | **FAIL** |
| `cal_separate_nobeat` | `follow+twice` | Blake Plateau | 43.9%, 78.6% | 37.2%, **179.8%** | 37.2% / 100.0% | +62.84 pp (+0.00 to +100.00) | +0.00 to +100.00 | +25.93 to +100.00 | **98.9%** | **FAIL** |
| `cal_separate_nobeat` | `follow+twice` | Onslow Bay | 51.2%, 68.1% | 78.4%, **130.3%** | 78.4% / 100.0% | +21.62 pp (+0.00 to +100.00) | +0.00 to +100.00 | +0.00 to +56.39 | **75.8%** | **FAIL** |
| `cal_separate_nobeat` | `follow+twice` | Point Sur | 78.0%, 75.5% | **230.6%**, **165.1%** | 100.0% / 100.0% | +0.00 pp (+0.00 to +0.00) | +0.00 to +0.00 | +0.00 to +0.00 | **97.9%** | **FAIL** |
| `cal_separate_3mends` | `follow+twice` | **ALL** | 56.1%, 71.2% | 106.2%, **240.6%** | 100.0% / 100.0% | +0.00 pp (+0.00 to +67.41) | +0.00 to +60.91 | +0.00 to +39.85 | **89.6%** | **FAIL** |
| `cal_equal_old` | `follow+twice` | **ALL** | 56.1%, 71.2% | 106.2%, **192.0%** | 100.0% / 100.0% | +0.00 pp (+0.00 to +66.57) | +0.00 to +60.91 | +0.00 to +37.61 | **88.8%** | **FAIL** |
| `cal_deep_strict_nobeat` | `follow+twice` | **ALL** | 56.1%, 71.2% | 69.4%, **130.0%** | 69.4% / 100.0% | +30.57 pp (+0.00 to +67.03) | +0.00 to +58.88 | +0.00 to +57.51 | **76.4%** | **FAIL** |
| `cal_deep_strict_nobeat` | `follow+twice` | American Samoa | 50.9%, 63.4% | 56.0%, 90.9% | 56.0% / 90.9% | +34.98 pp (-9.19 to +56.02) | +0.00 to +44.76 | +0.49 to +56.31 | **43.6%** | **FAIL** |
| `cal_separate_nobeat` | `follow_only` | **ALL** | 84.3%, 75.0% | **111.8%**, **110.8%** | 100.0% / 100.0% | +0.00 pp (-10.45 to +32.94) | -5.61 to +26.51 | -6.19 to +15.43 | **72.1%** | **FAIL** |
| `cal_separate_3mends` | `follow_only` | **ALL** | 84.3%, 75.0% | **111.8%**, 95.0% | 100.0% / 95.0% | -4.99 pp (-22.92 to +20.36) | -18.95 to +14.41 | -18.28 to +1.17 | **40.8%** | **FAIL** |
| `cal_equal_old` | `follow_only` | **ALL** | 84.3%, 75.0% | **111.8%**, 75.8% | 100.0% / 75.8% | -24.20 pp (-55.81 to +0.00) | -40.98 to +0.00 | -50.91 to +0.00 | 16.4% | **FAIL** |

**Key deconvolution takeaways:**
1. **Non-transportability is proved directly by the data:** Under `cal_separate_nobeat`, `cal_separate_3mends`, `cal_equal_old`, and even `cal_deep_strict_nobeat` (`depth >= 460 m`, strict `answer == 1`), `p_obs_new` in T-5592 (`71.17%` overall, up to `78.63%` at Blake Plateau) exceeds SADEON `TPR_new` (`50.81%-65.22%`), proving mathematically that T-5592's true regional `TPR` is higher than SADEON's.
2. **Uncertainty decomposition:** In `cal_separate_nobeat` (`follow+twice`, ALL), target-only CI (`+0.00` to `+60.91 pp`) and calibration-only CI (`+0.00` to `+39.29 pp`) are both wide and compound into a `+0.00` to `+66.60 pp` joint CI; under `follow`-only (`cal_separate_3mends`), calibration uncertainty alone spans `-18.28` to `+1.17 pp` and target uncertainty `-18.95` to `+14.41 pp`. Switching target clusters to `117` calendar dates or calibration clusters to `129` recorder-weeks reproduces the exact same universal `gate = FAIL` outcome.
3. **American Samoa is the closest to interior identifiability, yet still fails:** Under `cal_deep_strict_nobeat` (`follow+twice`), American Samoa has interior point estimates (`55.96%` old vs `90.94%` new), yet `43.6%` of joint draws still exceed `100%` and the joint 95% CI (`-9.19` to `+56.02 pp`) crosses zero.

---

## 4. Physical Map of True-Line Loss Under `twice <= 0.5` (For `Hear` Detector Developers)

### 4.1. Layer 1 (H1): 72-75% of SADEON's 25-26% True-Line Drop Is `side`-Only Label Contamination

In [`known_lines.csv.gz`](../california-four/known_lines.csv.gz), `four == 1` is the union `answer == 1 OR side == 1`. While `answer == 1` requires the echo to arrive from **above** the click (`> 3 deg` elevation, rejecting horizontal ships), `side == 1` checks **azimuth only** (`< 8 deg`). Decomposing `four == 1` (`follow >= 0.15`) reveals:

| SADEON Arm (`follow >= 0.15`) | `four == 1` All | Strict `answer == 1` (True Elevated Echoes) | `side`-Only (`four == 1, answer != 1`) | H1 Contrast (`side`-Only minus `answer == 1`) |
| --- | --- | --- | --- | --- |
| `old` (version 3) | 224 / 693 (**32.32%**) dropped | **63 / 422 (14.93%)** dropped (`6.87%` in beat clusters) | **161 / 271 (59.41%)** dropped (`50.55%` in beat clusters) | **+44.48 pp** (+15.01 to +57.01, `p = 0.00030`, **OR = 8.34**) |
| `new_3mends` | 442 / 1,317 (**33.56%**) dropped | **109 / 684 (15.94%)** dropped (`8.48%` in beat clusters) | **333 / 633 (52.61%)** dropped (`37.28%` in beat clusters) | **+36.67 pp** (+15.52 to +49.06, `p = 0.00070`, **OR = 5.86**) |

Of all `four == 1` (`follow >= 0.15`) lines discarded by `twice > 0.5`, **`71.9%`** (`161/224`, `old`) and **`75.3%`** (`333/442`, `new_3mends`) are azimuth-only lines (almost all with explicit `answer == 0`: `158/161` and `326/333`!). On deep SADEON sites (`>= 460 m`), the `twice > 0.5` loss rate on strictly elevated `answer == 1` whale echoes falls further to just **`7.09%`** (`18/254`, `old`) and **`7.93%`** (`31/391`, `new_3mends`).

### 4.2. Layer 2 (H2-H4): Why Strictly Elevated `answer == 1` Whale Echoes Still Fail `twice <= 0.5`

Comparing dropped (`twice > 0.5`) vs retained (`twice <= 0.5`) strictly elevated `answer == 1` lines (`follow >= 0.15`) on SADEON pinpoints the exact physical and algorithmic mechanisms:

| Feature (Strict `answer == 1`, `follow >= 0.15`) | `old` Dropped (`n=63`) vs Kept (`n=359`) | `old` Effect (95% CI) | `new_3mends` Dropped (`n=109`) vs Kept (`n=575`) | `new_3mends` Effect (95% CI) | Physical Interpretation |
| --- | --- | --- | --- | --- | --- |
| `delay_to_2way = ms / (2 H / c)` | **0.662** vs 0.205 | Cliff's `d = +0.5976` (+0.059 to +0.800, `p=0.025`) | **0.391** vs 0.146 | Cliff's `d = +0.5778` (+0.266 to +0.754, `p=0.0005`) | **Primary multipath driver (H2):** delays large relative to water-column bounce time `2H/c` trigger 2nd-order reflections / shallow reverberation at `2*ms` |
| Echo delay `ms` | **264.0** vs 149.8 ms | Cliff's `d = +0.3555` (+0.039 to +0.569, `p=0.022`) | **265.0** vs 97.9 ms | Cliff's `d = +0.3785` (+0.008 to +0.623, `p=0.047`) | `delay >= 250 ms` drop rate is `24.3%-36.1%` vs `4.6%-9.5%` at `< 60 ms` (`OR = 5.42` for `new`, `p=0.0011`) |
| `has_2x_line` (harmonic at `2*ms`) | 50.0% vs 12.2% drop | +37.76 pp (-5.57 to +51.85, `OR=7.17`) | 54.6% vs 12.6% drop | **+41.99 pp** (+13.42 to +59.50, `p=0.0037`, `OR=8.35`) | Co-occurring line at `2*ms` directly drives `over(2) / over(1) > 0.5` |
| Shallow depth (`< 300 m` vs `>= 460 m`) | 26.8% vs 7.1% drop | +19.70 pp (-4.46 to +41.98, `OR=4.80`) | 26.6% vs 7.9% drop | +18.69 pp (-4.42 to +37.60, `OR=4.21`) | Strong point contrast (nearly 4x higher loss in shallow water), wide date CI from clustered deployments |
| `lines_within_15s` (concurrent lines) | **9.0** vs 2.0 lines | Cliff's `d = +0.5943` (-0.091 to +0.806) | **14.0** vs 2.0 lines | **Cliff's `d = +0.7132`** (+0.280 to +0.834, `p=0.0045`) | Multi-line harmonic combs (NOT multi-whale minutes!): `46%-53%` sit inside `no_beat.drop` clusters with `abs_way = 0.000` |
| **`multi_whale_min >= 2` (H3 sign reversal!)** | **3.0%** vs 18.6% drop | **-15.63 pp** (-30.37 to -3.30, `p=0.0035`, `OR=0.14`) | **10.2%** vs 16.9% drop | -6.69 pp (-20.94 to +8.73, `OR=0.56`) | **Real multi-whale minutes have LOWER `twice > 0.5` loss on SADEON!** |
| **`click_rate_s` (H3 sign reversal!)** | **0.94** vs 2.81 /s | **Cliff's `d = -0.5403`** (-0.701 to -0.079, `p=0.024`) | **0.94** vs 1.85 /s | Cliff's `d = -0.3340` (-0.528 to +0.100) | Dropped SADEON lines occur in lower-click-rate recordings (dominated by shallow harmonic/comb episodes) |
| `above_ratio` (4-mic vertical purity) | **0.150** vs 0.743 | **Cliff's `d = -0.6767`** (-0.860 to -0.112, `p=0.012`) | **0.229** vs 0.750 | **Cliff's `d = -0.6814`** (-0.825 to -0.268, `p=0.0045`) | Even among `answer == 1`, dropped lines have mixed vertical/horizontal pairs (`above/pairs` ~0.15-0.23 vs ~0.75) |
| Track span `track_span_s`, `score`, `follow`, `abs_way` (H4) | 90 vs 65 s; `abs_way` 0.00 vs 0.10 | All H4 CIs cross 0 (`NOT_SUPPORTED`) | 450 vs 330 s; `abs_way` 0.00 vs 0.05 | All H4 CIs cross 0 (`NOT_SUPPORTED`) | Dropped SADEON lines are NOT short/weak/drifting — they are stationary (`abs_way = 0.000`) |

*Important H3 sign disclosure:* Under the locked unsigned `|Cliff's delta| >= 0.25` rule in [`plan.md`](plan.md) Section 4.3, `H3` evaluates to `PRIMARY_DRIVER` for both `old` (via `click_rate_s = -0.5403`, **opposite** to crowding) and `new_3mends` (via `lines_within_15s = +0.7132` and `multi_line = +16.88 pp`). Inspecting the signed covariates resolves the ambiguity: genuine multi-whale crowding (`multi_whale_min >= 2`, `click_rate_s`) does **not** drive SADEON `twice > 0.5` loss; rather, **high concurrent line multiplicity (`9-14` lines per window) from stationary harmonic/multipath combs** does.

### 4.3. Cross-Ocean Bridge to T-5592 (Why American Samoa Behaves Differently)

In T-5592 (`follow >= 0.15`, ship half-minutes excluded), `old` and `new` exhibit two sharply distinct `twice > 0.5` failure regimes:
1. **`old` (`560 / 1,672 = 33.49%` dropped):** **`81.61%` (`457 / 560`) sit inside `no_beat.drop` beat clusters** (`92.79%` at Blake Plateau, `92.86%` at Onslow Bay, `55.56%` at Point Sur, but only `36.00%` at American Samoa), with `96.36%` drop rate when `has_2x_line == 1` (`159/165`).
2. **`new` (`114 / 2,257 = 5.05%` dropped — 100% isolated, `0 / 114` in beat clusters):** Highest at **American Samoa (`9.25%`, `59/638`)**, followed by Blake Plateau (`5.86%`, `30/512`), Onslow Bay (`3.22%`, `12/373`), and Point Sur (`1.77%`, `13/734`). Unlike SADEON's stationary beat combs, `new`'s isolated `twice > 0.5` rejections in T-5592 combine **long delays** (`251.3` vs `111.4 ms`, `Cliff's delta = +0.4226`, CI `+0.283` to `+0.553`; `delay_to_2way` `0.217` vs `0.091`, `+0.4508`), **high 6 dB ambient sound density** (`sounds = 1,606` vs `873`, `in_30s = 791` vs `412`, `Cliff's delta = +0.424` to `+0.428` — matching American Samoa's high median `in_30s = 721`), **shorter tracks** (`track_span_s = 30 s` vs `120 s`, `Cliff's delta = -0.3711`, CI `-0.518` to `-0.233`), and **`2x` harmonic co-occurrence** (`44.83%` vs `4.53%`, `+40.29 pp`).

### 4.4. Actionable Design Map for `Hear` Detector and Judge Developers

1. **Decouple evaluation from filtering:** Never score two finders with a judge criterion (`twice <= 0.5`) that only one finder optimizes internally. When evaluating single-microphone outputs retrospectively, apply any post-filter (`no_beat.drop`) symmetrically to both finders before judging, and report both per-line precision and half-minute yield.
2. **Do not apply a raw `twice <= 0.5` cut to isolated long-delay whale echoes:** On deep sites with strict 4-mic truth, `twice > 0.5` still discards `7-8%` of genuine surface echoes (and `9.25%` of isolated `follow`-passing `new` lines at dense American Samoa), concentrated at `ms >= 250 ms`, high `ms / (2H/c)`, and high click density where `over(1)` is diluted in `over(2) / max(over(1), 0.05)`. Restricting beat rejection to **clustered (`>= 3` lines), stationary (`|way| ~ 0`), harmonically spaced (`has_2x_line` / `has_half_line`) episodes** captures `82%-93%` of ship/machine combs while sparing isolated deep-water whale echoes.
3. **Never transport shallow 4-mic single-microphone calibration to deep oceans:** SADEON's pooled single-mic `(TPR, FPR)` mixes `212-291 m` shelf deployments (`Youden J = 3-9 pp`) with `460-868 m` slope deployments (`Youden J = 35-44 pp`) and cannot deconvolve deep-ocean (`750-1,412 m`) precision. Advancing `Hear` precision verification requires multi-microphone 3D ground truth rather than single-microphone judge calibration.

---

## 5. Honest Boundaries and Reproducibility

- **Exploratory audit on published tables:** All source tables were public before this audit began; `plan.md` was committed prior to computing any new statistics, but this remains a methodological audit of published tables, not an independent field test.
- **Mend 4 boundary on SADEON:** Replaying `no_beat.drop` on `known_lines.csv.gz` isolates Mend 5 (`twice`-based circularity) on post-`ms >= 26` lines without re-running Mend 4 (`no_ticks`/`wide_ticks`, which requires raw audio click times and targets 50 Hz HARP ticks rather than 16 kHz AMAR recordings).
- **What cannot be settled without multi-microphone audio in the four T-5592 regions:** Because SADEON calibration fails transportability everywhere (`gate = FAIL`), this audit cannot determine the exact true precision of `new` or `old` in American Samoa, Blake Plateau, Onslow Bay, or Point Sur — it proves that T-5592's single-microphone judge cannot establish a precision advantage for `new` over `old`.

### Exact Verification Commands (Pure Python 3 Stdlib, Single-Threaded)

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMEXPR_MAX_THREADS=1 nice -n 10 python3 -I -B experiments/four-regions-judge-audit/analyze.py --no-write
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMEXPR_MAX_THREADS=1 nice -n 10 python3 -I -B experiments/four-regions-judge-audit/recount.py
```

Both scripts share zero imports; [`recount.py`](recount.py) independently verifies `420 / 420` (`100.0%`, `0` skipped, `0` mismatches) data lines in [`summary.txt`](summary.txt), and [`analyze.py`](analyze.py) `--no-write` verifies `0` byte diff (`110,023` bytes, `443` lines).

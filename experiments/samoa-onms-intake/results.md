# Blind 24-Minute Intake Pilot Results: NOAA ONMS American Samoa (`onms/audio/as01`)

2 January 2027, @antonakulov with Gemini Neon. Blind intake pilot of the previously untouched NOAA ONMS passive acoustic archive at Fagatele Bay, American Samoa (`gs://noaa-passive-bioacoustic/onms/audio/as01/`, two deployments in 2023 and 2024, 879 FLAC files, 659.36 GB, 221 UTC dates, Public Domain).

All sampling, byte-range, integrity, anti-shrimp/dolphin/vessel discrimination, IPI/echo, and verdict rules were frozen in [plan.md](plan.md) (Commit 1, SHA-256 `7f13909365402e496f81fd2ba10ee4fe76b10815092c7fef6c3cbbe68d3960b0`) before downloading a single byte of audio. Zero edits were made to [plan.md](plan.md) after Commit 1.

## Verdict: `HARDWARE_OR_UNSUITABLE`

**Not a hardware failure — a physical shallow-reef acoustic mismatch.** The `SoundTrap 600` (#6600) recorder itself delivered **0 / 24** header or waveform integrity faults across all 24 one-minute slices (69,120,000 decoded samples across 24 distinct UTC dates spanning all 9 calendar months). However, `AS01` sits on a cement block at **`22.2 m` depth inside Fagatele Bay**, where continuous tropical coral-reef snapping-shrimp (*Alpheidae*) chorusing masks **24 / 24 slices (100%)** at **722 to 1,203 high-SNR impulses per minute** (median `1,106.5 / min`, excess kurtosis `37.98` to `28,461.49`, median `270.81`) and yields **0 / 24** qualifying sperm-whale regular click trains, **0 / 24** slow-click trains, and **0 / 24** coherent IPI envelopes. Combined with the `29.60 ms` physical direct-to-surface-reflection ceiling at `22.2 m` depth and the empirically confirmed `2,450–3,750 Hz` recorder directivity dip in both deployments, `onms/audio/as01` is **unsuitable for sperm-whale click, IPI, coda, or echo studies** and should not be downloaded in bulk.

## Key Findings

| Metric | Result (24 slices, 24 UTC dates) | Frozen threshold / reference |
| --- | --- | --- |
| Archive verdict | **`HARDWARE_OR_UNSUITABLE`** | Triggered by `0` whale train dates + `24 / 24 >= 12` reef-masked slices |
| FLAC header & exact 60.000000 s decode (`2,880,000` samples) | **24 / 24 pass** (`0` failures) | 48,000 Hz, 16-bit, 1 ch, exact `10,485,760`-byte HTTP Range prefixes |
| Severe waveform/hardware integrity faults | **0 / 24** | `0` clip, `0` flatline, `0` DC, `0` tick (`n >= 10`), `0` narrowband (`>= 5` lines) |
| Median full-file duration (`STREAMINFO`) | **`21,599.018 s`** (`21,598.362–21,599.356 s`) | Continuous ~6 h chunks (contradicting 2024 JSON `DURATION=60, INTERVAL=60`) |
| `2,450–3,750 Hz` directivity-notch dip (`notch_dip_db`) | **Median `-1.49 dB`** (`23 / 24` negative) | Confirmed in both `20230317` (`-1.54 dB`, unlabeled) and `20240224` (`-1.41 dB`, labeled) |
| Reef snapping-shrimp masking (`reef_shrimp_masked`) | **24 / 24 (100%)** | `>= 120` impulses/min or elevated kurtotic HF chorus |
| High-SNR impulses in `3.75–12 kHz` (`>= +20 dB`) | **26,178 total** (median **`1,106.5 / min`**, range `722–1,203`) | `2` raw glitches, `328` low knocks, `9,919` HF shrimp/dolphin, `15,929` mid-band snaps |
| Excess kurtosis in `3.75–12 kHz` | **Median `270.81`** (range `37.98–28,461.49`) | Gaussian noise = `0.0` |
| Median `3.75–12 kHz` band level | **`-67.76 dBFS`** (`108.34 dB re 1 uPa` at `176.1 dB`) | Nocturnal chorus jumps `+6.0 to +6.6 dB` (`-63.98 dBFS` / `112.12 dB re 1 uPa`) |
| Sperm-whale regular click trains (`ICI 0.35–2.50 s`, `CV 0.015–0.25`) | **0 / 24 dates** | Tested across 3 fixed SNR tiers (`10, 15, 20`) |
| Exploratory slow-click trains (`ICI 2.50–8.00 s`) | **0 / 24 dates** | Non-verdict diagnostic |
| Coherent `2.0–9.0 ms` IPI (`ipi_consistent`) | **0 / 24 dates** | Diagnostic `top_whale_clicks` ratios `0.0056–0.0419` (all `< 0.08`) |

### 1. Hardware integrity is clean, while metadata contains three real quirks

- **Zero waveform faults:** Across 69,120,000 samples, there were `0` clipped samples (peak `-31.70` to `-7.21 dBFS`), `0` flatlines (`>= 48` identical consecutive samples), `0` narrowband tonal lines (`>= 12 dB` prominence; max prominence `1.72–5.63 dB`), and `0` hardware ticks (`n >= 10`, `CV < 0.01`; longest random periodic chain in dense reef snaps was `2–4` impulses).
- **Stable low-level DC bias:** Every slice shows a clean small positive DC offset of `+0.001207` to `+0.001212` in 2023 and `+0.001221` to `+0.001231` in 2024 (~40 LSBs, `0.12%` of full scale, well below the `1.0%` fault limit).
- **High-pass filter confirmed:** Median `11.7 Hz` (`sub20`) power is `-83.17 dBFS`, `-8.04 dB` below `50–2000 Hz` (`-75.13 dBFS`), consistent with the documented 20 Hz high-pass filter.
- **Unlabeled 2023 directivity dip:** `ONMS_AS01_20240224.json` flags `2,450–3,750 Hz` as `Compromised` due to SoundTrap 600 housing directivity (Taylor et al. 2025), whereas `ONMS_AS01_20230317.json` (published in 2024 for the same serial `#6600`) carries no such warning. Empirically, `20230317` shows the exact same spectral dip (`-1.54 dB` median, `11 / 12` slices negative) as `20240224` (`-1.41 dB` median, `12 / 12` slices negative).
- **Continuous ~6-hour files despite 2024 duty-cycle field:** `STREAMINFO` `total_samples` yields `21,598.362–21,599.356 s` (median `21,599.018 s`, i.e., ~6 h minus 1 s) in both deployments, matching continuous ~6-hour file rotation rather than the `DURATION=60, INTERVAL=60` string in the 2024 metadata JSON.

### 2. Why shallow-reef snapping shrimp defeat spectral-only click detectors

| Stratification | Slices | Median `3.75–12 kHz` (dBFS) | Median `12–24 kHz` (dBFS) | Median kurtosis | Median impulses/min | Reef-masked | Whale trains |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `onms_as01_20230317` (Mar–May 2023) | 12 | `-66.97` | `-68.66` | `270.81` | `1,096.0` | 12 / 12 | 0 |
| `onms_as01_20240224` (Feb–Jul 2024) | 12 | `-68.25` | `-70.91` | `278.14` | `1,122.0` | 12 / 12 | 0 |
| Slot 0 (UTC 01–04, local 14–17 afternoon) | 6 | `-70.55` | `-72.25` | `223.26` | `1,072.5` | 6 / 6 | 0 |
| Slot 1 (UTC 07–10, local 20–23 dusk/evening) | 6 | `-63.98` | `-66.23` | `627.08` | `1,107.0` | 6 / 6 | 0 |
| Slot 2 (UTC 13–16, local 02–05 deep night) | 6 | `-64.61` | `-66.44` | `2,163.68` | `1,142.5` | 6 / 6 | 0 |
| Slot 3 (UTC 19–22, local 08–11 morning) | 6 | `-70.63` | `-72.29` | `212.39` | `1,100.0` | 6 / 6 | 0 |

Two findings stand out for future shallow-water intake pilots:

1. **60.85% of reef snaps (`15,929 / 26,178`) pass a `3.75–12 kHz` spectral gate:** Because snapping-shrimp cavitation bubbles radiate broadband impulses across `2–20+ kHz` with mild roll-off above 12 kHz over short reef paths, spectral band ratios alone leave ~`664` mid-band snaps per minute. Only the combined rhythmic regularity guard (`n >= 8`, `ICI 0.35–2.50 s`, `CV 0.015–0.25`, `>= 75%` ICIs within `±25%` of median, amplitude coherence `<= 5.0`) and ensemble IPI check cleanly separate stochastic reef snaps (`0 / 24` false trains, `0 / 24` false IPIs) from sperm-whale click trains.
2. **Comparison with deep-water `amsam_a_01` HARP (`740 m`):** Just `34.45 km` east across Tutuila Island, the deep-slope NOAA PIFSC HARP `amsam_a_01` (`740 m` sensor / `750 m` bottom) recorded clear sperm-whale click trains and surface echoes across 28 dates in [four-regions.md](../../discoveries/four-regions.md). The stark contrast with `AS01` (`22.2 m` Fagatele Bay coral reef) illustrates why receiver depth and benthic habitat must always be audited from metadata before bulk audio acquisition.

## Per-Slice Summary

Full machine-readable per-slice output (all 50 columns per slice plus aggregates) is stored in [summary.txt](summary.txt), and all 24 pinned GCS URLs, byte ranges, sizes, MD5s, and prefix SHA-256 digests are recorded in [manifest.csv](manifest.csv).

| idx | UTC date & start | Slot | `whale_dbfs` | `high_dbfs` | `notch_dip_db` | Kurtosis | Imp/min | Mid-band snaps | Whale trains | `ipi_ratio` (diag) | Reef masked | Fault |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | `2023-03-19 01:34:45` | 0 | `-69.23` | `-71.36` | `-4.43` | `326.42` | 1,042 | 569 | 0 | `0.0085` | 1 | 0 |
| 02 | `2023-03-24 07:33:48` | 1 | `-62.57` | `-64.75` | `-1.63` | `491.66` | 1,102 | 686 | 0 | `0.0303` | 1 | 0 |
| 03 | `2023-03-29 13:32:49` | 2 | `-65.05` | `-66.55` | `-1.33` | `172.43` | 1,198 | 681 | 0 | `0.0168` | 1 | 0 |
| 04 | `2023-04-04 19:31:46` | 3 | `-70.63` | `-70.98` | `-2.49` | `223.57` | 1,110 | 578 | 0 | `0.0095` | 1 | 0 |
| 05 | `2023-04-10 01:30:46` | 0 | `-68.88` | `-71.42` | `-2.28` | `255.73` | 1,172 | 662 | 0 | `0.0160` | 1 | 0 |
| 06 | `2023-04-16 07:29:33` | 1 | `-63.71` | `-65.77` | `-1.98` | `285.90` | 1,153 | 715 | 0 | `0.0245` | 1 | 0 |
| 07 | `2023-04-22 13:28:23` | 2 | `-62.45` | `-58.97` | `-0.75` | `4,154.92` | 1,076 | 630 | 0 | `0.0057` | 1 | 0 |
| 08 | `2023-04-28 19:27:11` | 3 | `-70.05` | `-71.93` | `-1.14` | `201.20` | 1,090 | 606 | 0 | `0.0198` | 1 | 0 |
| 09 | `2023-05-04 01:26:10` | 0 | `-70.47` | `-70.77` | `+1.07` | `18,886.14` | 1,010 | 532 | 0 | `0.0202` | 1 | 0 |
| 10 | `2023-05-10 07:24:59` | 1 | `-63.51` | `-65.57` | `-1.53` | `762.49` | 1,112 | 696 | 0 | `0.0219` | 1 | 0 |
| 11 | `2023-05-17 13:23:41` | 2 | `-64.33` | `-66.32` | `-0.97` | `37.98` | 722 | 486 | 0 | `0.0140` | 1 | 0 |
| 12 | `2023-05-23 19:22:30` | 3 | `-70.63` | `-72.33` | `-1.55` | `95.24` | 1,014 | 589 | 0 | `0.0056` | 1 | 0 |
| 13 | `2024-02-27 03:57:17` | 0 | `-71.15` | `-73.08` | `-2.24` | `130.58` | 1,203 | 676 | 0 | `0.0248` | 1 | 0 |
| 14 | `2024-03-06 09:55:44` | 1 | `-64.26` | `-66.69` | `-1.59` | `6,693.66` | 1,091 | 717 | 0 | `0.0110` | 1 | 0 |
| 15 | `2024-03-16 15:53:50` | 2 | `-64.89` | `-66.77` | `-1.89` | `21,505.14` | 1,199 | 703 | 0 | `0.0068` | 1 | 0 |
| 16 | `2024-03-26 21:51:46` | 3 | `-69.86` | `-72.26` | `-1.54` | `365.50` | 1,138 | 667 | 0 | `0.0419` | 1 | 0 |
| 17 | `2024-04-08 03:49:23` | 0 | `-71.62` | `-73.09` | `-0.89` | `190.79` | 1,103 | 643 | 0 | `0.0319` | 1 | 0 |
| 18 | `2024-04-23 09:46:34` | 1 | `-66.64` | `-68.86` | `-1.35` | `112.06` | 1,200 | 789 | 0 | `0.0232` | 1 | 0 |
| 19 | `2024-05-08 16:24:17` | 2 | `-64.08` | `-60.67` | `-0.52` | `28,461.49` | 1,160 | 693 | 0 | `0.0222` | 1 | 0 |
| 20 | `2024-05-24 22:21:04` | 3 | `-71.20` | `-73.95` | `-1.46` | `672.02` | 1,119 | 731 | 0 | `0.0404` | 1 | 0 |
| 21 | `2024-06-08 04:18:22` | 0 | `-70.63` | `-73.85` | `-1.37` | `154.79` | 989 | 688 | 0 | `0.0250` | 1 | 0 |
| 22 | `2024-06-23 10:15:22` | 1 | `-65.33` | `-67.93` | `-1.56` | `3,424.84` | 1,009 | 719 | 0 | `0.0113` | 1 | 0 |
| 23 | `2024-07-06 16:12:45` | 2 | `-66.64` | `-69.56` | `-1.27` | `110.65` | 1,125 | 787 | 0 | `0.0123` | 1 | 0 |
| 24 | `2024-07-16 22:10:48` | 3 | `-71.72` | `-73.81` | `-1.17` | `147.18` | 1,041 | 686 | 0 | `0.0058` | 1 | 0 |

## Scope, Limitations, and Independent Verification

- **Scope boundary:** This pilot audited 24 one-minute slices (0.006% of the 659.36 GB archive) across 24 UTC dates and all 4 diurnal slots. It cannot rule out rare, very loud passing sperm whales outside those 24 minutes, nor does it evaluate non-sperm-whale sanctuary targets (reef fish, humpback whales in winter, or snapping-shrimp ecology, for which `SoundTrap 600` #6600 hardware is clean). It establishes decisively that the `22.2 m` Fagatele Bay site is continuously snapping-shrimp masked, lacks deep-water surface-echo geometry (`<= 29.60 ms`), carries a `2,450–3,750 Hz` directivity notch in both deployments, and does not justify bulk downloading for sperm-whale click/echo work.
- **Dependencies:**
  - Python `3.11+` standard library only (zero third-party Python packages; includes a 2-line fallback when `math.sumprod` is absent in Python 3.11; verified on Python 3.12 and Python 3.15).
  - [analyze.py](analyze.py): requires `flac` CLI (`flac -d --until=2880000`).
  - [recount.py](recount.py): requires `ffmpeg` CLI (`ffmpeg -af atrim=start_sample=0:end_sample=2880000`), shares zero code or imports with [analyze.py](analyze.py), uses combined 4th-order DF2T filtering, decimation-in-frequency radix-2 FFT, linear flatline scanning, and `bisect`-based non-maximum suppression, and verified **66 / 66 lines (100.0%, 0 skipped, 0 mismatches)** of [summary.txt](summary.txt) with symmetric NaN/inf rejection on both sides.
- **Reproduction commands** (after fetching the 24 HTTP `Range: bytes=0-10485759` prefixes listed in [manifest.csv](manifest.csv) into an external directory `$SAMOA_ONMS_CACHE_DIR` outside Git):

```sh
python3 -O -I -B experiments/samoa-onms-intake/analyze.py --self-test
python3 -O -I -B experiments/samoa-onms-intake/recount.py --self-test
python3 -O -I -B experiments/samoa-onms-intake/analyze.py --cache-dir "$SAMOA_ONMS_CACHE_DIR" --no-write
python3 -O -I -B experiments/samoa-onms-intake/recount.py --cache-dir "$SAMOA_ONMS_CACHE_DIR"
```

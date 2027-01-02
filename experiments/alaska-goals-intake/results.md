# Blind 24-minute intake pilot results: NOAA AFSC GOALS 2013 Gulf of Alaska sonobuoy archive (`ga13_gl01`)

2027-01-02, @antonakulov with Gemini Neon (Google Antigravity). Blind intake execution of the prespecified protocol frozen at commit `a82b728a80` in [plan.md](plan.md) (`0` bytes changed in `plan.md` between C1 and C2). No discovery changed and no translation progress-bar check moves.

## Executive Verdict: `LOW_YIELD_ARCHIVE` (with a 100% hardware bifurcation between `53F co-of` and DIFAR buoys)

Under the prespecified protocol across `24` blind 1-minute slices (`24` independent UTC dates `2013-06-25` through `2013-07-18`, `24` unique sonobuoys, `240.0 MiB` = `251,658,240` bytes fetched via HTTP Range `0-10485759`, pinned in [manifest.csv](manifest.csv) and scored in [summary.txt](summary.txt)), the NOAA AFSC GOALS 2013 archive (`gs://noaa-passive-bioacoustic/afsc/audio/ga13/ga13_gl01/`) receives the prespecified verdict **`LOW_YIELD_ARCHIVE`**:

1. **Prespecified hardware gates pass for the primary broadband stratum (`DEEP_53F_CO`: `0/13` hardware failures, `< 4` gate; all slices: `10/24` failures, `< 12` gate; `0/24` clock-locked ticks; `0` echo-bound violations),** so the full archive does not trigger `HARDWARE_OR_UNSUITABLE`.
2. **However, hardware inspection exposes a razor-sharp 100% split by sonobuoy model and mode:**
   - **All `13/13` `DEEP_53F_CO` (`AN/SSQ-53F`, `co-of` Calibrated Omni) slices pass `hw_integrity_ok`** with `0/13` DIFAR pilots, `0` narrowband tonal lines (`tonal_power_frac_sw = 0.0000` on all 13), and broadband `-30 dB` passband reaching `16.0-23.5 kHz` (`med_bw30 = 23.5 kHz`, `med_bw20 = 17.5 kHz`).
   - **All `11/11` non-`co-of` sonobuoys (`1/1` `DEEP_53F_DF`, `6/6` `DEEP_77C`, `4/4` `SHALLOW_77C`) are DIFAR-multiplexed (`11/11` `difar_pilot_detected`):** they carry `+29.20` to `+54.75 dB` pilot tones at exactly `7.500 kHz`, `+22.22` to `+34.74 dB` subcarriers at `15.0 kHz`, DSB-SC directional sidebands across `12-16 kHz`, and an analog omni passband cutoff at `3.0-6.0 kHz` (`10/11` fail both `narrowband_fail` and `tonal_fail`; the single passing `SHALLOW_77C` slice `SB#181` on `2013-07-18` is masked by `+20 dB` of continuous wideband VHF FM static, detailed below). Across the full 174 `Success = 1` deployments in `SonobuoyDeployments.xlsx`, `AN/SSQ-77C` (`68`) plus `53F df-of` (`4`) represent **`41.4%` of the archive (`72/174` buoys)** and are fundamentally unsuitable for `2-16 kHz` broadband sperm whale click or IPI work.
3. **Deep-water sperm whale yield falls below `USABLE_ARCHIVE` thresholds (`clean_deep_train_dates = 1 < 3`, `clean_deep_confirmed_dates = 1 < 2`):**
   - Exactly **`1/13` (`7.7%`, 95% Wilson CI `1.4%-33.3%`)** clean deep broadband dates (`2013-06-30`, `SB#38`, `3,895 m` ocean depth, `304 m` sensor depth) produced candidate sperm whale click trains (`2` `USUAL_TRAIN`s, `ICI = 0.7062 s` and `0.7427 s`, both passing `ECHO_PHYSICAL_PASS` at `28.33 ms` [`z = 24.05`] and `27.67 ms` [`z = 6.14`], well inside the `435.0 ms` physical bound).
   - **`0` `SLOW_TRAIN`s (`ICI >= 1.10 s`)** and **`0` `IPI_CONFIRMED` trains** were recovered across all 24 blind minutes (at `48 kHz`, lag quantization is `20.833 us`; the two moderate-SNR `12.8-14.6 dB` trains on `SB#38` did not reach `z_ipi >= 5.0` or split-half agreement).
   - **Negative-habitat control specificity:** `0/4` `SHALLOW_77C` Kodiak shelf slices (`131-260 m` depth) produced any `SW_CLICK` or `SW_TRAIN`.

**Operational recommendation for `whales2human`:** Do **not** bulk-download `ga13_gl01` (`87.40 GB`) for unscreened sperm whale IPI or slow-click analysis. Any future targeted use of GOALS 2013 must restrict strictly to `AN/SSQ-53F` `co-of` deployments (`~57.5%` of successful buoys) and pre-screen dates using external cruise presence logs rather than blind minute scanning.

## Prespecified Verdict Gate Accounting

| Prespecified Gate | Observed | Threshold | Outcome |
| --- | ---: | --- | --- |
| Primary broadband stratum hardware fails (`DEEP_53F_CO`) | `0 / 13` | `>= 4 / 13` fails archive | PASS |
| Overall hardware integrity fails (all 24 slices) | `10 / 24` | `>= 12 / 24` fails archive | PASS (all 10 are DIFAR `77C` / `53F df-of`) |
| File-level `CLOCK_LOCKED_TICK` flags | `0 / 24` | `>= 6 / 24` fails archive | PASS |
| Candidate trains with `ECHO_BOUND_VIOLATION` | `0 / 2` | `>= 2` fails archive | PASS |
| Clean deep (`>= 1,000 m`) dates with `SW_TRAIN` | `1 / 20` (`1 / 13` broadband) | `>= 3` for `USABLE_ARCHIVE` | BELOW THRESHOLD |
| Clean deep dates with `IPI_CONFIRMED` or `ECHO_PHYSICAL_PASS` | `1 / 20` | `>= 2` for `USABLE_ARCHIVE` | BELOW THRESHOLD |
| Shallow shelf (`< 500 m`) negative-control `SW_TRAIN` dates | `0 / 4` | specificity control | `0` false positives |
| **Final Prespecified Verdict** | **`LOW_YIELD_ARCHIVE`** | — | **Frozen C1 rule** |

## Stratum Breakdown: Hardware Integrity, Bandwidth, DIFAR Carriers, and Detections

| Stratum | N | `hw_ok` | `nb_fail` | `tonal_fail` | `difar_pilot` | Med `bw20` / `bw30` (kHz) | Med `7.5` / `15.0 kHz` prom (dB) | Med `tonal_frac` (`2-16 kHz`) | `SW_CLICK` | `SW_TRAIN` |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: |
| `DEEP_53F_CO` | 13 | `13/13` | 0 | 0 | `0/13` | `17.5 / 23.5` | `1.45 / 1.56` | `0.0000` | 25 | 2 |
| `DEEP_53F_DF` | 1 | `0/1` | 1 | 1 | `1/1` | `3.5 / 6.0` | `50.73 / 27.93` | `0.7379` | 0 | 0 |
| `DEEP_77C` | 6 | `0/6` | 6 | 6 | `6/6` | `3.0 / 3.5` | `53.20 / 31.86` | `0.8755` | 0 | 0 |
| `SHALLOW_77C` | 4 | `1/4` | 3 | 3 | `4/4` | `3.0 / 3.2` | `49.06 / 26.21` | `0.7343` | 0 | 0 |

### Time-Domain & VHF Radio-Link Findings (All 24 Slices)

- **Format & bit depth resolved:** All `24/24` FLAC `STREAMINFO` headers and decoded prefixes verify exact `48,000 Hz`, `1-channel`, **`16-bit`** signed PCM (resolving the blank `SAMPLE_BITS` field in `GA13_SB_GL01.json`), with `total_samples = 28,800,000` (`600.000 s` full recordings) and exact `2,880,000`-sample (`60.000000 s`) decoded prefixes.
- **Zero hard digital defects:** `0/24` `dc_fail` (`|dc_ppm| <= 929.2`), `0/24` `clip_fail` (`clip_exact_n` ranges from `0` to `7`, far below the `288` sample ceiling), `0/24` `dropout_fail` (`0` flatline `1 ms` blocks across all `1,440,000` 1-ms blocks scanned), and `0/24` `vhf_dropout_fail`.
- **Deployment-age check (`early` vs `mid`):** No severe VHF carrier dropout differentiated `early` (`idx=1`, 2nd `600 s` file: `med_sust_span_db = 1.12 dB`, `med_rms_dbfs = -14.06 dBFS`, `vhf_fail = 0/12`) from `mid` (`idx = M // 2`: `med_sust_span_db = 1.45 dB`, `med_rms_dbfs = -14.19 dBFS`, `vhf_fail = 0/12`).
- **Hot VHF receiver gain and FM static nuance:** Several buoys exhibit elevated continuous broadband RMS (`-9.41` to `-11.76 dBFS`) and substantial near-full-scale excursions (`clip_99 = 357-2,532` samples on slices `01, 06, 08, 09, 10, 11, 24`). Slice `01` (`2013-06-25`, `SB#8`) showed `vhf_step = 12.99 dB` and `9` sustained static bursts (`< 30` fail threshold). Most instructively, slice `24` (`2013-07-18`, `SHALLOW_77C`, `SB#181`) passed `nb_fail = 0` and `tonal_fail = 0` ONLY because continuous flat VHF FM static (`-64.64 / -64.80 / -64.22 dBFS/Hz` across `2-23.5 kHz`, `+20 dB` above clean `77C` stopband levels of `-83` to `-90 dBFS/Hz`) filled in the DIFAR stopband and diluted the `7.5/15 kHz` pilot fraction to `0.3781`; its `difar_pilot_detected = 1` flag (`+29.20 dB` at `7.500 kHz`, `+22.22 dB` at `15.0 kHz`) still unambiguously identifies it as DIFAR hardware.

### Spectral Physics of `53F co-of` vs DIFAR (`77C` and `53F df-of`)

- On clean `DEEP_53F_CO` buoys, median spectral density rolls off smoothly from `OMNI_LOW` (`-49.40` to `-59.60 dBFS/Hz`) through `SW_LOW` (`-51.46` to `-71.65`), `SW_MID` (`-58.35` to `-79.27`), `SW_HIGH` (`-61.31` to `-82.70`), and `HF` (`-62.06` to `-87.45`), consistent with broadband ambient ocean noise plus VHF link noise, with **zero** narrowband radio lines `>= 12 dB` in `1-23.5 kHz`.
- On every clean `DEEP_77C` (`6/6`), `DEEP_53F_DF` (`1/1`), and non-static `SHALLOW_77C` (`3/4`) buoy, `SW_LOW` (`2-6 kHz`) plunges `22-31 dB` below `OMNI_LOW` (`-76.31` to `-88.57 dBFS/Hz`), `SW_MID` (`6-12 kHz`) sits at `-81.96` to `-87.92 dBFS/Hz` except for the `+48.39` to `+54.75 dB` `7.500 kHz` DIFAR pilot, and `SW_HIGH` (`12-16 kHz`) rises back up by `+20` to `+25 dB` (`-58.39` to `-65.82 dBFS/Hz`) due to the multiplexed DIFAR directional cardioid sidebands centered at `15.0 kHz`. Consequently, `72-93%` of all `2-16 kHz` power on clean DIFAR buoys is telemetry carrier energy rather than underwater sperm whale acoustics.

## Candidate Sperm Whale Trains (Prespecified Module 4 & 5)

| Train ID | Date (`SB#`, Stratum) | Window (s) | `n` | Tempo | Med ICI (s) | CV / IQR (s) | Med SNR / `SW-HF` (dB) | Med Peak (kHz) / `tconc` | IPI (ms) / `z_ipi` (even / odd ms) | `IPI_CONFIRMED` | Echo `z_in` @ lag (ms) / `z_out` (bound `435 ms`) | Echo Status |
| ---: | --- | --- | ---: | --- | ---: | --- | --- | --- | --- | --- | --- | --- |
| 01 | `2013-06-30` (`SB#38`, `DEEP_53F_CO`) | `40.549-45.820` | 8 | `USUAL_TRAIN` | `0.7062` | `0.1864 / 0.1674` | `12.82 / +5.42` | `3.375 / 0.2054` | `4.9167 / 3.15` (`4.9792 / 6.2708`) | `0` | `24.05 @ 28.33` / `4.74 @ 640.33` | `ECHO_PHYSICAL_PASS` |
| 02 | `2013-06-30` (`SB#38`, `DEEP_53F_CO`) | `55.097-58.609` | 6 | `USUAL_TRAIN` | `0.7427` | `0.1558 / 0.1302` | `14.56 / +6.92` | `4.312 / 0.2767` | `3.2708 / 1.96` (`5.9167 / 3.8750`) | `0` | `6.14 @ 27.67` / `5.32 @ 493.67` | `ECHO_PHYSICAL_PASS` |

Both candidate trains on `2013-06-30` (`SB#38`, `56.2612 N, -144.5497 W`, `3,895 m` water depth, `304 m` sensor depth) share a consistent `~28 ms` secondary arrival lag (`28.33 ms`, `z = 24.05`; `27.67 ms`, `z = 6.14`) strictly inside the `435.0 ms` physical surface-echo upper bound (`2 * 304 m / 1,465 m/s` plus margin). For a `304 m` hydrophone, a `28 ms` direct-to-surface-reflection lag physically corresponds to a deep foraging whale at `~5-8 km` slant range (e.g., `z_whale ~ 500 m`, `R ~ 7.3 km`), which also naturally explains the moderate click SNRs (`12.8-14.6 dB`), low spectral centroids (`3.4-4.3 kHz`), and lack of clear multipulse IPI confirmation (`z_ipi = 1.96-3.15 < 5.0`).

## Exploratory Post-Scoring Diagnostics (Not Part of Frozen Scoring)

To check whether the prespecified `LOW_YIELD_ARCHIVE` outcome missed abundant sperm whales due to an overly strict single feature threshold, we inspected rejection reasons on the `13` `DEEP_53F_CO` slices after scoring (leaving [plan.md](plan.md) and [summary.txt](summary.txt) untouched):

1. **Unweighted `sw_over_lf_db >= +3.0 dB` over high `0.5-1.5 kHz` ocean/sonobuoy noise:** Because raw `0.5-1.5 kHz` ambient PSD on `53F co-of` sits `+5` to `+16 dB` above `2-16 kHz` PSD, moderate-SNR distant sperm whale clicks can fail `sw_over_lf_db >= +3.0 dB` while passing all five other `SW_CLICK` gates (`snr`, `sw_hf`, `peak_freq`, `local_imp`, `tonal_conc`). On `2013-06-30` (`SB#38`), `47` additional `swlf`-only events reveal that the same `~0.60-0.70 s` sperm whale train with `~24-29 ms` echo pairs actually started at `t = 32.9 s` (before Train 01 at `40.5 s`). Across the other `12` `DEEP_53F_CO` slices, only **`1` additional date** (`2013-07-10`, `SB#112`, `2,664 m` depth, where `2` clicks already passed `SW_CLICK`) showed a plausible distant click sequence among `17` `swlf`-only events (`t = 20.57..40.16 s`, `~0.75-0.82 s` intervals with a `+24 ms` echo pair); slices `01` (`SB#8`, `18` `swlf`-only) and `09` (`SB#64`, `20` `swlf`-only) showed irregular bursts (`< 0.35 s` gaps), and high-peak slices `08` (`SB#54`, `212` peaks) and `11` (`SB#75`, `534` peaks) failed `snr + swlf + loc` (broadband sea-state/VHF swell, `0` `swlf`-only events).
2. **Verdict robustness:** Even if `2013-07-10` (`SB#112`) were hypothetically counted alongside `2013-06-30` (`SB#38`), blind deep yield would still be only `2/13` clean broadband dates (`< 3` required for `USABLE_ARCHIVE`), with `0` slow-click trains and `0` IPI-confirmed trains. Thus `LOW_YIELD_ARCHIVE` is robust to `sw_over_lf` sensitivity.

## Metadata Discrepancies Resolved Against Audio

- `GA13_SB_GL01.json` leaves `SAMPLE_BITS` blank -> resolved empirically as **`16-bit`** PCM across all `24/24` slices.
- `GA13_SB_GL01.json` lists `high_freq = 28000` Hz (above `24,000 Hz` Nyquist at `48 kHz`) -> actual usable `-30 dB` bandwidth is `16.0-23.5 kHz` on `53F co-of` and only **`3.0-6.0 kHz`** on DIFAR `77C` / `53F df-of`.
- `GA13_SB_GL01.json` `CHANNEL_START = 2013-06-23T21:55:27` precedes the first archived file (`2013-06-24T21:55:20`) by 24 h; `GA13_SB_GL01_file_mapping.xlsx` lists `1,900` `.wav` entries whereas GCS holds `1,863` `.flac` + `11` `.wav` (`26` mapped files absent).

## Replay and Independent Verification

Audio slices (`24 x 10,485,760` bytes = `240.0 MiB`) are kept strictly outside Git and pinned by exact GCS URL, byte range, size, and SHA-256 in [manifest.csv](manifest.csv). Both [analyze.py](analyze.py) (uses `flac` CLI, iterative radix-2 FFT, `math.sumprod` probe basis, and zero-padded FFT autocorrelation) and [recount.py](recount.py) (zero shared imports; uses `ffmpeg`, recursive FFT, Goertzel resonator scan, and direct time-domain autocorrelation) require fail-closed SHA-256 verification before audio decoding and contain zero `assert` statements.

```sh
# 1. Synthetic unit tests for both independent implementations
OMP_NUM_THREADS=1 python3 -I -B experiments/alaska-goals-intake/analyze.py --self-test
OMP_NUM_THREADS=1 python3 -I -B experiments/alaska-goals-intake/recount.py --self-test

# 2. Recompute summary.txt without writing and verify zero diff (set WHALES_DATA_DIR to the 24 cached FLAC prefixes)
WHALES_DATA_DIR=/path/to/w2h-cache-w28-alaska OMP_NUM_THREADS=1 \
  python3 -I -B experiments/alaska-goals-intake/analyze.py --no-write \
  | diff -u experiments/alaska-goals-intake/summary.txt -

# 3. Independent end-to-end recount verifying 100% of lines (91/91, 0 skipped, 0 discrepancies)
WHALES_DATA_DIR=/path/to/w2h-cache-w28-alaska OMP_NUM_THREADS=1 \
  python3 -I -B experiments/alaska-goals-intake/recount.py
```

### Verification Status

- `analyze.py --self-test`: **PASS** (`7/7` synthetic modules verified).
- `analyze.py --no-write`: **PASS** (`0` diff against [summary.txt](summary.txt)).
- `recount.py --self-test`: **PASS** (`5/5` independent synthetic checks + tamper detection verified).
- `recount.py`: **PASS** (`91/91` lines verified, `100.0%`, `0` skipped, `0` discrepancies).
- `git diff a82b728a80..HEAD -- experiments/alaska-goals-intake/plan.md`: **`0` bytes** (frozen blind plan intact).
- Non-overlap & credit: [SOURCES.md](../../SOURCES.md) and shared ledgers are intentionally untouched pending read-only cross-audit; prior archive-audit template [mbarc-flip-array.md](../../theories/failed/mbarc-flip-array.md).

# T-4566 follow-up · Calibrating the appearance-minute turn estimate

29 December 2026 · @SeiOkami with Codex · [#4922](https://github.com/DenisSergeevitch/whales2human/pull/4922)

The [grid diagnostic](../../experiments/appearance-minute-recovery/README.md) found that at the minute boundary, [T-4566](https://github.com/DenisSergeevitch/whales2human/pull/4566)'s closing contrast recovers 1°/min from a 2°/min planted change. At the midpoint it recovers 2°/min. In both cases slopes from full minutes on either side recover 2°/min. The timestamp comes from the start of a track on the recording grid. To calibrate a possible turn after a sound, track an independently timed cue and a recipient's path at subminute resolution, and test a known change before the tracking step. Actual turn onset and response prevalence are open.

## Synthetic calibration before tracking

1 January 2027 · @Djaler with OpenAI Codex · [#5557](https://github.com/DenisSergeevitch/whales2human/pull/5557). The [finite-turn calibration](../../experiments/appearance-finite-turn/README.md) injects stipulated fitted-slowness directions before the actual 60 s rolling tracker. A clean 30 s, 2° peak at 210 s is 0.016665645° at the actual knot and 0° at minute export, despite complete matching and support; all eight clean persistent 2°/min controls pass. This partially answers the before-tracking measurement question, without testing waveform detection or real response prevalence. The next test must jointly calibrate detector and tracker before waveform detection, and verify cue timing and independently resolved recipient paths. Historical biological verdict unchanged.

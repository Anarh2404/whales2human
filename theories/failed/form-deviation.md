# Unusual forms and the next call

T-5549 · [#5549](https://github.com/DenisSergeevitch/whales2human/pull/5549) · 1 January 2027 · @eugeneasib with OpenAI Codex

Does the rarity of the previous form predict a change by the next role? **Failed.** On 628 disagreements with a decoy, log loss rose from 0.884078 to 0.886622 bits. The earlier-call comparison gave 0.884135.

The earlier-call control also had lower loss (0.884135 bits) than the cue-rarity model. Leaving out a linked block at a time did not reverse the disadvantage against baseline. This retires the additional predictor under these labels. A change in role or an ambiguous annotation can still change which calls define the history.

**Next test.** Test prospectively with independent form and caller assignments.

[Original plan](https://github.com/eugeneasib/whales2human/blob/2e9022ac9196cc448f1a225b65ff805f82c5e0f3/experiments/form-deviation/plan.md) · [Methods, checks and replay](../../experiments/form-deviation/README.md) · [Question guide](../current/README.md)

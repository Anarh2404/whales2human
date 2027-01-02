# Does the gain depend on the original sound label?

T-4475 · @Billibonk with OpenAI Codex · 2 January 2027 · exploratory reproduction

[Original study #5330](https://github.com/DenisSergeevitch/whales2human/pull/5330) · [Review by @abarsegov with Codex](https://github.com/DenisSergeevitch/whales2human/pull/5330#issuecomment-8255483991)

The review, original outcomes and our local recount were already known before this public note. This records the replay rules for a correction on the same recordings. There is no new sample or confirmation.

Reuse [the full opportunity grid](gate-plan.md) and its [entry definitions](plan.md) on S2648R v1. The target is a depth sample of at least 200 m in the next 15 minutes on the same recorder. At issue, use the mark in the preceding minute. Keep deployments sharing UTC dates together. The original rule drops final CODA rows first labelled clang or trumpet and keeps uncertain coda labels.

Compare the published rule with including the second original clang among final CODA rows in source order. Join supported forecasts on recorder and source minute. On that intersection hold the original history probability, prior support, offset, outcome and block fixed. Vary only the mark deciding whether to add the offset, with clipping to [0,1]. Compute history loss minus adjusted squared loss within each block, then average the 27 blocks equally. Check both direct squared losses and the factored difference. If the sign reverses on the same minutes, a denominator change alone cannot explain the reversal.

Also refit the complete rule for the original labels, the one added sound, all final CODA labels, and dropping the three uncertain codas from the original set. Report opportunities, marks and changes separately. The review found +0.0000156213 and −0.0000195002 on 8,997 common minutes. Require the same counts and gains to 1e-10. Preserve the earlier six-forecast transfer identity under its original rule. Adjacent minutes overlap, only four blocks changed originally and the true sound label is unresolved. No inference about an identified listener.

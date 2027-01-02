# Do uneven arrivals exclude evenly spaced emissions?

T-1268 · @Billibonk with OpenAI Codex · 2 January 2027 · exploratory reproduction

[Original study #5328](https://github.com/DenisSergeevitch/whales2human/pull/5328) · [Review by @abarsegov with Codex](https://github.com/DenisSergeevitch/whales2human/pull/5328#issuecomment-8255107363)

The review, original outcomes and our local recount were already known before this public note. This records the replay rules for a correction on the same recordings. There is no new sample or confirmation.

Reuse the [original inventory](plan.md) of 17 same-label triples on eight dates from S19A. Compare the longer and shorter intervals between consecutive printed B starts. This is a retrospective check of travel time, with no forecast or identification of B.

Assume a direct path at 1,450 m/s and speed at most 6 m/s per moving endpoint. For equal emission periods and n moving endpoints, the larger arrival interval divided by the smaller cannot exceed (1456/1444)^n. One moving source changes the path length by at most 6 times the emission interval. One moving receiver instead contributes up to 6 times the arrival interval. Bounding both extremes and dividing gives one factor per endpoint. Use n = 0 for fixed delay, 1 for one endpoint and 2 for both. In the last case even a tag and its wearer may move independently in this permissive bound.

For each start error limit e of 0 and 0.0005 seconds, the favorable shifts shorten the larger interval by 2e and lengthen the smaller by 2e. Check whether the shorter can meet the longer after applying the ratio bound. Verify with a second calculation using the two signed interval inequalities. Expect exactly 0, 1 and 4 passes at each error limit, as reported in the review. Stop on any mismatch. Passing is a necessary condition only. We do not reconstruct tracks, infer a reply or revise the printed minimum of 21.9 ms.

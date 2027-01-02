# Tables

Printed by `table.py` from `pairs.txt`. The program reads no other file. A second run writes the same bytes.

Inside is the nearest integer to the printed share times the kept count. Rank is the number of shifts at or above the real share, plus one, over the number of shifts plus one. Plan under 5% is the plan's count, shifts at or above divided by the number of shifts, strictly under 0.05. Rank under 5% applies that cut to the rank instead. A pair with no shift is in neither count.

A pair is in the mean when it is not marked one-whale, it is not too-short (on the sonar reading, not named no-such-part), the reading keeps at least 20 of the caller's buzzes, and the position is defined.

## Census

| rows | rc | buzz | tags | ge50 | dates | years | hours | hmin | hmax | pairs | components | qualifying | hunts | buzz_in | buzz_out |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 37663 | 27606 | 10057 | 44 | 41 | 33 | 7 | 701.53 | 4.12 | 31.84 | 15 | 31 | 29 | 686 | 10038 | 19 |

## Overlapping pairs

| Pair | Encounter | Shared s | Hunts | Kept buzzes | Marks |
| --- | --- | --- | --- | --- | --- |
| sw05_199a sw05_199b | sw05_199c | 49442.600 | 11, 12 | 93, 201 | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw05_199a sw05_199c | sw05_199c | 47828.200 | 12, 11 | 87, 243 | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw05_199b sw05_199c | sw05_199c | 41381.800 | 10, 9 | 173, 240 | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw17_182a sw17_182b | sw17_182a | 46334.400 | 12, 3 | 79, 88 | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw17_186a sw17_186b | sw17_186b | 43409.000 | 13, 13 | 150, 250 | clock-fault:norway-attachment,clock-fault:norway-minutes-apart |
| sw19_241a sw19_241b | sw19_241a | 75298.680 | 23, 20 | 399, 387 | clock-fault:norway-minutes-apart |
| sw19_244a sw19_245a | sw19_244a | 28004.200 | 8, 6 | 208, 80 | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_253a sw19_253b | sw19_253c | 2274.320 | 1, 1 | 35, 35 | one-whale:theories/failed/buzz-cap.md:106-108,too-short |
| sw19_254a sw19_255b | sw19_254a | 24190.080 | 8, 7 | 182, 219 | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_254a sw19_255c | sw19_254a | 21130.000 | 7, 7 | 159, 207 | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_254a sw19_255d | sw19_254a | 19374.570 | 6, 5 | 146, 190 | clock-fault:norway-minutes-apart |
| sw19_255b sw19_255c | sw19_254a | 29554.660 | 9, 9 | 246, 296 | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255b sw19_255d | sw19_254a | 58830.300 | 14, 11 | 308, 404 | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255c sw19_255d | sw19_254a | 27799.230 | 9, 7 | 275, 261 | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_259a sw19_259b | sw19_259b | 13393.150 | 4, 4 | 111, 117 | clock-fault:norway-minutes-apart |

## Encounter means

| Encounter | Main | Clock −300 s | Clock +300 s | Before the first exposure |
| --- | --- | --- | --- | --- |
| sw05_199c | -0.007150 (under) | 0.064729 (under) | -0.108253 (under) | -0.007150 (under) |
| sw17_182a | -0.042372 (under) | 0.102401 (under) | -0.129237 (under) | 0.136300 (under) |
| sw17_186b | -0.075767 (under) | -0.124099 (under) | -0.034987 (under) | -0.398046 (under) |
| sw19_241a | 0.567601 (over) | 0.538631 (over) | 0.559265 (over) | 0.754143 (over) |
| sw19_244a | 0.272544 (under) | 0.397463 (under) | 0.232807 (under) | -0.026508 (under) |
| sw19_253c | abstain | not in this summary | not in this summary | not in this summary |
| sw19_254a | -0.347530 (under) | -0.310574 (under) | -0.280889 (under) | -0.182383 (under) |
| sw19_259b | 0.839818 (over) | 0.857156 (over) | 0.669006 (over) | 0.839818 (over) |

Main. Of the 7 encounters with a mean in this reading, 5 are under 0.5, 2 are over 0.5, and 0 are equal to 0.5. Over 0.5: `sw19_241a`, `sw19_259b`.

Clock −300 s. Of the 7 encounters with a mean in this reading, 5 are under 0.5, 2 are over 0.5, and 0 are equal to 0.5. Over 0.5: `sw19_241a`, `sw19_259b`.

Clock +300 s. Of the 7 encounters with a mean in this reading, 5 are under 0.5, 2 are over 0.5, and 0 are equal to 0.5. Over 0.5: `sw19_241a`, `sw19_259b`.

Before the first exposure. Of the 7 encounters with a mean in this reading, 5 are under 0.5, 2 are over 0.5, and 0 are equal to 0.5. Over 0.5: `sw19_241a`, `sw19_259b`.

## Listener worlds, main reading

One row per listener. The clock readings use these same worlds. The sonar reading prints its own, on the shorter interval.

| Listener | Strangers | Skip W0 | Skip W1 | W0 mean | W0 minimum | W0 maximum | W1 | W1 not 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw05_199b | 38 | 1 | 0 | 0.667463 | 0.400000 | 0.956522 | 1.000000 | 0 |
| sw05_199a | 38 | 0 | 0 | 0.881632 | 0.631579 | 1.000000 | 1.000000 | 0 |
| sw05_199c | 38 | 1 | 0 | 0.442133 | 0.089431 | 1.000000 | 1.000000 | 0 |
| sw17_182b | 39 | 2 | 0 | 0.977765 | 0.652174 | 1.000000 | 1.000000 | 0 |
| sw17_182a | 39 | 0 | 0 | 0.607539 | 0.187135 | 0.836066 | 1.000000 | 0 |
| sw17_186b | 39 | 0 | 0 | 0.581787 | 0.315789 | 0.810526 | 1.000000 | 0 |
| sw17_186a | 39 | 0 | 0 | 0.756453 | 0.418750 | 0.961538 | 1.000000 | 0 |
| sw19_241b | 39 | 0 | 0 | 0.607971 | 0.304511 | 0.966102 | 1.000000 | 0 |
| sw19_241a | 39 | 0 | 0 | 0.614631 | 0.361290 | 0.982456 | 1.000000 | 0 |
| sw19_245a | 39 | 3 | 0 | 0.799718 | 0.478261 | 1.000000 | 1.000000 | 0 |
| sw19_244a | 39 | 0 | 0 | 0.499605 | 0.236686 | 0.752101 | 1.000000 | 0 |
| sw19_253b | 38 | 3 | 0 | 0.655944 | 0.325000 | 1.000000 | 1.000000 | 0 |
| sw19_253a | 38 | 9 | 0 | 0.833088 | 0.200000 | 1.000000 | 1.000000 | 0 |
| sw19_255b | 37 | 0 | 0 | 0.564398 | 0.295858 | 0.984127 | 1.000000 | 0 |
| sw19_254a | 37 | 0 | 0 | 0.651832 | 0.178571 | 0.875969 | 1.000000 | 0 |
| sw19_255c | 37 | 3 | 0 | 0.619573 | 0.263158 | 1.000000 | 1.000000 | 0 |
| sw19_255d | 37 | 0 | 0 | 0.601387 | 0.283333 | 1.000000 | 1.000000 | 0 |
| sw19_259b | 39 | 0 | 0 | 0.681848 | 0.536364 | 0.870000 | 1.000000 | 0 |
| sw19_259a | 39 | 5 | 0 | 0.659172 | 0.300000 | 1.000000 | 1.000000 | 0 |

## Ordered pairs, main reading

### sw05_199c

mean -0.007150

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw05_199a | sw05_199b | 93 | 63 | 0.677419 | 0.667463 | 0.400000 | 0.956522 | 1.000000 | 77 | 0.663455 | 0.505376 | 0.817204 | 38 | 39/78 = 0.500000 | no | no | 0.029940 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw05_199b | sw05_199a | 201 | 167 | 0.830846 | 0.881632 | 0.631579 | 1.000000 | 1.000000 | 77 | 0.881502 | 0.736318 | 0.960199 | 64 | 65/78 = 0.833333 | no | no | -0.429051 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw05_199a | sw05_199c | 87 | 47 | 0.540230 | 0.442133 | 0.089431 | 1.000000 | 1.000000 | 74 | 0.406337 | 0.206897 | 0.689655 | 12 | 13/75 = 0.173333 | no | no | 0.175842 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw05_199c | sw05_199a | 243 | 227 | 0.934156 | 0.881632 | 0.631579 | 1.000000 | 1.000000 | 74 | 0.864198 | 0.720165 | 1.000000 | 12 | 13/75 = 0.173333 | no | no | 0.443739 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw05_199b | sw05_199c | 173 | 38 | 0.219653 | 0.442133 | 0.089431 | 1.000000 | 1.000000 | 63 | 0.447472 | 0.161850 | 0.722543 | 61 | 62/64 = 0.968750 | no | no | -0.398805 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw05_199c | sw05_199b | 240 | 171 | 0.712500 | 0.667463 | 0.400000 | 0.956522 | 1.000000 | 63 | 0.617857 | 0.395833 | 0.833333 | 13 | 14/64 = 0.218750 | no | no | 0.135434 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |

### sw17_182a

mean -0.042372

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw17_182a | sw17_182b | 79 | 78 | 0.987342 | 0.977765 | 0.652174 | 1.000000 | 1.000000 | 72 | 0.972750 | 0.860759 | 1.000000 | 40 | 41/73 = 0.561644 | no | no | undefined, denominator 0.022235 | no | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |
| sw17_182b | sw17_182a | 88 | 52 | 0.590909 | 0.607539 | 0.187135 | 0.836066 | 1.000000 | 72 | 0.498895 | 0.352273 | 0.681818 | 8 | 9/73 = 0.123288 | no | no | -0.042372 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart,exposure-before-cut |

### sw17_186b

mean -0.075767

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw17_186a | sw17_186b | 150 | 82 | 0.546667 | 0.581787 | 0.315789 | 0.810526 | 1.000000 | 67 | 0.577413 | 0.446667 | 0.720000 | 45 | 46/68 = 0.676471 | no | no | -0.083978 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart |
| sw17_186b | sw17_186a | 250 | 185 | 0.740000 | 0.756453 | 0.418750 | 0.961538 | 1.000000 | 67 | 0.715403 | 0.540000 | 0.864000 | 27 | 28/68 = 0.411765 | no | no | -0.067556 | yes | clock-fault:norway-attachment,clock-fault:norway-minutes-apart |

### sw19_241a

mean 0.567601

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw19_241a | sw19_241b | 399 | 334 | 0.837093 | 0.607971 | 0.304511 | 0.966102 | 1.000000 | 120 | 0.628801 | 0.436090 | 0.867168 | 1 | 2/121 = 0.016529 | yes | yes | 0.584451 | yes | clock-fault:norway-minutes-apart |
| sw19_241b | sw19_241a | 387 | 320 | 0.826873 | 0.614631 | 0.361290 | 0.982456 | 1.000000 | 120 | 0.603208 | 0.459948 | 0.824289 | 0 | 1/121 = 0.008264 | yes | yes | 0.550752 | yes | clock-fault:norway-minutes-apart |

### sw19_244a

mean 0.272544

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw19_244a | sw19_245a | 208 | 163 | 0.783654 | 0.799718 | 0.478261 | 1.000000 | 1.000000 | 41 | 0.822115 | 0.625000 | 0.961538 | 27 | 28/42 = 0.666667 | no | no | -0.080208 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_245a | sw19_244a | 80 | 65 | 0.812500 | 0.499605 | 0.236686 | 0.752101 | 1.000000 | 41 | 0.687500 | 0.475000 | 0.912500 | 6 | 7/42 = 0.166667 | no | no | 0.625296 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |

### sw19_253c

abstain

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw19_253a | sw19_253b | 35 | 35 | 1.000000 | 0.655944 | 0.325000 | 1.000000 | 1.000000 | 0 | none | none | none | none | none | no shift | no shift | 1.000000 | no | one-whale:theories/failed/buzz-cap.md:106-108,too-short |
| sw19_253b | sw19_253a | 35 | 35 | 1.000000 | 0.833088 | 0.200000 | 1.000000 | 1.000000 | 0 | none | none | none | none | none | no shift | no shift | 1.000000 | no | one-whale:theories/failed/buzz-cap.md:106-108,too-short |

### sw19_254a

mean -0.347530

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw19_254a | sw19_255b | 182 | 58 | 0.318681 | 0.564398 | 0.295858 | 0.984127 | 1.000000 | 35 | 0.623705 | 0.252747 | 0.994505 | 30 | 31/36 = 0.861111 | no | no | -0.564086 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255b | sw19_254a | 219 | 52 | 0.237443 | 0.651832 | 0.178571 | 0.875969 | 1.000000 | 35 | 0.569602 | 0.105023 | 0.954338 | 29 | 30/36 = 0.833333 | no | no | -1.190198 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_254a | sw19_255c | 159 | 87 | 0.547170 | 0.619573 | 0.263158 | 1.000000 | 1.000000 | 30 | 0.579036 | 0.232704 | 0.918239 | 15 | 16/31 = 0.516129 | no | no | -0.190319 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255c | sw19_254a | 207 | 83 | 0.400966 | 0.651832 | 0.178571 | 0.875969 | 1.000000 | 30 | 0.573752 | 0.144928 | 0.971014 | 20 | 21/31 = 0.677419 | no | no | -0.720531 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_254a | sw19_255d | 146 | 84 | 0.575342 | 0.601387 | 0.283333 | 1.000000 | 1.000000 | 27 | 0.728057 | 0.589041 | 0.876712 | 27 | 28/28 = 1.000000 | no | no | -0.065339 | yes | clock-fault:norway-minutes-apart |
| sw19_255d | sw19_254a | 190 | 86 | 0.452632 | 0.651832 | 0.178571 | 0.875969 | 1.000000 | 27 | 0.585770 | 0.389474 | 0.763158 | 24 | 25/28 = 0.892857 | no | no | -0.572139 | yes | clock-fault:norway-minutes-apart |
| sw19_255b | sw19_255c | 246 | 91 | 0.369919 | 0.619573 | 0.263158 | 1.000000 | 1.000000 | 44 | 0.599871 | 0.174797 | 0.971545 | 38 | 39/45 = 0.866667 | no | no | -0.656246 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255c | sw19_255b | 296 | 165 | 0.557432 | 0.564398 | 0.295858 | 0.984127 | 1.000000 | 44 | 0.615018 | 0.263514 | 0.949324 | 26 | 27/45 = 0.600000 | no | no | -0.015991 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255b | sw19_255d | 308 | 214 | 0.694805 | 0.601387 | 0.283333 | 1.000000 | 1.000000 | 93 | 0.593283 | 0.386364 | 0.922078 | 21 | 22/94 = 0.234043 | no | no | 0.234357 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255d | sw19_255b | 404 | 216 | 0.534653 | 0.564398 | 0.295858 | 0.984127 | 1.000000 | 93 | 0.562866 | 0.428218 | 0.789604 | 54 | 55/94 = 0.585106 | no | no | -0.068284 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255c | sw19_255d | 275 | 174 | 0.632727 | 0.601387 | 0.283333 | 1.000000 | 1.000000 | 41 | 0.691264 | 0.545455 | 0.832727 | 30 | 31/42 = 0.738095 | no | no | 0.078623 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |
| sw19_255d | sw19_255c | 261 | 118 | 0.452107 | 0.619573 | 0.263158 | 1.000000 | 1.000000 | 41 | 0.572376 | 0.436782 | 0.689655 | 39 | 40/42 = 0.952381 | no | no | -0.440203 | yes | clock-fault:norway-minutes-apart,exposure-before-cut |

### sw19_259b

mean 0.839818

| Caller | Listener | Kept | Inside | Share | W0 mean | W0 minimum | W0 maximum | W1 | Shifts | Shift mean | Shift minimum | Shift maximum | At or above | Rank | Plan under 5% | Rank under 5% | Position | In the mean | Marks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sw19_259a | sw19_259b | 111 | 105 | 0.945946 | 0.681848 | 0.536364 | 0.870000 | 1.000000 | 17 | 0.700583 | 0.522523 | 0.873874 | 0 | 1/18 = 0.055556 | yes | no | 0.830100 | yes | clock-fault:norway-minutes-apart |
| sw19_259b | sw19_259a | 117 | 111 | 0.948718 | 0.659172 | 0.300000 | 1.000000 | 1.000000 | 17 | 0.673705 | 0.435897 | 0.846154 | 0 | 1/18 = 0.055556 | yes | no | 0.849537 | yes | clock-fault:norway-minutes-apart |

## Position in the four readings

| Encounter | Ordered pair | Main | Clock −300 s | Clock +300 s | Before the first exposure |
| --- | --- | --- | --- | --- | --- |
| sw05_199c | sw05_199a -> sw05_199b | 0.029940 | -0.024426 | 0.216878 | 0.029940 |
| sw05_199c | sw05_199b -> sw05_199a | -0.429051 | 0.075320 | -0.858607 | -0.429051 |
| sw05_199c | sw05_199a -> sw05_199c | 0.175842 | 0.155238 | 0.164838 | 0.175842 |
| sw05_199c | sw05_199c -> sw05_199a | 0.443739 | 0.549890 | 0.088574 | 0.443739 |
| sw05_199c | sw05_199b -> sw05_199c | -0.398805 | -0.398805 | -0.333986 | -0.398805 |
| sw05_199c | sw05_199c -> sw05_199b | 0.135434 | 0.031157 | 0.072784 | 0.135434 |
| sw17_182a | sw17_182a -> sw17_182b | undefined, denominator 0.022235 | undefined, denominator 0.022235 | undefined, denominator 0.022235 | undefined, denominator 0.000000 |
| sw17_182a | sw17_182b -> sw17_182a | -0.042372 | 0.102401 | -0.129237 | 0.136300 |
| sw17_186b | sw17_186a -> sw17_186b | -0.083978 | 0.065718 | -0.275268 | -0.512290 |
| sw17_186b | sw17_186b -> sw17_186a | -0.067556 | -0.313916 | 0.205293 | -0.283802 |
| sw19_241a | sw19_241a -> sw19_241b | 0.584451 | 0.605607 | 0.553280 | 0.676231 |
| sw19_241a | sw19_241b -> sw19_241a | 0.550752 | 0.471654 | 0.565250 | 0.832056 |
| sw19_244a | sw19_244a -> sw19_245a | -0.080208 | 0.331086 | -0.357310 | -0.568283 |
| sw19_244a | sw19_245a -> sw19_244a | 0.625296 | 0.463839 | 0.822925 | 0.515267 |
| sw19_253c | sw19_253a -> sw19_253b | 1.000000 | 1.000000 | 1.000000 | no such part |
| sw19_253c | sw19_253b -> sw19_253a | 1.000000 | 1.000000 | 1.000000 | no such part |
| sw19_254a | sw19_254a -> sw19_255b | -0.564086 | -0.315499 | -0.568084 | no such part |
| sw19_254a | sw19_255b -> sw19_254a | -1.190198 | -1.439383 | -0.613140 | no such part |
| sw19_254a | sw19_254a -> sw19_255c | -0.190319 | -0.583913 | 0.363773 | no such part |
| sw19_254a | sw19_255c -> sw19_254a | -0.720531 | -0.096145 | -1.220040 | no such part |
| sw19_254a | sw19_254a -> sw19_255d | -0.065339 | 0.057133 | -0.031948 | no such part |
| sw19_254a | sw19_255d -> sw19_254a | -0.572139 | -0.587255 | -0.412800 | no such part |
| sw19_254a | sw19_255b -> sw19_255c | -0.656246 | -0.076785 | -1.113627 | -0.658908 |
| sw19_254a | sw19_255c -> sw19_255b | -0.015991 | -0.504333 | 0.475050 | -0.138204 |
| sw19_254a | sw19_255b -> sw19_255d | 0.234357 | 0.241556 | 0.155802 | 0.234357 |
| sw19_254a | sw19_255d -> sw19_255b | -0.068284 | -0.073967 | -0.173472 | -0.068284 |
| sw19_254a | sw19_255c -> sw19_255d | 0.078623 | -0.049093 | 0.258377 | -0.024825 |
| sw19_254a | sw19_255d -> sw19_255c | -0.440203 | -0.299204 | -0.490560 | -0.438432 |
| sw19_259b | sw19_259a -> sw19_259b | 0.830100 | 0.971683 | 0.644171 | 0.830100 |
| sw19_259b | sw19_259b -> sw19_259a | 0.849537 | 0.742629 | 0.693840 | 0.849537 |

## Summaries

| Reading | Encounters kept | Median | Reading the rule gives |
| --- | --- | --- | --- |
| Main | 7 | -0.007150 | Nearer the clock world |
| Clock −300 s | 7 | 0.102401 | Nearer the clock world |
| Clock +300 s | 7 | -0.034987 | Nearer the clock world |
| Before the first exposure | 7 | -0.007150 | Nearer the clock world |

## Leave-one-out medians

| Reading | Encounter left out | Median of the rest |
| --- | --- | --- |
| Main | sw05_199c | 0.115086 |
| Main | sw17_182a | 0.132697 |
| Main | sw17_186b | 0.132697 |
| Main | sw19_241a | -0.024761 |
| Main | sw19_244a | -0.024761 |
| Main | sw19_254a | 0.132697 |
| Main | sw19_259b | -0.024761 |
| Clock −300 s | sw05_199c | 0.249932 |
| Clock −300 s | sw17_182a | 0.231096 |
| Clock −300 s | sw17_186b | 0.249932 |
| Clock −300 s | sw19_241a | 0.083565 |
| Clock −300 s | sw19_244a | 0.083565 |
| Clock −300 s | sw19_254a | 0.249932 |
| Clock −300 s | sw19_259b | 0.083565 |
| Clock +300 s | sw05_199c | 0.098910 |
| Clock +300 s | sw17_182a | 0.098910 |
| Clock +300 s | sw17_186b | 0.062277 |
| Clock +300 s | sw19_241a | -0.071620 |
| Clock +300 s | sw19_244a | -0.071620 |
| Clock +300 s | sw19_254a | 0.098910 |
| Clock +300 s | sw19_259b | -0.071620 |
| Before the first exposure | sw05_199c | 0.054896 |
| Before the first exposure | sw17_182a | -0.016829 |
| Before the first exposure | sw17_186b | 0.064575 |
| Before the first exposure | sw19_241a | -0.016829 |
| Before the first exposure | sw19_244a | 0.064575 |
| Before the first exposure | sw19_254a | 0.064575 |
| Before the first exposure | sw19_259b | -0.016829 |

## Counts beside the summary

| Reading | Above the W0 maximum | Pairs | Shifts under 5% by the plan | Pairs |
| --- | --- | --- | --- | --- |
| Main | 2 | sw19_245a->sw19_244a, sw19_259a->sw19_259b | 4 | sw19_241a->sw19_241b, sw19_241b->sw19_241a, sw19_259a->sw19_259b, sw19_259b->sw19_259a |
| Clock −300 s | 1 | sw19_259a->sw19_259b | 5 | sw17_182b->sw17_182a, sw19_241a->sw19_241b, sw19_241b->sw19_241a, sw19_259a->sw19_259b, sw19_259b->sw19_259a |
| Clock +300 s | 2 | sw19_245a->sw19_244a, sw19_259a->sw19_259b | 4 | sw19_241a->sw19_241b, sw19_241b->sw19_241a, sw19_245a->sw19_244a, sw19_259b->sw19_259a |
| Before the first exposure | 2 | sw19_241a->sw19_241b, sw19_259a->sw19_259b | 3 | sw19_241b->sw19_241a, sw19_259a->sw19_259b, sw19_259b->sw19_259a |

## Positions below 0, main reading

16 ordered pairs have a negative position.

| Ordered pair | Position | In the mean |
| --- | --- | --- |
| sw05_199b -> sw05_199a | -0.429051 | yes |
| sw05_199b -> sw05_199c | -0.398805 | yes |
| sw17_182b -> sw17_182a | -0.042372 | yes |
| sw17_186a -> sw17_186b | -0.083978 | yes |
| sw17_186b -> sw17_186a | -0.067556 | yes |
| sw19_244a -> sw19_245a | -0.080208 | yes |
| sw19_254a -> sw19_255b | -0.564086 | yes |
| sw19_255b -> sw19_254a | -1.190198 | yes |
| sw19_254a -> sw19_255c | -0.190319 | yes |
| sw19_255c -> sw19_254a | -0.720531 | yes |
| sw19_254a -> sw19_255d | -0.065339 | yes |
| sw19_255d -> sw19_254a | -0.572139 | yes |
| sw19_255b -> sw19_255c | -0.656246 | yes |
| sw19_255c -> sw19_255b | -0.015991 | yes |
| sw19_255d -> sw19_255b | -0.068284 | yes |
| sw19_255d -> sw19_255c | -0.440203 | yes |

## Ordered pairs that change side of 0.5

A change is counted only when both readings give a defined position and the two positions sit on different sides of 0.5. No such part, and an undefined position, are not a change.

Clock −300 s: 3 ordered pairs change side of 0.5 from the main reading.

| Ordered pair | Main | Clock −300 s |
| --- | --- | --- |
| sw05_199c -> sw05_199a | under 0.443739 | over 0.549890 |
| sw19_241b -> sw19_241a | over 0.550752 | under 0.471654 |
| sw19_245a -> sw19_244a | over 0.625296 | under 0.463839 |

Clock +300 s: 0 ordered pairs change side of 0.5 from the main reading.

Before the first exposure: 0 ordered pairs change side of 0.5 from the main reading.

## Sonar prefix

| Pair | Shared s before the cut | Cut binds | What was printed |
| --- | --- | --- | --- |
| sw05_199a sw05_199b | 49442.600 | False | prefix |
| sw05_199a sw05_199c | 47828.200 | False | prefix |
| sw05_199b sw05_199c | 41381.800 | False | prefix |
| sw17_182a sw17_182b | 27363.800 | True | prefix |
| sw17_186a sw17_186b | 16134.600 | True | prefix |
| sw19_241a sw19_241b | 25127.260 | True | prefix |
| sw19_244a sw19_245a | 12762.500 | True | prefix |
| sw19_253a sw19_253b | no such part |  |  |
| sw19_254a sw19_255b | no such part |  |  |
| sw19_254a sw19_255c | no such part |  |  |
| sw19_254a sw19_255d | no such part |  |  |
| sw19_255b sw19_255c | 26473.190 | True | prefix |
| sw19_255b sw19_255d | 58830.300 | False | prefix |
| sw19_255c sw19_255d | 24717.760 | True | prefix |
| sw19_259a sw19_259b | 13393.150 | False | prefix |

## Predictions

The first column names the encounter and gives the plan's call for it from the plan's table; the last row is the plan's sentence. Right means the printed file matches that call. Wrong means it falls on the other side, a called abstention has a kept pair, the printed reading is not the one named, or the pairs above the W0 maximum are not the two named pairs. Cannot be told means the mean is 0.5, or a called side has no mean.

| Plan's call | Verdict | Numbers |
| --- | --- | --- |
| `sw05_199c`: under 0.5 | right | mean -0.007150 is under 0.5 |
| `sw17_182a`: under 0.5 | right | mean -0.042372 is under 0.5 |
| `sw17_186b`: under 0.5 | right | mean -0.075767 is under 0.5 |
| `sw19_241a`: over 0.5 | right | mean 0.567601 is over 0.5 |
| `sw19_244a`: under 0.5 | right | mean 0.272544 is under 0.5 |
| `sw19_253c`: abstain | right | abstain |
| `sw19_254a`: under 0.5 | right | mean -0.347530 is under 0.5 |
| `sw19_259b`: under 0.5 | wrong | mean 0.839818 is over 0.5 |
| nearer the clock world | right | printed reading "Nearer the clock world" |
| Above the whole W0 range: the two ordered pairs `sw19_241a -> sw19_241b` and `sw19_241b -> sw19_241a` only. | wrong | printed above the maximum: sw19_245a->sw19_244a, sw19_259a->sw19_259b; sw19_241a -> sw19_241b share 0.837093, W0 maximum 0.966102, not above; sw19_241b -> sw19_241a share 0.826873, W0 maximum 0.982456, not above; not named, and above: sw19_245a->sw19_244a, sw19_259a->sw19_259b |

## T-5655

Printed as in `pairs.txt`.

```
T-5655 Rf, nominal p <= .05, a planted silence, of 1000 made-up studies
one cue in ten, 7 encounters: W0 141, W1 291
one cue in five, 7 encounters: W0 384, W1 683
one cue in five, 10 encounters: W0 479, W1 830
one cue in two, 7 encounters: W0 839, W1 994
the bar on that page was 800 of 1000
encounters_with_a_kept_pair=7
this count is a size T-5655 ran: 7
```

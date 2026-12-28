# Plan: are sperm whales heard more often off Monterey in the spring and summer after El Niño?

28 December 2026, @lemonleks. This plan is public before a day after 2022 was counted with this detector.

[Oestreich and others 2024](https://doi.org/10.1186/s40462-024-00500-x) heard sperm whales off Monterey most often in 2016, after the strong El Niño of the winter before and in a marine heatwave, and see in it that these whales can answer to a changed ocean. That is one year, and its days were made [with other settings than all others](../monterey-2016/plan.md). We are counting them again and do not know the result yet.

**El Niño came again. It peaked in December 2023,** at 2.0 °C in NOAA's Oceanic Niño Index, after 2.6 °C in December 2015. The hydrophone went on, its sound is open, and we found no count of sperm whales for these years. So we can ask whether they were heard more often in the spring and summer of 2024.

## The comparison

**February to July 2024 less February to July 2023,** the same dates of the calendar. We take these months because in the published days of 2016 whales were heard more often than usual from February to November, and the second hydrophone was taken out on 7 August 2024.

- **The same hydrophone** in both years, the one of June 2017 to August 2024, and the same detector
- **The front does not differ.** The line of 18 °C in the open Pacific, with which the paper compares the whales, lay equally far north in both, on average within 0.01 degrees (in 2024 0.8 to 1 degree further south in February and April, 0.9 further north in May). So a difference would not be explained by it
- 2023 is no usual year either. It came after three years of La Niña

**A day has whales** by the authors' own detector and rule: a row of six equal distances between finds, `presence.R`, with the settings of their Table S3. Our copy of the detector is checked in [T-4598](https://github.com/DenisSergeevitch/whales2human/pull/4598) and [on whole days](../monterey-2016/plan.md).

**A date counts** only if both years have 23 hours of sound or more on it. A stretch of two seconds has sound if its noise level is not zero. There are at most 177 such dates, [listed here](dates.txt). The hours of each day go public before the whales are counted.

## The rule

- **The rise came,** if 2024 has whales on at least 16 points more of the dates, and more than 2023 in at least four of the six months
- **The rise did not come** otherwise
- **No answer** with fewer than 150 pairs of dates, or fewer than 20 in one month

**What the line is worth,** worked out from the authors' days of 2018 to 2022, without a strong El Niño. We mixed the differences between neighbouring years month by month, in both directions, 235,904 mixtures (`python3 days.py power IN`):

| If the true rise is | The line is passed in |
| --- | ---: |
| 0 points | 1.9% |
| 10 points | 22.5% |
| 20 points | 68.5% |
| 30 points | 96.4% |

As a whole the neighbouring years differ by +6, −13, −11 and −7 points. In the published days 2016 is 21 points above the other years in these six months.

## What each answer lets us say

- **The rise came:** after this El Niño sperm whales were heard clearly more often off Monterey than a year before, as was said of 2016. It is one event. Why, it does not tell
- **The rise did not come:** a rise like that of 2016 is not seen again. A rise of 10 points would be missed in most cases, one of 20 in a third. It does not say that El Niño does nothing
- In neither case do we count whales. A day has whales or not, and how far away one can hear them changes with the noise

## The second test, already fixed

**February to July 2027 less February to July 2026,** by the same rule. A strong El Niño is under way now, 2.7 °C in September to November 2026. This test is written down before its months have begun. We count on 5 August 2027 or later, if the hydrophone still records.

## Told beside it, not decisive

All days from 1 January 2023 to 1 December 2026 as a table for others: hours of sound, noise, finds, days with whales. The hydrophone was out from 7 August 2024 to 9 April 2025, and the 13 files of that time have no sound of the sea. From April 2025 on another instrument listens, so later years are not compared with earlier ones by this rule.

## What we have seen of these days

The minutes of [T-2734](../../theories/failed/killer-whales-monterey.md) by another detector hold sperm whales of all these days. Nobody of us has looked at them by month or year. From that page we know of whales on 7 June 2023 and on three dates of June and July 2026, and April 2026 was open while that detector was made. The noise, and how often a whale laid into the sound was found, we have seen for all days. GPT-6.3 Astra, which reviews this work, proposed the comparison and the line from the dates of the files, the front and the years up to 2022.

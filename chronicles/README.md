# Arena chronicles

Current repository results end at **2026-10-23 close**, under the repaired daily-bar research policy. The five full-season series have **75 NAV observations: one July 3 anchor and 74 return sessions**. Each pool has **7 contestants × 28 animals = 196 participant paths**: 168 for A–F over the full season and 28 for G over its separate observation window.

The latest weekly return window is **October 16 close → October 23 close**, covering the **five sessions of October 19–23**, with a decision on October 16 and execution on October 19. G is A's retrained branch, anchored at October 9 close with first execution on October 12; its **10-session** since-fork window is shown alongside the **5-session** weekly comparison. Every A/G comparison uses the same animal and dates.

## Latest dispatches: October 23

| Testbed | Article | Weekly A–F leader | Weekly return | Cumulative A–F leader | Cumulative return |
| :--- | :--- | :--- | ---: | :--- | ---: |
| csirun300 | [Episode 16 — A Split Week, a Second Branch Test](en/episode_16_weekly_review.md) | C Eagle-5-1 | +2.99% | B Eagle-5-1 | +18.12% |
| CSI 300 | [Rabbit for the Week, Eagle Overall](en/season_csi300_20261023.md) | A Rabbit-2 | +1.94% | B Eagle-5-1 | +17.09% |
| CSI 500 | [A Positive Index, a Negative Passive Portfolio](en/season_csi500_20261023.md) | D Meerkat-80 | +4.66% | B Rabbit-1 | +6.00% |
| CSI 800 | [A Delayed Winner, Two Different Clocks](en/season_csi800_20261023.md) | E Sloth-4 | +5.90% | B Rabbit-2 | +11.93% |
| CSI 1000 | [An 11.34% Week Is Not the Season Crown](en/season_csi1000_20261023.md) | F Eagle-5-1 | +11.34% | B Eagle-5-1 | +8.93% |

These weekly winners come from the 168 full-season paths in each pool. G's complete 28-animal comparisons appear separately in each article, for both the week and the period since the fork. Use the dashboard's Compare page to inspect a shared period; original A–F history remains available in full.

## Report archives and interpretation

[English article index](en/README.md) contains every weekly episode, dated pool dispatch and monthly report. Chinese manuscripts are maintained locally in the ignored Chinese chronicles directory. English sources are mirrored in the website and compiled into the same evaluation bundle as the results.

The July–August baseline has **41 NAV observations / 40 return sessions**. M3 uses August 28 close through September 30; its October 8–9 appendix is separate. [Episode 13](en/episode_13_the_three_day_trial.md) covers September 28–30, [Episode 14](en/episode_14_the_two_day_return.md) covers October 8–9, and [Episode 15](en/episode_15_weekly_review.md) covers October 12–16. September 28 had a rebalance; October 8–9 only valued the carried holdings, with zero new trades. Earlier report dates and their return windows remain unchanged.

Each pool contains ten random TopK/DropN specifications with **100,000 paths per specification**, plus one deterministic passive reference with p N/A. Across five pools this is **5,000,000 random paths plus five references**. The original **840-comparison cumulative A–F family** remains unchanged; G receives no inherited p value. At October 23, **282/840** raw cumulative p values and **89/840** Bonferroni-adjusted p values are below 0.05. These are cumulative tests from July 3, not tests of the weekly winners. Repeated cutoff reviews remain descriptive monitoring, and historical reconstruction does not establish a pre-market commitment.

See the [current repository snapshot](../README.md#current-repository-snapshot), [execution and statistical contract](../docs/EVALUATION_V2.md), [participant and common-window rules](../docs/PARTICIPANT_LIFECYCLE.md), and [weekly operations SOP](../docs/SEASON_ROLLFORWARD_SOP.md).

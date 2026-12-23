# Arena Chronicles

Results now cover **2026-07-03 through 2026-12-18**. Each pool has **115 NAV observations / 114 return sessions** for the nine full-season contestants, **51 / 50** for G from October 9, and **36 / 35** for H from October 30. The **308 participant paths** per pool include 252 full-season paths and 56 observation paths. I, J and K are fusion models trained in June 2026. They joined through retrospective replay from the July 3 anchor at NAV **1.0000**.

## Latest dispatches · December 18

Weekly returns use the December 11 close as the anchor and the December 18 close as the cutoff. The December 11 decision was executed at the December 14 open. Five trading sessions contribute to the week.

| Testbed | Article | Full-season weekly leader | Weekly return | Full-season cumulative leader | Cumulative return |
| --- | --- | --- | --- | --- | --- |
| csirun300 subset (246 stocks) | [December 18 review](en/episode_24_weekly_review.md) | CONTESTANT_A_eagle-5-1 | +2.07% | CONTESTANT_B_eagle-5-1 | +25.36% |
| CSI 300 full universe (300 stocks) | [December 18 review](en/season_csi300_20261218.md) | CONTESTANT_A_eagle-5-1 | +2.29% | CONTESTANT_B_rabbit-1 | +30.42% |
| CSI 500 | [December 18 review](en/season_csi500_20261218.md) | CONTESTANT_I_meerkat-90 | +2.24% | CONTESTANT_B_eagle-5-1 | +31.98% |
| CSI 800 | [December 18 review](en/season_csi800_20261218.md) | CONTESTANT_C_meerkat-80 | +2.83% | CONTESTANT_B_rabbit-2 | +21.86% |
| CSI 1000 | [December 18 review](en/season_csi1000_20261218.md) | CONTESTANT_E_meerkat-50 | +3.45% | CONTESTANT_B_eagle-5-1 | +11.99% |

Across the five pools, **587/1,260** full-season paths gained on the week. Daily gainers numbered **1,096/1,260** on December 14 and **283/1,260** on December 18. CSI 1000 had just **3/252** daily gainers on Friday.

Each article shows all 28 animals for G and H over the reporting week and their respective entry windows.

## Archives and interpretation

The [English article index](en/README.md) lists weekly episodes, dated pool reports and monthly baselines. Chinese manuscripts remain local in the ignored Chinese chronicles directory. English sources and web mirrors are synchronized.

The July–August baseline has 41 NAV observations / 40 return sessions. M3 uses August 28 through September 30, with October 8–9 in a separate appendix. [Episode 13](en/episode_13_the_three_day_trial.md) covers September 28–30; [Episode 14](en/episode_14_the_two_day_return.md) covers October 8–9; [Episode 17](en/episode_17_weekly_review.md) covers October 26–30. September 28 had a rebalance; October 8–9 only valued carried holdings. Historical bodies and reporting windows are preserved.

The five pools contain **5,000,000 random paths plus five deterministic references**. At the December 18 close, **626/1,260** raw cumulative p values and **226/1,260** Bonferroni-adjusted p values are below 0.05. The current tests use returns from July 3 and provide descriptive comparisons under the matched controls.

See the [repository snapshot](../README.md#current-repository-snapshot), [evaluation contract](../docs/EVALUATION_V2.md), [participant rules](../docs/PARTICIPANT_LIFECYCLE.md) and [weekly SOP](../docs/SEASON_ROLLFORWARD_SOP.md).

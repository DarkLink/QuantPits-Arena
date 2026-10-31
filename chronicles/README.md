# Arena chronicles

Current results end at **2026-10-30 close**. A–F have **80 NAV observations / 79 return sessions** from the July 3 anchor. G, A's retrained branch, has **16 observations / 15 return sessions** from October 9. Each of the five pools contains **196 participant paths**: 168 full-season A–F paths and 28 separately reported G paths.

## Latest dispatches: October 30

The week uses **October 23 close → October 30 close**, with **five return sessions, October 26–30**. Decision: October 23; execution: October 26. Weekly and cumulative rankings below cover A–F; G is compared separately over both the week and the period since its fork.

| Testbed | Article | A–F weekly leader | Weekly return | A–F cumulative leader | Cumulative return |
| :--- | :--- | :--- | ---: | :--- | ---: |
| csirun300 subset (246 stocks) | [October 30 review](en/episode_17_weekly_review.md) | CONTESTANT_B_meerkat-10 | +4.32% | CONTESTANT_B_eagle-5-1 | +17.01% |
| CSI 300 full universe (300 stocks) | [October 30 review](en/season_csi300_20261030.md) | CONTESTANT_B_meerkat-20 | +4.15% | CONTESTANT_B_rabbit-1 | +15.24% |
| CSI 500 | [October 30 review](en/season_csi500_20261030.md) | CONTESTANT_B_snail-4 | +2.69% | CONTESTANT_B_rabbit-2 | +2.62% |
| CSI 800 | [October 30 review](en/season_csi800_20261030.md) | CONTESTANT_B_snail-4 | +2.89% | CONTESTANT_B_eagle-66-9 | +8.44% |
| CSI 1000 | [October 30 review](en/season_csi1000_20261030.md) | CONTESTANT_B_sloth-3 | +1.35% | CONTESTANT_B_sloth-2 | +6.16% |

Every current article includes all 28 animals for the observation participant, over October 23–30 and October 9–30. Original participants retain their earlier history. Shared-window comparisons do not inherit the full-season random-control p values.

## Archives and interpretation

The [English article index](en/README.md) contains all weekly episodes, dated pool reports and monthly baselines. Chinese manuscripts are maintained locally in the ignored Chinese chronicles directory. English sources and web mirrors are synchronized.

The July–August baseline has 41 NAV observations / 40 return sessions. M3 uses August 28 close through September 30, with October 8–9 in a separate appendix. [Episode 13](en/episode_13_the_three_day_trial.md) covers September 28–30, [Episode 14](en/episode_14_the_two_day_return.md) covers October 8–9, [Episode 15](en/episode_15_weekly_review.md) covers October 12–16, and [Episode 16](en/episode_16_weekly_review.md) covers October 19–23. September 28 had a rebalance; October 8–9 only valued carried holdings and had zero new trades. Earlier report bodies and windows are preserved.

The five pools contain **5,000,000 random paths plus five deterministic references**: ten TopK/DropN specifications × 100,000 random paths per pool; deterministic p is N/A. The original full-season family remains **840 comparisons**. At October 30, **302/840** raw cumulative p values and **118/840** Bonferroni-adjusted p values are below 0.05. They test returns from July 3, not weekly winners; repeated cutoff monitoring and hidden research selection are not jointly resolved by this correction. Historical reconstruction does not establish a pre-market commitment.

See the [repository snapshot](../README.md#current-repository-snapshot), [evaluation contract](../docs/EVALUATION_V2.md), [participant and common-window rules](../docs/PARTICIPANT_LIFECYCLE.md) and [weekly SOP](../docs/SEASON_ROLLFORWARD_SOP.md).

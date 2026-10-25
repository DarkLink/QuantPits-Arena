# Episode 16 — A Split Week, a Second Branch Test

> **Reporting anchor:** October 16 close. **Return sessions:** October 19–23 (5 sessions; 6 NAV observations). **Decision / execution:** October 16 / October 19. **Cutoff:** October 23 close.

This update continues the repaired daily-bar research engine with frozen inputs and preserves earlier NAV, trades and signal history. Reconstructed history remains retrospective; a completed replay or report does not establish orders committed before the historical execution date. Returns use NAV ratios; differences in returns are percentage points (pp). A–F have 74 full-season return sessions. G has 10 return sessions from its separate October 9 anchor; its comparisons appear below.

## ⚡ TL;DR

- October 16 close → October 23 close: 5 return sessions, 6 NAV observations; 1 scheduled rebalance on October 19.
- csirun300 weekly leader C Eagle-5-1: +2.9898%, ending NAV 1.112629.
- Cumulative leader B Eagle-5-1: +18.1237%, NAV 1.181237; this week -0.4382%.
- Only 18/168 full-season A–F paths gained this week; the median was -1.3795%.
- Index split: CSI 300 -1.5652%, CSI 500 +0.6156%, CSI 800 -0.9896%, CSI 1000 +0.7873%.
- Local Taotie -0.8215%, Ghost -0.9657%; both retain costs and round lots.
- Cumulative leader raw p=0.000649994, Bonferroni p=0.545995; local cumulative tests: 67/168 raw p<0.05 and 27/168 Bonferroni p<0.05.
- Robot G−A: -0.2521 pp this week (5 sessions), +1.0736 pp since the fork (10 sessions).

## The index takes one road; the animals take several

The CSI 300 index lost 1.5652% this week. Only 18 of the 168 full-season csirun300 paths finished positive, and the median path lost 1.3795%. The weekly crown went to CONTESTANT_C_eagle-5-1 at +2.9898%, followed by CONTESTANT_F_eagle-5-1 at +2.8610%. The same animal also produced a -2.4120% week for A. That 5.4018 pp spread across contestants is a reason to retain the full distribution, rather than turn a concentrated winner into a universal rule.

CONTESTANT_B_eagle-5-1 kept the cumulative lead at NAV 1.181237, despite losing 0.4382% during the week. Its raw cumulative p is 0.000649994, but its Bonferroni-adjusted p is 0.545995. The largest cumulative return and the strongest matched-null evidence are different rankings. The five-pool family has 282/840 raw p values below 0.05 and 89/840 Bonferroni-adjusted p values below 0.05 at this cutoff; neither count tests the weekly podium.

The broader setting also split: CSI 500 gained 0.6156%, CSI 800 lost 0.9896%, and CSI 1000 gained 0.7873%. CSI 1000 exceeded CSI 300 by 2.3526 pp. This describes index returns; it does not identify a size factor, industry rotation or the cause of any contestant result.

| pool | index_weekly | Taotie_weekly | A–F positive | A–F weekly leader | weekly_return |
| --- | --- | --- | --- | --- | --- |
| csirun300 | -1.5652% | -0.8215% | 18/168 | CONTESTANT_C_eagle-5-1 | +2.9898% |
| CSI 300 | -1.5652% | -0.6022% | 33/168 | CONTESTANT_A_rabbit-2 | +1.9428% |
| CSI 500 | +0.6156% | -0.3693% | 101/168 | CONTESTANT_D_meerkat-80 | +4.6642% |
| CSI 800 | -0.9896% | -0.2382% | 70/168 | CONTESTANT_E_sloth-4 | +5.8958% |
| CSI 1000 | +0.7873% | -0.1809% | 101/168 | CONTESTANT_F_eagle-5-1 | +11.3447% |

The two CSI 300 environments share a market index but have distinct executable references. Weekly winners above are selected from the 168 full-season A–F paths in each pool; G appears in the common-window comparison below.

## Period and cumulative standings

Returns and drawdowns are in %, and NAV is normalized. Both p columns test cumulative returns since July 3, even in the weekly-sorted table; they are not weekly tests. A–F have separate weekly and cumulative rankings; G is compared below.

Top ten for the reporting segment:

| path | weekly_return_% | full_season_return_% | NAV | weekly_MDD_% | cumulative_raw_p | cumulative_Bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_C_eagle-5-1 | 2.9898 | 11.2629 | 1.1126 | 1.4468 | 0.00809992 | 1 |
| CONTESTANT_F_eagle-5-1 | 2.8610 | 6.9953 | 1.0700 | 0.5489 | 0.0305097 | 1 |
| CONTESTANT_A_rabbit-2 | 1.3690 | 13.1065 | 1.1311 | 2.1412 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_C_eagle-11-2 | 1.2348 | 8.6371 | 1.0864 | 1.1978 | 0.00098999 | 0.831592 |
| CONTESTANT_C_meerkat-70 | 1.2148 | -13.4269 | 0.8657 | 2.2913 | 0.99008 | 1 |
| CONTESTANT_B_meerkat-80 | 1.1978 | -9.7215 | 0.9028 | 2.3441 | 0.885181 | 1 |
| CONTESTANT_A_rabbit-1 | 0.9343 | 15.3531 | 1.1535 | 1.9435 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_C_rabbit-2 | 0.9257 | 8.2086 | 1.0821 | 1.8839 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_C_meerkat-90 | 0.7816 | -14.0111 | 0.8599 | 2.7707 | 0.9941 | 1 |
| CONTESTANT_B_meerkat-70 | 0.7778 | -5.9114 | 0.9409 | 2.3350 | 0.512145 | 1 |

Top ten cumulatively through this cutoff:

| path | weekly_return_% | full_season_return_% | NAV | weekly_MDD_% | cumulative_raw_p | cumulative_Bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | -0.4382 | 18.1237 | 1.1812 | 1.6256 | 0.000649994 | 0.545995 |
| CONTESTANT_A_rabbit-1 | 0.9343 | 15.3531 | 1.1535 | 1.9435 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-1 | -0.9121 | 14.3759 | 1.1438 | 2.0631 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_A_rabbit-2 | 1.3690 | 13.1065 | 1.1311 | 2.1412 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-1 | -1.5969 | 13.0708 | 1.1307 | 3.1067 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-44-6 | -1.5256 | 12.3290 | 1.1233 | 2.2068 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-2 | -0.9726 | 12.3211 | 1.1232 | 2.0630 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_C_eagle-5-1 | 2.9898 | 11.2629 | 1.1126 | 1.4468 | 0.00809992 | 1 |
| CONTESTANT_B_eagle-11-2 | -0.6898 | 10.8631 | 1.1086 | 1.5162 | 0.000269997 | 0.226798 |
| CONTESTANT_B_robot | -1.3814 | 10.8199 | 1.1082 | 2.2507 | 9.9999e-06 | 0.00839992 |

Bottom five for the segment:

| path | weekly_return_% | full_season_return_% | NAV | weekly_MDD_% | cumulative_raw_p | cumulative_Bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_snail-3 | -2.5496 | -7.7073 | 0.9229 | 3.7323 | 0.719143 | 1 |
| CONTESTANT_D_sloth-3 | -2.5579 | -6.3598 | 0.9364 | 3.7515 | 0.566914 | 1 |
| CONTESTANT_D_sloth-4 | -2.5724 | -10.1079 | 0.8989 | 3.6091 | 0.906571 | 1 |
| CONTESTANT_B_meerkat-30 | -2.8545 | 2.7009 | 1.0270 | 3.1346 | 0.00452995 | 1 |
| CONTESTANT_A_meerkat-30 | -3.0112 | 0.8083 | 1.0081 | 3.5468 | 0.0205498 | 1 |

## Six full-season contestants: A–F

Each row includes all 28 animals; no selection of winning combinations. G has a separate observation section below.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | -1.0839 | -1.2419 | 4 | 1.3690 | -3.0112 | 2.5997 |
| CONTESTANT_B | -1.4570 | -1.7744 | 2 | 1.1978 | -2.8545 | 2.7579 |
| CONTESTANT_C | -0.8701 | -1.1510 | 7 | 2.9898 | -2.4601 | 2.4398 |
| CONTESTANT_D | -1.5916 | -1.6113 | 3 | 0.6021 | -2.5724 | 2.8969 |
| CONTESTANT_E | -1.1581 | -1.3160 | 1 | 0.1365 | -1.8516 | 2.6110 |
| CONTESTANT_F | -1.1240 | -1.2010 | 1 | 2.8610 | -2.5409 | 2.5740 |

## All animal policies

Each row summarizes segment returns across the six full-season contestants; the range describes contestant-policy interaction.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | -0.7375 | -0.5595 | 1.2348 | -2.3788 |
| eagle-44-6 | -1.3580 | -1.4522 | -0.8876 | -1.5487 |
| eagle-5-1 | 0.4321 | -0.1698 | 2.9898 | -2.4120 |
| eagle-66-9 | -1.4102 | -1.3713 | -1.2212 | -1.7011 |
| eagle-88-12 | -1.5049 | -1.4414 | -1.2295 | -1.8140 |
| koala | -0.6635 | -0.1150 | 0.1365 | -2.3589 |
| meerkat-10 | -1.4402 | -1.6339 | 0.0291 | -2.1080 |
| meerkat-20 | -1.6809 | -1.5246 | -1.3425 | -2.2085 |
| meerkat-30 | -1.9455 | -1.9411 | -0.6731 | -3.0112 |
| meerkat-40 | -1.3917 | -1.5036 | -0.6503 | -1.8812 |
| meerkat-50 | -0.8894 | -1.1039 | -0.1687 | -1.2119 |
| meerkat-60 | -0.5197 | -0.5610 | -0.0111 | -1.0011 |
| meerkat-70 | -0.1797 | -0.0333 | 1.2148 | -1.7276 |
| meerkat-80 | -0.3775 | -0.6204 | 1.1978 | -1.1426 |
| meerkat-90 | -0.6287 | -0.6719 | 0.7816 | -1.9663 |
| rabbit-1 | -0.3338 | -0.5566 | 0.9343 | -1.5969 |
| rabbit-2 | -0.1144 | -0.4380 | 1.3690 | -1.1324 |
| robot | -1.3285 | -1.3244 | -0.4330 | -2.2986 |
| sloth-1 | -1.6424 | -1.5336 | -1.0388 | -2.3192 |
| sloth-2 | -1.9772 | -2.0866 | -0.8846 | -2.5079 |
| sloth-3 | -2.0088 | -2.1142 | -1.3079 | -2.5579 |
| sloth-4 | -1.8857 | -2.0675 | -0.5977 | -2.5724 |
| snail-1 | -1.6490 | -1.5273 | -1.0621 | -2.3256 |
| snail-2 | -1.9773 | -2.0618 | -0.8775 | -2.5131 |
| snail-3 | -2.0217 | -2.1266 | -1.3190 | -2.5496 |
| snail-4 | -1.8260 | -2.0430 | -0.3437 | -2.5322 |
| turtle | -1.3846 | -1.3408 | -0.9767 | -1.8193 |
| whale-shark | -1.5502 | -1.5183 | -1.4738 | -1.6942 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 5.4018 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

Contestant averages describe consistency across animals; the best row describes realized performance in this window. Pool membership, fees, lots, cash exposure and signal cross-sections all contribute to differences across environments. The results do not identify a single macro cause or disclose contestant architecture.

## Random-control and execution contract

Matching uses TopK/DropN only: ten random specifications and one deterministic passive reference. Delay, warm/cold starts, inversion and percentile selection do not introduce extra species. The p values above test cumulative returns from inception, not segment returns. The upper tail includes ties: p=(k+1)/(N+1). At N=100,000, minimum p is 9.9999e-06, never zero. Bonferroni/Holm/BH/BY are stored separately. The 840-item raw threshold is 5.952381e-05, with strict inequality; at the formal count, up to four exceedances can pass Bonferroni. The same monkeys retain cash and positions across weeks; actual daily NAV and pointwise quantiles are saved, while weekly settlements define reporting segments. Earlier cutoffs and repeated daily or weekly reviews are descriptive monitoring. Correction does not cover all historical windows jointly or hidden prior research selection. Monte Carlo intervals measure simulation tail uncertainty and add no market history.

Execution requires finite positive same-day quotes; missing-price sells retain the position. Valuation may carry the last valid close with stale-mark counts. Pool membership is separate from affordability. Decision-close intent is frozen before Monday execution. Taotie uses a 1.0 standard-account capital ratio and the same allocation policy. Ghost is a capital-granularity scenario, not a costless equal-weight index. Turnover is gross buys plus gross sells divided by starting assets.

This remains daily-bar research: full-day volume is a retrospective tradability proxy. Complete verified corporate-action, opening direction-limit and capacity data are unavailable. Factor changes are not guessed into dividend payments, and adjusted prices are not mixed with unchanged nominal shares to claim a total-return repair. Strict execution fails its preflight without required coverage.

## A and retrained branch G: two clocks, the same animal

G uses the already prepared frozen weights with information through October 9; this update performs no retraining. It inherits A’s research positions, equity and queued signals at October 9 close, then runs independently with an October 9 decision and first execution on October 12. Its own observation NAV starts at 1.0000 at that close; A’s earlier returns are not counted as G performance.

Using Robot as a fixed example: this week A returned -1.1163% and G -1.3684%, a G−A difference of -0.2521 pp. Since the fork A returned -1.1031% and G -0.0295%, a difference of +1.0736 pp. Each table divides NAV by its own close anchor. The weekly return difference is not the change in the cumulative NAV gap.

At the October 19 execution, Sloth-1 / Snail-1 begin using G’s October 9 signal. The six animals with delays of 2–4 weeks still use inherited A queues and have the same common-window returns as A here. G does not restart in cash. This is state continuity, not six independent observations about retraining efficacy.

All 28 animals remain visible below. Differences are G−A in pp, returns are in %, and drawdowns are positive loss magnitudes. G is excluded from the full-season standings and original 840-item random-control tests; p is N/A. The 28 variants are not independent market samples. Ten return sessions do not establish persistent retraining benefits. H and other proposed branches have not entered.

### This week: October 16 close to October 23 close (5 return sessions)

| animal | A return (%) | G return (%) | G−A (pp) | A drawdown (%) | G drawdown (%) |
| --- | --- | --- | --- | --- | --- |
| robot | -1.1163 | -1.3684 | -0.2521 | 2.2636 | 2.2307 |
| sloth-1 | -1.2156 | -1.6270 | -0.4114 | 2.4827 | 2.5397 |
| sloth-2 | -1.9138 | -1.9138 | +0.0000 | 2.9218 | 2.9218 |
| sloth-3 | -1.3079 | -1.3079 | +0.0000 | 2.1743 | 2.1743 |
| sloth-4 | -0.5977 | -0.5977 | 0.0000 | 2.2646 | 2.2646 |
| snail-1 | -1.2246 | -1.6347 | -0.4101 | 2.4982 | 2.5290 |
| snail-2 | -1.8895 | -1.8895 | 0.0000 | 2.9098 | 2.9098 |
| snail-3 | -1.3190 | -1.3190 | 0.0000 | 2.1602 | 2.1602 |
| snail-4 | -0.3437 | -0.3437 | +0.0000 | 2.1762 | 2.1762 |
| turtle | -1.7121 | -1.5533 | +0.1588 | 3.9294 | 3.6416 |
| rabbit-1 | +0.9343 | -1.5969 | -2.5312 | 1.9435 | 2.0956 |
| rabbit-2 | +1.3690 | -1.5782 | -2.9471 | 2.1412 | 2.0901 |
| koala | -0.0459 | -1.0102 | -0.9643 | 3.2752 | 3.4338 |
| eagle-5-1 | -2.4120 | -0.2589 | +2.1531 | 3.5499 | 0.9687 |
| eagle-11-2 | -2.3788 | -0.9191 | +1.4597 | 3.3947 | 2.1244 |
| eagle-44-6 | -1.2819 | -1.6274 | -0.3454 | 2.1199 | 2.3547 |
| eagle-66-9 | -1.2212 | -1.7663 | -0.5450 | 2.0988 | 2.2929 |
| eagle-88-12 | -1.2295 | -1.3398 | -0.1103 | 2.1262 | 2.0170 |
| whale-shark | -1.4881 | -1.6473 | -0.1592 | 2.4704 | 2.3784 |
| meerkat-10 | -1.2542 | -1.2855 | -0.0312 | 2.2422 | 2.0082 |
| meerkat-20 | -1.3425 | -1.9417 | -0.5993 | 2.4347 | 3.0861 |
| meerkat-30 | -3.0112 | -2.2482 | +0.7630 | 3.5468 | 2.6903 |
| meerkat-40 | -1.5239 | -0.9960 | +0.5279 | 2.6761 | 2.1530 |
| meerkat-50 | -1.1139 | -1.4086 | -0.2948 | 2.8403 | 3.2179 |
| meerkat-60 | -0.5063 | -1.4208 | -0.9144 | 2.3903 | 3.2013 |
| meerkat-70 | -1.7276 | -0.7297 | +0.9978 | 3.0811 | 2.7660 |
| meerkat-80 | +0.0333 | +0.7347 | +0.7014 | 2.3487 | 2.3493 |
| meerkat-90 | +0.4914 | +0.0012 | -0.4902 | 2.3313 | 2.7208 |

### Since the fork: October 9 close to October 23 close (10 return sessions)

| animal | A return (%) | G return (%) | G−A (pp) | A drawdown (%) | G drawdown (%) |
| --- | --- | --- | --- | --- | --- |
| robot | -1.1031 | -0.0295 | +1.0736 | 2.2636 | 2.2307 |
| sloth-1 | -1.4468 | -1.8573 | -0.4104 | 2.4827 | 2.5397 |
| sloth-2 | -2.4098 | -2.4098 | +0.0000 | 2.9218 | 2.9218 |
| sloth-3 | -2.1988 | -2.1988 | +0.0000 | 2.1988 | 2.1988 |
| sloth-4 | -4.2082 | -4.2082 | +0.0000 | 4.7875 | 4.7875 |
| snail-1 | -1.4284 | -1.8377 | -0.4093 | 2.4982 | 2.5290 |
| snail-2 | -2.3158 | -2.3158 | +0.0000 | 2.9098 | 2.9098 |
| snail-3 | -2.3042 | -2.3042 | +0.0000 | 2.3042 | 2.3042 |
| snail-4 | -4.2207 | -4.2207 | 0.0000 | 4.9341 | 4.9341 |
| turtle | -6.5917 | -5.8950 | +0.6968 | 7.8830 | 7.0770 |
| rabbit-1 | +1.1941 | -0.7789 | -1.9730 | 1.9435 | 2.5149 |
| rabbit-2 | +2.1334 | -0.4653 | -2.5987 | 2.1412 | 2.4799 |
| koala | -5.4183 | -7.0039 | -1.5856 | 7.6148 | 8.7628 |
| eagle-5-1 | -8.1252 | +0.1646 | +8.2898 | 8.5708 | 1.6214 |
| eagle-11-2 | -5.6246 | +0.2659 | +5.8906 | 5.9328 | 2.1244 |
| eagle-44-6 | -0.2428 | -0.2275 | +0.0153 | 2.1199 | 2.3547 |
| eagle-66-9 | -0.0570 | -0.2813 | -0.2242 | 2.0988 | 2.2929 |
| eagle-88-12 | -0.3763 | -0.3108 | +0.0655 | 2.1262 | 2.0170 |
| whale-shark | -1.4883 | -1.3714 | +0.1169 | 2.5807 | 2.3798 |
| meerkat-10 | -0.1366 | +0.0088 | +0.1454 | 2.2422 | 2.0082 |
| meerkat-20 | -0.7183 | -1.1744 | -0.4561 | 2.4347 | 3.0861 |
| meerkat-30 | -3.4331 | -2.4909 | +0.9422 | 4.2684 | 3.2902 |
| meerkat-40 | -1.3192 | -0.9860 | +0.3332 | 3.0262 | 2.1530 |
| meerkat-50 | -1.8819 | -2.3938 | -0.5119 | 3.1048 | 3.3681 |
| meerkat-60 | -3.7469 | -4.3447 | -0.5978 | 4.7609 | 5.5977 |
| meerkat-70 | -5.8572 | -5.0615 | +0.7957 | 7.1539 | 7.0089 |
| meerkat-80 | -5.2003 | -4.4870 | +0.7133 | 7.1572 | 7.0505 |
| meerkat-90 | -4.8050 | -4.5807 | +0.2243 | 7.0617 | 6.7039 |

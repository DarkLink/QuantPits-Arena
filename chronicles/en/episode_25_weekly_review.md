# Episode 25 — Weekly review through 2026-12-25

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-12-18; cutoff: 2026-12-25. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment. CONTESTANT_I, CONTESTANT_J, CONTESTANT_K enter the full-season standings through retrospective replay from 2026-07-03. They are fusion models trained in June 2026.

## ⚡ TL;DR

- From 2026-12-18 to 2026-12-25, 5 return sessions and 6 NAV observations including the reporting anchor. 1 scheduled rebalance (2026-12-21 at the open).
- Period leader CONTESTANT_D_eagle-5-1: +2.6829%; end NAV 1.190881.
- Cumulative leader CONTESTANT_B_eagle-5-1: +23.8786%; end NAV 1.238786.
- 103/252 full-season paths gained during this segment. The median was -0.2107%.
- Market index segment return -2.2016%; end normalized NAV 0.806011.
- Taotie -0.0233% for the segment, end NAV 0.997552; Ghost scenario -0.8475%, NAV 0.925029.
- Cumulative leader raw p=0.000519995, Bonferroni p=0.655193; N=100,000 per matched random spec.
- At this cutoff, 137/252 paths had raw p<0.05 and 61/252 had Bonferroni p<0.05 within the 1,260-item five-pool family.

## This week in the arena

D’s Eagle-5-1 gained in all five sessions. Tuesday and Wednesday accounted for its two largest daily moves, +0.87% and +1.05%. By Friday, just 77 of the 252 full-season paths were up on the day. B’s Eagle-5-1 finished 4.79 percentage points ahead of D’s on cumulative return.

Across the five pools, **304/1,260** full-season paths gained this week, down from 587 last week. D won three weekly titles. F took both titles in CSI 1000, ending B’s sweep of the cumulative standings.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_eagle-5-1 | 2.6829 | 19.0881 | 1.1909 | 0.0000 | 0.00215998 | 1 |
| CONTESTANT_B_meerkat-20 | 2.0636 | 11.9806 | 1.1198 | 0.6330 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_K_meerkat-50 | 1.9984 | 2.8005 | 1.0280 | 0.0000 | 0.00710993 | 1 |
| CONTESTANT_D_meerkat-20 | 1.9720 | 17.6117 | 1.1761 | 0.8405 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_E_eagle-5-1 | 1.9403 | -0.9099 | 0.9909 | 0.9164 | 0.186578 | 1 |
| CONTESTANT_D_meerkat-10 | 1.8253 | 9.2731 | 1.0927 | 0.3324 | 4.99995e-05 | 0.0629994 |
| CONTESTANT_F_eagle-5-1 | 1.5797 | 9.0967 | 1.0910 | 0.9614 | 0.0264397 | 1 |
| CONTESTANT_K_meerkat-30 | 1.5618 | 7.0095 | 1.0701 | 0.2518 | 0.000299997 | 0.377996 |
| CONTESTANT_A_meerkat-70 | 1.5546 | -9.6053 | 0.9039 | 0.8597 | 0.710053 | 1 |
| CONTESTANT_J_meerkat-40 | 1.5006 | 3.8402 | 1.0384 | 0.4631 | 0.00332997 | 1 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | -1.1798 | 23.8786 | 1.2388 | 1.5456 | 0.000519995 | 0.655193 |
| CONTESTANT_B_rabbit-1 | 1.3749 | 23.3848 | 1.2338 | 0.8254 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_rabbit-2 | 1.3882 | 21.4349 | 1.2143 | 0.8275 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_eagle-11-2 | 0.7748 | 20.3403 | 1.2034 | 0.5473 | 1.99998e-05 | 0.0251997 |
| CONTESTANT_B_eagle-11-2 | -0.7124 | 20.1428 | 1.2014 | 1.2254 | 1.99998e-05 | 0.0251997 |
| CONTESTANT_J_rabbit-1 | -0.2606 | 19.4735 | 1.1947 | 0.7293 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_robot | 0.4056 | 19.4117 | 1.1941 | 1.1199 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_eagle-5-1 | 2.6829 | 19.0881 | 1.1909 | 0.0000 | 0.00215998 | 1 |
| CONTESTANT_K_rabbit-1 | -0.1901 | 18.8204 | 1.1882 | 0.7490 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_rabbit-1 | -0.0369 | 18.7251 | 1.1873 | 0.7477 | 9.9999e-06 | 0.0125999 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_snail-3 | -5.7827 | -11.2146 | 0.8879 | 6.5000 | 0.828842 | 1 |
| CONTESTANT_A_snail-2 | -5.8113 | -13.7579 | 0.8624 | 6.7406 | 0.942711 | 1 |
| CONTESTANT_A_sloth-2 | -5.8462 | -9.5913 | 0.9041 | 6.7628 | 0.708833 | 1 |
| CONTESTANT_A_sloth-4 | -6.9843 | -18.0389 | 0.8196 | 7.5900 | 0.99584 | 1 |
| CONTESTANT_A_snail-4 | -6.9876 | -17.3542 | 0.8265 | 7.6141 | 0.99302 | 1 |

## Full-season contestants

Each row includes all 28 animals for one contestant.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | -2.0773 | -1.1241 | 9 | 1.5546 | -6.9876 | 2.8614 |
| CONTESTANT_B | -0.6852 | -0.5726 | 10 | 2.0636 | -4.6300 | 1.5614 |
| CONTESTANT_C | -0.7365 | -0.2479 | 6 | 0.2755 | -3.3913 | 1.2508 |
| CONTESTANT_D | -0.4245 | -0.1865 | 13 | 2.6829 | -3.7498 | 1.2740 |
| CONTESTANT_E | -0.1668 | 0.1127 | 15 | 1.9403 | -1.6208 | 0.9060 |
| CONTESTANT_F | 0.0113 | 0.1156 | 18 | 1.5797 | -2.0811 | 0.8956 |
| CONTESTANT_I | -0.8497 | -0.5654 | 12 | 1.2310 | -3.5241 | 1.4687 |
| CONTESTANT_J | -0.8140 | -0.6618 | 9 | 1.5006 | -4.0620 | 1.3989 |
| CONTESTANT_K | -0.9285 | -0.4678 | 11 | 1.9984 | -3.7128 | 1.5685 |

## All animal policies

Each row summarizes segment returns for one animal across all full-season contestants.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | -0.6506 | -0.7124 | 1.1272 | -3.2407 |
| eagle-44-6 | -0.0020 | 0.0124 | 0.6415 | -0.5877 |
| eagle-5-1 | -0.1500 | -0.0028 | 2.6829 | -4.2525 |
| eagle-66-9 | 0.1048 | 0.0618 | 0.7478 | -0.3592 |
| eagle-88-12 | 0.4145 | 0.4490 | 0.9284 | 0.0552 |
| koala | -2.0332 | -2.2755 | 0.4429 | -3.7111 |
| meerkat-10 | 0.4870 | 0.3835 | 1.8253 | -0.3491 |
| meerkat-20 | 0.9640 | 1.0527 | 2.0636 | 0.1581 |
| meerkat-30 | 0.4932 | 0.3239 | 1.5618 | -0.7271 |
| meerkat-40 | 0.3932 | 0.2755 | 1.5006 | -0.9243 |
| meerkat-50 | 0.1562 | -0.0634 | 1.9984 | -0.6786 |
| meerkat-60 | -0.5823 | -0.1633 | 0.8982 | -2.1063 |
| meerkat-70 | -0.5937 | -0.5693 | 1.5546 | -1.9001 |
| meerkat-80 | -1.2495 | -1.3555 | -0.4778 | -1.7898 |
| meerkat-90 | -1.5170 | -1.1251 | -0.6711 | -3.1265 |
| rabbit-1 | 0.1413 | -0.0369 | 1.3749 | -0.7373 |
| rabbit-2 | 0.0550 | 0.0436 | 1.3882 | -1.3130 |
| robot | -0.0404 | 0.1190 | 0.4279 | -1.5210 |
| sloth-1 | -1.0019 | -0.9026 | 0.5712 | -3.9759 |
| sloth-2 | -1.7419 | -1.4164 | 0.3135 | -5.8462 |
| sloth-3 | -2.4039 | -2.4378 | -0.1910 | -5.6662 |
| sloth-4 | -3.2926 | -3.5241 | 0.4524 | -6.9843 |
| snail-1 | -1.0076 | -0.9233 | 0.5969 | -3.9730 |
| snail-2 | -1.7297 | -1.2139 | 0.2605 | -5.8113 |
| snail-3 | -2.4280 | -2.6478 | -0.1702 | -5.7827 |
| snail-4 | -3.3464 | -3.7128 | 0.3988 | -6.9876 |
| turtle | -0.5986 | -0.0175 | 0.5919 | -4.6562 |
| whale-shark | 0.4053 | 0.4771 | 0.5356 | 0.1850 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 6.9354 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

Contestant averages describe consistency across animals; the best row describes realized performance in this window. Pool membership, fees, lots, cash exposure and signal cross-sections all contribute to differences across environments. The results do not identify a single macro cause or disclose contestant architecture.

## Random-control and execution contract

Matching uses TopK/DropN only: ten random specifications and one deterministic passive reference. Delay, warm/cold starts, inversion and percentile selection do not introduce extra species. The p values above test cumulative returns from inception, not segment returns. The upper tail includes ties: p=(k+1)/(N+1). At N=100,000, minimum p is 9.9999e-06, never zero. Bonferroni/Holm/BH/BY are stored separately. The Bonferroni raw threshold for 1,260 paths is 3.968254e-05, with strict inequality. The same monkeys retain cash and positions across weeks; actual daily NAV and pointwise quantiles are saved, while weekly settlements define reporting segments. Earlier cutoffs and repeated daily or weekly reviews are descriptive monitoring. Correction does not cover all historical windows jointly or hidden prior research selection. Monte Carlo intervals measure simulation tail uncertainty and add no market history.

Execution requires finite positive same-day quotes; missing-price sells retain the position. Valuation may carry the last valid close with stale-mark counts. Pool membership is separate from affordability. Decision-close intent is frozen before Monday execution. Taotie uses a 1.0 standard-account capital ratio and the same allocation policy. Ghost is a capital-granularity scenario, not a costless equal-weight index. Turnover is gross buys plus gross sells divided by starting assets.

This remains daily-bar research: full-day volume is a retrospective tradability proxy. Complete verified corporate-action, opening direction-limit and capacity data are unavailable. Factor changes are not guessed into dividend payments, and adjusted prices are not mixed with unchanged nominal shares to claim a total-return repair. Strict execution fails its preflight without required coverage.

## Observation participants: reporting and since-entry comparisons

These paths are excluded from full-season standings and cumulative full-season tests. The declared source participant is used as the reference when available, with the same animal and identical close anchors. Differences are observation returns minus reference returns in percentage points. Each window uses its own NAV ratio; the segment return difference is not the change in a cumulative gap. No inherited random-control p value is assigned. All animals remain visible, and variants are not independent market samples. Inherited signal queues can leave delayed animals temporarily equal to their source; this does not identify long-term retraining benefits.

CONTESTANT_G is a retrained branch of CONTESTANT_A.

CONTESTANT_H is a retrained branch of CONTESTANT_G.

### Reporting segment

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-12-18 | 2026-12-25 | 5 | 0.1821 | 0.6153 | CONTESTANT_A_robot | -1.5210 | 1.7384 | 1.7031 |
| CONTESTANT_G_sloth-1 | 2026-12-18 | 2026-12-25 | 5 | -2.2212 | 2.2212 | CONTESTANT_A_sloth-1 | -3.9759 | 4.5046 | 1.7546 |
| CONTESTANT_G_sloth-2 | 2026-12-18 | 2026-12-25 | 5 | -3.3374 | 3.3374 | CONTESTANT_A_sloth-2 | -5.8462 | 6.7628 | 2.5088 |
| CONTESTANT_G_sloth-3 | 2026-12-18 | 2026-12-25 | 5 | -4.7818 | 4.7818 | CONTESTANT_A_sloth-3 | -5.6662 | 6.3884 | 0.8844 |
| CONTESTANT_G_sloth-4 | 2026-12-18 | 2026-12-25 | 5 | -4.3969 | 4.3969 | CONTESTANT_A_sloth-4 | -6.9843 | 7.5900 | 2.5874 |
| CONTESTANT_G_snail-1 | 2026-12-18 | 2026-12-25 | 5 | -2.2487 | 2.2487 | CONTESTANT_A_snail-1 | -3.9730 | 4.5006 | 1.7243 |
| CONTESTANT_G_snail-2 | 2026-12-18 | 2026-12-25 | 5 | -3.4009 | 3.4009 | CONTESTANT_A_snail-2 | -5.8113 | 6.7406 | 2.4103 |
| CONTESTANT_G_snail-3 | 2026-12-18 | 2026-12-25 | 5 | -4.5507 | 4.5507 | CONTESTANT_A_snail-3 | -5.7827 | 6.5000 | 1.2320 |
| CONTESTANT_G_snail-4 | 2026-12-18 | 2026-12-25 | 5 | -5.8976 | 5.8976 | CONTESTANT_A_snail-4 | -6.9876 | 7.6141 | 1.0901 |
| CONTESTANT_G_rabbit-1 | 2026-12-18 | 2026-12-25 | 5 | 0.8547 | 1.0040 | CONTESTANT_A_rabbit-1 | 0.9552 | 0.4776 | -0.1004 |
| CONTESTANT_G_rabbit-2 | 2026-12-18 | 2026-12-25 | 5 | 0.7938 | 1.0459 | CONTESTANT_A_rabbit-2 | 0.6238 | 0.6278 | 0.1700 |
| CONTESTANT_G_turtle | 2026-12-18 | 2026-12-25 | 5 | -3.8006 | 3.8006 | CONTESTANT_A_turtle | -4.6562 | 5.2155 | 0.8555 |
| CONTESTANT_G_koala | 2026-12-18 | 2026-12-25 | 5 | -0.9429 | 2.9248 | CONTESTANT_A_koala | -2.1667 | 3.6823 | 1.2238 |
| CONTESTANT_G_meerkat-10 | 2026-12-18 | 2026-12-25 | 5 | 1.7003 | 0.8547 | CONTESTANT_A_meerkat-10 | 0.7497 | 0.6791 | 0.9506 |
| CONTESTANT_G_meerkat-20 | 2026-12-18 | 2026-12-25 | 5 | 1.6400 | 0.8488 | CONTESTANT_A_meerkat-20 | 1.2520 | 0.3695 | 0.3880 |
| CONTESTANT_G_meerkat-30 | 2026-12-18 | 2026-12-25 | 5 | 1.6323 | 0.7292 | CONTESTANT_A_meerkat-30 | -0.7271 | 0.8756 | 2.3594 |
| CONTESTANT_G_meerkat-40 | 2026-12-18 | 2026-12-25 | 5 | 0.5757 | 0.6220 | CONTESTANT_A_meerkat-40 | 0.0834 | 0.2956 | 0.4923 |
| CONTESTANT_G_meerkat-50 | 2026-12-18 | 2026-12-25 | 5 | -1.7162 | 1.7162 | CONTESTANT_A_meerkat-50 | -0.0653 | 0.2025 | -1.6509 |
| CONTESTANT_G_meerkat-60 | 2026-12-18 | 2026-12-25 | 5 | -0.4201 | 0.4338 | CONTESTANT_A_meerkat-60 | 0.8982 | 0.0330 | -1.3183 |
| CONTESTANT_G_meerkat-70 | 2026-12-18 | 2026-12-25 | 5 | 0.2503 | 1.3403 | CONTESTANT_A_meerkat-70 | 1.5546 | 0.8597 | -1.3043 |
| CONTESTANT_G_meerkat-80 | 2026-12-18 | 2026-12-25 | 5 | -0.7888 | 2.4956 | CONTESTANT_A_meerkat-80 | -0.4778 | 1.8062 | -0.3110 |
| CONTESTANT_G_meerkat-90 | 2026-12-18 | 2026-12-25 | 5 | -1.2865 | 3.0707 | CONTESTANT_A_meerkat-90 | -2.2179 | 3.4086 | 0.9314 |
| CONTESTANT_G_eagle-5-1 | 2026-12-18 | 2026-12-25 | 5 | -0.1552 | 0.4667 | CONTESTANT_A_eagle-5-1 | -4.2525 | 4.2525 | 4.0973 |
| CONTESTANT_G_eagle-11-2 | 2026-12-18 | 2026-12-25 | 5 | 0.8537 | 0.6167 | CONTESTANT_A_eagle-11-2 | -3.2407 | 3.2407 | 4.0944 |
| CONTESTANT_G_eagle-44-6 | 2026-12-18 | 2026-12-25 | 5 | 0.1885 | 0.5170 | CONTESTANT_A_eagle-44-6 | -0.5877 | 0.7627 | 0.7762 |
| CONTESTANT_G_eagle-66-9 | 2026-12-18 | 2026-12-25 | 5 | 0.8733 | 0.6629 | CONTESTANT_A_eagle-66-9 | -0.1420 | 0.4212 | 1.0153 |
| CONTESTANT_G_eagle-88-12 | 2026-12-18 | 2026-12-25 | 5 | 0.9185 | 0.5829 | CONTESTANT_A_eagle-88-12 | 0.3018 | 0.3319 | 0.6167 |
| CONTESTANT_G_whale-shark | 2026-12-18 | 2026-12-25 | 5 | 0.6182 | 0.3249 | CONTESTANT_A_whale-shark | 0.5001 | 0.2360 | 0.1181 |
| CONTESTANT_H_robot | 2026-12-18 | 2026-12-25 | 5 | -0.2961 | 0.7308 | CONTESTANT_G_robot | 0.1821 | 0.6153 | -0.4781 |
| CONTESTANT_H_sloth-1 | 2026-12-18 | 2026-12-25 | 5 | -2.2001 | 2.2001 | CONTESTANT_G_sloth-1 | -2.2212 | 2.2212 | 0.0211 |
| CONTESTANT_H_sloth-2 | 2026-12-18 | 2026-12-25 | 5 | -2.9772 | 2.9772 | CONTESTANT_G_sloth-2 | -3.3374 | 3.3374 | 0.3602 |
| CONTESTANT_H_sloth-3 | 2026-12-18 | 2026-12-25 | 5 | -4.7703 | 4.7703 | CONTESTANT_G_sloth-3 | -4.7818 | 4.7818 | 0.0115 |
| CONTESTANT_H_sloth-4 | 2026-12-18 | 2026-12-25 | 5 | -5.1320 | 5.1320 | CONTESTANT_G_sloth-4 | -4.3969 | 4.3969 | -0.7352 |
| CONTESTANT_H_snail-1 | 2026-12-18 | 2026-12-25 | 5 | -2.2292 | 2.2292 | CONTESTANT_G_snail-1 | -2.2487 | 2.2487 | 0.0195 |
| CONTESTANT_H_snail-2 | 2026-12-18 | 2026-12-25 | 5 | -2.7670 | 2.7670 | CONTESTANT_G_snail-2 | -3.4009 | 3.4009 | 0.6339 |
| CONTESTANT_H_snail-3 | 2026-12-18 | 2026-12-25 | 5 | -4.5735 | 4.5735 | CONTESTANT_G_snail-3 | -4.5507 | 4.5507 | -0.0228 |
| CONTESTANT_H_snail-4 | 2026-12-18 | 2026-12-25 | 5 | -5.2334 | 5.2334 | CONTESTANT_G_snail-4 | -5.8976 | 5.8976 | 0.6642 |
| CONTESTANT_H_rabbit-1 | 2026-12-18 | 2026-12-25 | 5 | 1.0717 | 0.6613 | CONTESTANT_G_rabbit-1 | 0.8547 | 1.0040 | 0.2170 |
| CONTESTANT_H_rabbit-2 | 2026-12-18 | 2026-12-25 | 5 | 1.0753 | 0.6530 | CONTESTANT_G_rabbit-2 | 0.7938 | 1.0459 | 0.2815 |
| CONTESTANT_H_turtle | 2026-12-18 | 2026-12-25 | 5 | -2.9918 | 2.9918 | CONTESTANT_G_turtle | -3.8006 | 3.8006 | 0.8088 |
| CONTESTANT_H_koala | 2026-12-18 | 2026-12-25 | 5 | -3.4621 | 5.2127 | CONTESTANT_G_koala | -0.9429 | 2.9248 | -2.5192 |
| CONTESTANT_H_meerkat-10 | 2026-12-18 | 2026-12-25 | 5 | 0.2109 | 0.4427 | CONTESTANT_G_meerkat-10 | 1.7003 | 0.8547 | -1.4893 |
| CONTESTANT_H_meerkat-20 | 2026-12-18 | 2026-12-25 | 5 | -0.1581 | 0.5797 | CONTESTANT_G_meerkat-20 | 1.6400 | 0.8488 | -1.7982 |
| CONTESTANT_H_meerkat-30 | 2026-12-18 | 2026-12-25 | 5 | 0.1399 | 0.8662 | CONTESTANT_G_meerkat-30 | 1.6323 | 0.7292 | -1.4923 |
| CONTESTANT_H_meerkat-40 | 2026-12-18 | 2026-12-25 | 5 | 1.1754 | 0.8598 | CONTESTANT_G_meerkat-40 | 0.5757 | 0.6220 | 0.5997 |
| CONTESTANT_H_meerkat-50 | 2026-12-18 | 2026-12-25 | 5 | 0.3665 | 0.2599 | CONTESTANT_G_meerkat-50 | -1.7162 | 1.7162 | 2.0827 |
| CONTESTANT_H_meerkat-60 | 2026-12-18 | 2026-12-25 | 5 | -0.1557 | 0.8671 | CONTESTANT_G_meerkat-60 | -0.4201 | 0.4338 | 0.2644 |
| CONTESTANT_H_meerkat-70 | 2026-12-18 | 2026-12-25 | 5 | -0.5024 | 2.2181 | CONTESTANT_G_meerkat-70 | 0.2503 | 1.3403 | -0.7527 |
| CONTESTANT_H_meerkat-80 | 2026-12-18 | 2026-12-25 | 5 | -2.6277 | 3.9566 | CONTESTANT_G_meerkat-80 | -0.7888 | 2.4956 | -1.8389 |
| CONTESTANT_H_meerkat-90 | 2026-12-18 | 2026-12-25 | 5 | -1.4753 | 2.9853 | CONTESTANT_G_meerkat-90 | -1.2865 | 3.0707 | -0.1888 |
| CONTESTANT_H_eagle-5-1 | 2026-12-18 | 2026-12-25 | 5 | 0.9955 | 0.7729 | CONTESTANT_G_eagle-5-1 | -0.1552 | 0.4667 | 1.1507 |
| CONTESTANT_H_eagle-11-2 | 2026-12-18 | 2026-12-25 | 5 | -1.8139 | 1.8139 | CONTESTANT_G_eagle-11-2 | 0.8537 | 0.6167 | -2.6676 |
| CONTESTANT_H_eagle-44-6 | 2026-12-18 | 2026-12-25 | 5 | 0.5896 | 0.4983 | CONTESTANT_G_eagle-44-6 | 0.1885 | 0.5170 | 0.4011 |
| CONTESTANT_H_eagle-66-9 | 2026-12-18 | 2026-12-25 | 5 | 0.3699 | 0.5267 | CONTESTANT_G_eagle-66-9 | 0.8733 | 0.6629 | -0.5034 |
| CONTESTANT_H_eagle-88-12 | 2026-12-18 | 2026-12-25 | 5 | 0.9506 | 0.4789 | CONTESTANT_G_eagle-88-12 | 0.9185 | 0.5829 | 0.0321 |
| CONTESTANT_H_whale-shark | 2026-12-18 | 2026-12-25 | 5 | 0.8120 | 0.2693 | CONTESTANT_G_whale-shark | 0.6182 | 0.3249 | 0.1937 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-12-25 | 55 | 1.4766 | 7.2491 | CONTESTANT_A_robot | -5.3868 | 11.5800 | 6.8635 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-12-25 | 55 | -2.3473 | 7.9585 | CONTESTANT_A_sloth-1 | -6.0417 | 10.3958 | 3.6944 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-12-25 | 55 | -6.6316 | 7.7852 | CONTESTANT_A_sloth-2 | -10.8030 | 11.8234 | 4.1713 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-12-25 | 55 | -5.4445 | 9.6053 | CONTESTANT_A_sloth-3 | -6.6971 | 10.9888 | 1.2526 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-12-25 | 55 | -7.9302 | 8.0456 | CONTESTANT_A_sloth-4 | -10.7164 | 12.3603 | 2.7862 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-12-25 | 55 | -2.7302 | 8.0501 | CONTESTANT_A_snail-1 | -5.9379 | 10.3086 | 3.2076 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-12-25 | 55 | -6.5955 | 7.9218 | CONTESTANT_A_snail-2 | -10.0474 | 11.7082 | 3.4518 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-12-25 | 55 | -5.2344 | 9.2918 | CONTESTANT_A_snail-3 | -6.9249 | 10.8364 | 1.6904 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-12-25 | 55 | -8.4181 | 9.5825 | CONTESTANT_A_snail-4 | -10.8256 | 12.4810 | 2.4074 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-12-25 | 55 | -9.0468 | 12.4071 | CONTESTANT_A_rabbit-1 | -0.5191 | 12.6664 | -8.5277 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-12-25 | 55 | -8.6334 | 11.8700 | CONTESTANT_A_rabbit-2 | 0.7809 | 12.6980 | -9.4143 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-12-25 | 55 | -15.6374 | 17.6157 | CONTESTANT_A_turtle | -20.6095 | 21.7313 | 4.9720 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-12-25 | 55 | -10.0364 | 12.8398 | CONTESTANT_A_koala | -10.2404 | 13.6078 | 0.2040 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-12-25 | 55 | 4.7026 | 2.8789 | CONTESTANT_A_meerkat-10 | 2.1882 | 4.1756 | 2.5144 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-12-25 | 55 | 5.5411 | 3.0861 | CONTESTANT_A_meerkat-20 | 4.5453 | 2.4347 | 0.9957 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-12-25 | 55 | 2.2944 | 3.2902 | CONTESTANT_A_meerkat-30 | -0.3535 | 4.2684 | 2.6479 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-12-25 | 55 | 2.7148 | 2.7566 | CONTESTANT_A_meerkat-40 | 1.8618 | 3.0262 | 0.8530 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-12-25 | 55 | -4.3413 | 4.8999 | CONTESTANT_A_meerkat-50 | -1.2550 | 3.5049 | -3.0863 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-12-25 | 55 | -5.6338 | 9.1638 | CONTESTANT_A_meerkat-60 | -2.8395 | 5.5113 | -2.7942 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-12-25 | 55 | -11.6727 | 15.4630 | CONTESTANT_A_meerkat-70 | -3.8580 | 9.0786 | -7.8147 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-12-25 | 55 | -6.2955 | 10.8802 | CONTESTANT_A_meerkat-80 | -7.9301 | 11.0934 | 1.6346 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-12-25 | 55 | -9.3252 | 11.5427 | CONTESTANT_A_meerkat-90 | -11.3709 | 13.6381 | 2.0457 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-12-25 | 55 | 0.2218 | 15.1785 | CONTESTANT_A_eagle-5-1 | -28.6303 | 35.9263 | 28.8522 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-12-25 | 55 | -6.1750 | 14.3923 | CONTESTANT_A_eagle-11-2 | -17.5951 | 25.3248 | 11.4201 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-12-25 | 55 | 1.4563 | 4.6943 | CONTESTANT_A_eagle-44-6 | -1.4602 | 7.3507 | 2.9165 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-12-25 | 55 | 1.9225 | 4.0042 | CONTESTANT_A_eagle-66-9 | 0.9343 | 5.5510 | 0.9882 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-12-25 | 55 | 2.1029 | 2.1388 | CONTESTANT_A_eagle-88-12 | -0.3421 | 4.6005 | 2.4451 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-12-25 | 55 | 0.2470 | 2.5089 | CONTESTANT_A_whale-shark | -1.3699 | 3.5043 | 1.6169 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-12-25 | 40 | -0.2877 | 7.8425 | CONTESTANT_G_robot | 2.1334 | 7.2491 | -2.4211 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-12-25 | 40 | -2.6872 | 7.4306 | CONTESTANT_G_sloth-1 | -1.6644 | 7.9585 | -1.0228 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-12-25 | 40 | -3.7488 | 6.8985 | CONTESTANT_G_sloth-2 | -5.7022 | 7.7852 | 1.9534 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-12-25 | 40 | -3.8013 | 9.6226 | CONTESTANT_G_sloth-3 | -3.5268 | 9.6053 | -0.2745 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-12-25 | 40 | -4.4125 | 9.3347 | CONTESTANT_G_sloth-4 | -2.8753 | 8.0456 | -1.5372 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-12-25 | 40 | -2.8785 | 7.4843 | CONTESTANT_G_snail-1 | -1.9550 | 8.0501 | -0.9235 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-12-25 | 40 | -3.2126 | 7.0923 | CONTESTANT_G_snail-2 | -5.7787 | 7.9218 | 2.5662 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-12-25 | 40 | -3.4989 | 9.3147 | CONTESTANT_G_snail-3 | -3.1832 | 9.2918 | -0.3157 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-12-25 | 40 | -3.3559 | 9.1353 | CONTESTANT_G_snail-4 | -3.2521 | 9.5825 | -0.1038 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-12-25 | 40 | 1.7244 | 7.3254 | CONTESTANT_G_rabbit-1 | -2.8671 | 9.3506 | 4.5915 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-12-25 | 40 | 3.1001 | 6.7687 | CONTESTANT_G_rabbit-2 | -2.6623 | 9.1025 | 5.7623 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-12-25 | 40 | -6.3699 | 10.2404 | CONTESTANT_G_turtle | -5.3390 | 10.6537 | -1.0309 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-12-25 | 40 | -3.3878 | 11.2055 | CONTESTANT_G_koala | -2.1411 | 10.9062 | -1.2467 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-12-25 | 40 | 1.7062 | 3.3133 | CONTESTANT_G_meerkat-10 | 3.2316 | 2.8789 | -1.5254 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-12-25 | 40 | 1.0540 | 2.5219 | CONTESTANT_G_meerkat-20 | 4.0271 | 1.7554 | -2.9731 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-12-25 | 40 | 3.2255 | 2.1042 | CONTESTANT_G_meerkat-30 | 3.2956 | 2.2079 | -0.0701 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-12-25 | 40 | 3.9109 | 2.3219 | CONTESTANT_G_meerkat-40 | 2.4163 | 2.7566 | 1.4946 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-12-25 | 40 | 0.6466 | 5.9164 | CONTESTANT_G_meerkat-50 | -1.1714 | 4.8999 | 1.8179 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-12-25 | 40 | -1.9076 | 6.6243 | CONTESTANT_G_meerkat-60 | -1.4114 | 7.3568 | -0.4963 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-12-25 | 40 | -0.6060 | 10.5330 | CONTESTANT_G_meerkat-70 | -1.8641 | 11.0174 | 1.2581 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-12-25 | 40 | -1.6721 | 8.3683 | CONTESTANT_G_meerkat-80 | 0.4220 | 9.7375 | -2.0941 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-12-25 | 40 | -3.5352 | 12.5372 | CONTESTANT_G_meerkat-90 | -3.0898 | 10.6042 | -0.4454 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-12-25 | 40 | 1.3848 | 9.6787 | CONTESTANT_G_eagle-5-1 | 0.4809 | 15.1785 | 0.9039 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-12-25 | 40 | -4.4694 | 11.1665 | CONTESTANT_G_eagle-11-2 | -3.5234 | 12.6534 | -0.9461 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-12-25 | 40 | 0.2672 | 5.0002 | CONTESTANT_G_eagle-44-6 | 0.4786 | 4.6943 | -0.2114 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-12-25 | 40 | 0.3237 | 4.5768 | CONTESTANT_G_eagle-66-9 | 1.7854 | 4.0042 | -1.4617 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-12-25 | 40 | 0.5472 | 2.7661 | CONTESTANT_G_eagle-88-12 | 1.4013 | 2.1388 | -0.8541 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-12-25 | 40 | 0.7836 | 3.0536 | CONTESTANT_G_whale-shark | 0.9862 | 2.5089 | -0.2025 |

# Episode 23 — Weekly review through 2026-12-11

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-12-04; cutoff: 2026-12-11. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment. CONTESTANT_I, CONTESTANT_J, CONTESTANT_K enter the full-season standings through retrospective replay from 2026-07-03. They are fusion models trained in June 2026.

## ⚡ TL;DR

- From 2026-12-04 to 2026-12-11, 5 return sessions and 6 NAV observations including the reporting anchor. 1 scheduled rebalance (2026-12-07 at the open).
- Period leader CONTESTANT_C_meerkat-80: +4.0861%; end NAV 0.818875.
- Cumulative leader CONTESTANT_B_eagle-5-1: +23.7375%; end NAV 1.237375.
- 144/252 full-season paths gained during this segment. The median was +0.2074%.
- Market index segment return -0.4004%; end normalized NAV 0.823959.
- Taotie +0.7672% for the segment, end NAV 0.998730; Ghost scenario +0.9828%, NAV 0.934859.
- Cumulative leader raw p=0.000609994, Bonferroni p=0.768592; N=100,000 per matched random spec.
- At this cutoff, 136/252 paths had raw p<0.05 and 66/252 had Bonferroni p<0.05 within the 1,260-item five-pool family.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_C_meerkat-80 | 4.0861 | -18.1125 | 0.8189 | 0.1217 | 0.99807 | 1 |
| CONTESTANT_J_meerkat-70 | 3.2800 | -7.5578 | 0.9244 | 0.3263 | 0.588594 | 1 |
| CONTESTANT_F_eagle-5-1 | 2.8488 | 8.2586 | 1.0826 | 1.3596 | 0.0366596 | 1 |
| CONTESTANT_D_meerkat-50 | 2.7181 | -3.0128 | 0.9699 | 0.2679 | 0.184138 | 1 |
| CONTESTANT_I_meerkat-70 | 2.6980 | -10.1647 | 0.8984 | 0.4272 | 0.809742 | 1 |
| CONTESTANT_I_meerkat-90 | 2.5054 | -22.3749 | 0.7763 | 0.9506 | 0.99997 | 1 |
| CONTESTANT_D_meerkat-90 | 2.4080 | -21.7641 | 0.7824 | 0.5598 | 0.99995 | 1 |
| CONTESTANT_C_meerkat-70 | 2.3906 | -14.5523 | 0.8545 | 0.7187 | 0.9754 | 1 |
| CONTESTANT_F_sloth-2 | 2.2873 | 4.3727 | 1.0437 | 0.5097 | 0.00323997 | 1 |
| CONTESTANT_F_snail-2 | 2.2632 | 2.7788 | 1.0278 | 0.5129 | 0.0100999 | 1 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | -2.1449 | 23.7375 | 1.2374 | 2.1449 | 0.000609994 | 0.768592 |
| CONTESTANT_B_rabbit-1 | -0.2778 | 22.2036 | 1.2220 | 0.7551 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_eagle-11-2 | -1.6411 | 20.9879 | 1.2099 | 1.6411 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_eagle-11-2 | -1.3578 | 20.6940 | 1.2069 | 1.7079 | 1.99998e-05 | 0.0251997 |
| CONTESTANT_B_rabbit-2 | -0.2952 | 20.3661 | 1.2037 | 0.7926 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_J_rabbit-1 | 0.6276 | 19.9733 | 1.1997 | 0.8338 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_rabbit-1 | 0.2091 | 19.3110 | 1.1931 | 1.1521 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_K_rabbit-1 | 0.4543 | 19.2622 | 1.1926 | 0.8343 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_robot | -1.3985 | 18.6355 | 1.1864 | 1.3985 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_rabbit-2 | 0.7493 | 16.7601 | 1.1676 | 1.1624 | 9.9999e-06 | 0.0125999 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_K_sloth-3 | -2.6938 | 5.4213 | 1.0542 | 2.6938 | 0.00151998 | 1 |
| CONTESTANT_I_sloth-4 | -2.7840 | -0.3427 | 0.9966 | 2.7840 | 0.0593194 | 1 |
| CONTESTANT_K_snail-3 | -2.7970 | 11.3656 | 1.1137 | 2.7970 | 1.99998e-05 | 0.0251997 |
| CONTESTANT_B_sloth-2 | -2.8780 | 6.7320 | 1.0673 | 2.8780 | 0.000529995 | 0.667793 |
| CONTESTANT_B_snail-2 | -2.9326 | 3.9910 | 1.0399 | 2.9326 | 0.00428996 | 1 |

## Full-season contestants

Each row includes all 28 animals for one contestant.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | -0.2464 | 0.0606 | 15 | 2.2346 | -2.5381 | 1.5090 |
| CONTESTANT_B | -0.5368 | -0.2756 | 13 | 2.1591 | -2.9326 | 1.3099 |
| CONTESTANT_C | -0.2511 | -0.4148 | 11 | 4.0861 | -2.5433 | 1.1879 |
| CONTESTANT_D | 0.1105 | -0.0810 | 12 | 2.7181 | -1.5622 | 1.0443 |
| CONTESTANT_E | 1.0717 | 1.0399 | 26 | 2.0842 | -0.5941 | 0.7731 |
| CONTESTANT_F | 1.1580 | 1.3796 | 25 | 2.8488 | -0.6646 | 0.8510 |
| CONTESTANT_I | -0.2250 | -0.3330 | 13 | 2.6980 | -2.7840 | 1.2650 |
| CONTESTANT_J | -0.0955 | -0.0815 | 13 | 3.2800 | -2.5384 | 1.1566 |
| CONTESTANT_K | -0.1782 | 0.0492 | 16 | 2.0925 | -2.7970 | 1.2467 |

## All animal policies

Each row summarizes segment returns for one animal across all full-season contestants.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | -0.4584 | -1.1958 | 2.0718 | -1.7087 |
| eagle-44-6 | 0.1902 | -0.0545 | 1.6055 | -0.5144 |
| eagle-5-1 | -0.0363 | -0.3190 | 2.8488 | -2.1449 |
| eagle-66-9 | 0.2944 | 0.0070 | 1.4523 | -0.2049 |
| eagle-88-12 | 0.4417 | 0.2719 | 1.3707 | 0.0073 |
| koala | 1.0450 | 0.8483 | 1.7004 | 0.3365 |
| meerkat-10 | 0.2987 | -0.0883 | 1.8280 | -0.8796 |
| meerkat-20 | -0.0692 | -0.0479 | 0.6238 | -0.6240 |
| meerkat-30 | 0.7488 | 0.7700 | 1.7382 | -0.1493 |
| meerkat-40 | 0.8835 | 0.8683 | 1.9400 | -0.5941 |
| meerkat-50 | 1.6987 | 1.7986 | 2.7181 | 0.9081 |
| meerkat-60 | 1.5633 | 1.9289 | 2.1886 | 0.3993 |
| meerkat-70 | 1.8518 | 2.0435 | 3.2800 | 0.2438 |
| meerkat-80 | 1.7856 | 1.7009 | 4.0861 | 0.6859 |
| meerkat-90 | 1.5575 | 1.6376 | 2.5054 | -0.1395 |
| rabbit-1 | 0.3540 | 0.6276 | 0.9865 | -1.4392 |
| rabbit-2 | 0.2941 | 0.2058 | 0.8450 | -0.4267 |
| robot | -0.3865 | -0.5766 | 1.7123 | -1.4129 |
| sloth-1 | -0.5800 | -1.0317 | 2.1041 | -2.5890 |
| sloth-2 | -1.1095 | -1.6538 | 2.2873 | -2.8780 |
| sloth-3 | -1.4960 | -2.3022 | 1.5063 | -2.6938 |
| sloth-4 | -1.7962 | -2.3866 | 0.8442 | -2.7840 |
| snail-1 | -0.5614 | -0.9852 | 2.1671 | -2.6175 |
| snail-2 | -1.0713 | -1.4113 | 2.2632 | -2.9326 |
| snail-3 | -1.5049 | -2.2756 | 1.4734 | -2.7970 |
| snail-4 | -1.7919 | -2.4237 | 1.0100 | -2.6447 |
| turtle | -0.3817 | -0.2408 | 0.2317 | -1.1911 |
| whale-shark | 0.7470 | 0.7087 | 1.0810 | 0.4686 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 4.9937 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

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
| CONTESTANT_G_robot | 2026-12-04 | 2026-12-11 | 5 | -0.8707 | 1.1605 | CONTESTANT_A_robot | -0.4921 | 1.7596 | -0.3786 |
| CONTESTANT_G_sloth-1 | 2026-12-04 | 2026-12-11 | 5 | -2.0214 | 2.0214 | CONTESTANT_A_sloth-1 | -1.5608 | 2.1043 | -0.4606 |
| CONTESTANT_G_sloth-2 | 2026-12-04 | 2026-12-11 | 5 | -1.5774 | 1.5774 | CONTESTANT_A_sloth-2 | -2.3731 | 2.8730 | 0.7957 |
| CONTESTANT_G_sloth-3 | 2026-12-04 | 2026-12-11 | 5 | -1.9280 | 2.0804 | CONTESTANT_A_sloth-3 | -2.4009 | 2.7500 | 0.4729 |
| CONTESTANT_G_sloth-4 | 2026-12-04 | 2026-12-11 | 5 | -1.5997 | 1.5997 | CONTESTANT_A_sloth-4 | -2.5356 | 2.8155 | 0.9360 |
| CONTESTANT_G_snail-1 | 2026-12-04 | 2026-12-11 | 5 | -2.0851 | 2.0851 | CONTESTANT_A_snail-1 | -1.5913 | 2.1347 | -0.4938 |
| CONTESTANT_G_snail-2 | 2026-12-04 | 2026-12-11 | 5 | -1.6647 | 1.6647 | CONTESTANT_A_snail-2 | -2.2830 | 2.8673 | 0.6183 |
| CONTESTANT_G_snail-3 | 2026-12-04 | 2026-12-11 | 5 | -1.8053 | 1.9605 | CONTESTANT_A_snail-3 | -2.3430 | 2.6723 | 0.5376 |
| CONTESTANT_G_snail-4 | 2026-12-04 | 2026-12-11 | 5 | -1.8011 | 1.8011 | CONTESTANT_A_snail-4 | -2.5381 | 2.7994 | 0.7370 |
| CONTESTANT_G_rabbit-1 | 2026-12-04 | 2026-12-11 | 5 | -0.2467 | 0.8464 | CONTESTANT_A_rabbit-1 | 0.8204 | 1.3290 | -1.0671 |
| CONTESTANT_G_rabbit-2 | 2026-12-04 | 2026-12-11 | 5 | -0.4917 | 0.5595 | CONTESTANT_A_rabbit-2 | 0.7731 | 1.3084 | -1.2648 |
| CONTESTANT_G_turtle | 2026-12-04 | 2026-12-11 | 5 | -1.9162 | 1.9162 | CONTESTANT_A_turtle | -1.1911 | 1.9212 | -0.7251 |
| CONTESTANT_G_koala | 2026-12-04 | 2026-12-11 | 5 | 1.3940 | 0.8489 | CONTESTANT_A_koala | 1.6040 | 1.1061 | -0.2100 |
| CONTESTANT_G_meerkat-10 | 2026-12-04 | 2026-12-11 | 5 | -0.5879 | 0.5975 | CONTESTANT_A_meerkat-10 | -0.0883 | 0.6282 | -0.4995 |
| CONTESTANT_G_meerkat-20 | 2026-12-04 | 2026-12-11 | 5 | 0.1268 | 0.4762 | CONTESTANT_A_meerkat-20 | -0.4681 | 0.9230 | 0.5949 |
| CONTESTANT_G_meerkat-30 | 2026-12-04 | 2026-12-11 | 5 | 0.9419 | 0.7870 | CONTESTANT_A_meerkat-30 | 0.6622 | 0.6580 | 0.2797 |
| CONTESTANT_G_meerkat-40 | 2026-12-04 | 2026-12-11 | 5 | 0.1991 | 0.9348 | CONTESTANT_A_meerkat-40 | 0.5822 | 0.5835 | -0.3832 |
| CONTESTANT_G_meerkat-50 | 2026-12-04 | 2026-12-11 | 5 | 1.8349 | 0.5326 | CONTESTANT_A_meerkat-50 | 2.0802 | 0.2869 | -0.2453 |
| CONTESTANT_G_meerkat-60 | 2026-12-04 | 2026-12-11 | 5 | 2.8692 | 0.4752 | CONTESTANT_A_meerkat-60 | 1.0571 | 0.7531 | 1.8121 |
| CONTESTANT_G_meerkat-70 | 2026-12-04 | 2026-12-11 | 5 | 0.7516 | 0.3711 | CONTESTANT_A_meerkat-70 | 2.2346 | 0.6609 | -1.4830 |
| CONTESTANT_G_meerkat-80 | 2026-12-04 | 2026-12-11 | 5 | 1.9277 | 0.6443 | CONTESTANT_A_meerkat-80 | 1.4731 | 0.7290 | 0.4546 |
| CONTESTANT_G_meerkat-90 | 2026-12-04 | 2026-12-11 | 5 | 0.3800 | 0.7253 | CONTESTANT_A_meerkat-90 | 1.6376 | 0.8104 | -1.2576 |
| CONTESTANT_G_eagle-5-1 | 2026-12-04 | 2026-12-11 | 5 | -2.4623 | 3.0021 | CONTESTANT_A_eagle-5-1 | 0.0118 | 3.0039 | -2.4742 |
| CONTESTANT_G_eagle-11-2 | 2026-12-04 | 2026-12-11 | 5 | -1.8326 | 2.4488 | CONTESTANT_A_eagle-11-2 | -1.1958 | 2.1369 | -0.6369 |
| CONTESTANT_G_eagle-44-6 | 2026-12-04 | 2026-12-11 | 5 | -0.0351 | 0.7605 | CONTESTANT_A_eagle-44-6 | 0.1095 | 0.8990 | -0.1446 |
| CONTESTANT_G_eagle-66-9 | 2026-12-04 | 2026-12-11 | 5 | -0.0639 | 0.5587 | CONTESTANT_A_eagle-66-9 | 0.2107 | 0.7745 | -0.2746 |
| CONTESTANT_G_eagle-88-12 | 2026-12-04 | 2026-12-11 | 5 | 0.2420 | 0.5183 | CONTESTANT_A_eagle-88-12 | 0.4373 | 0.5009 | -0.1953 |
| CONTESTANT_G_whale-shark | 2026-12-04 | 2026-12-11 | 5 | 0.5687 | 0.3495 | CONTESTANT_A_whale-shark | 0.4686 | 0.4633 | 0.1001 |
| CONTESTANT_H_robot | 2026-12-04 | 2026-12-11 | 5 | -0.1620 | 1.0110 | CONTESTANT_G_robot | -0.8707 | 1.1605 | 0.7087 |
| CONTESTANT_H_sloth-1 | 2026-12-04 | 2026-12-11 | 5 | -0.7687 | 1.3839 | CONTESTANT_G_sloth-1 | -2.0214 | 2.0214 | 1.2527 |
| CONTESTANT_H_sloth-2 | 2026-12-04 | 2026-12-11 | 5 | -1.4643 | 1.4643 | CONTESTANT_G_sloth-2 | -1.5774 | 1.5774 | 0.1131 |
| CONTESTANT_H_sloth-3 | 2026-12-04 | 2026-12-11 | 5 | -2.1876 | 2.1876 | CONTESTANT_G_sloth-3 | -1.9280 | 2.0804 | -0.2596 |
| CONTESTANT_H_sloth-4 | 2026-12-04 | 2026-12-11 | 5 | -1.8196 | 1.8196 | CONTESTANT_G_sloth-4 | -1.5997 | 1.5997 | -0.2199 |
| CONTESTANT_H_snail-1 | 2026-12-04 | 2026-12-11 | 5 | -0.8008 | 1.3927 | CONTESTANT_G_snail-1 | -2.0851 | 2.0851 | 1.2843 |
| CONTESTANT_H_snail-2 | 2026-12-04 | 2026-12-11 | 5 | -1.8138 | 1.8138 | CONTESTANT_G_snail-2 | -1.6647 | 1.6647 | -0.1491 |
| CONTESTANT_H_snail-3 | 2026-12-04 | 2026-12-11 | 5 | -2.0658 | 2.0658 | CONTESTANT_G_snail-3 | -1.8053 | 1.9605 | -0.2605 |
| CONTESTANT_H_snail-4 | 2026-12-04 | 2026-12-11 | 5 | -1.8117 | 1.8117 | CONTESTANT_G_snail-4 | -1.8011 | 1.8011 | -0.0106 |
| CONTESTANT_H_rabbit-1 | 2026-12-04 | 2026-12-11 | 5 | 0.2857 | 0.5963 | CONTESTANT_G_rabbit-1 | -0.2467 | 0.8464 | 0.5324 |
| CONTESTANT_H_rabbit-2 | 2026-12-04 | 2026-12-11 | 5 | 0.2628 | 0.3543 | CONTESTANT_G_rabbit-2 | -0.4917 | 0.5595 | 0.7546 |
| CONTESTANT_H_turtle | 2026-12-04 | 2026-12-11 | 5 | -1.6575 | 1.7572 | CONTESTANT_G_turtle | -1.9162 | 1.9162 | 0.2587 |
| CONTESTANT_H_koala | 2026-12-04 | 2026-12-11 | 5 | 0.1964 | 1.3884 | CONTESTANT_G_koala | 1.3940 | 0.8489 | -1.1976 |
| CONTESTANT_H_meerkat-10 | 2026-12-04 | 2026-12-11 | 5 | -0.9717 | 1.2156 | CONTESTANT_G_meerkat-10 | -0.5879 | 0.5975 | -0.3838 |
| CONTESTANT_H_meerkat-20 | 2026-12-04 | 2026-12-11 | 5 | 0.7895 | 0.5825 | CONTESTANT_G_meerkat-20 | 0.1268 | 0.4762 | 0.6627 |
| CONTESTANT_H_meerkat-30 | 2026-12-04 | 2026-12-11 | 5 | 1.2665 | 0.1214 | CONTESTANT_G_meerkat-30 | 0.9419 | 0.7870 | 0.3246 |
| CONTESTANT_H_meerkat-40 | 2026-12-04 | 2026-12-11 | 5 | 0.4962 | 0.4818 | CONTESTANT_G_meerkat-40 | 0.1991 | 0.9348 | 0.2971 |
| CONTESTANT_H_meerkat-50 | 2026-12-04 | 2026-12-11 | 5 | 1.0286 | 0.2531 | CONTESTANT_G_meerkat-50 | 1.8349 | 0.5326 | -0.8064 |
| CONTESTANT_H_meerkat-60 | 2026-12-04 | 2026-12-11 | 5 | 1.1239 | 1.0494 | CONTESTANT_G_meerkat-60 | 2.8692 | 0.4752 | -1.7454 |
| CONTESTANT_H_meerkat-70 | 2026-12-04 | 2026-12-11 | 5 | 0.9136 | 0.7537 | CONTESTANT_G_meerkat-70 | 0.7516 | 0.3711 | 0.1620 |
| CONTESTANT_H_meerkat-80 | 2026-12-04 | 2026-12-11 | 5 | 0.7880 | 1.4319 | CONTESTANT_G_meerkat-80 | 1.9277 | 0.6443 | -1.1397 |
| CONTESTANT_H_meerkat-90 | 2026-12-04 | 2026-12-11 | 5 | 1.2721 | 1.3035 | CONTESTANT_G_meerkat-90 | 0.3800 | 0.7253 | 0.8922 |
| CONTESTANT_H_eagle-5-1 | 2026-12-04 | 2026-12-11 | 5 | 1.4694 | 2.4970 | CONTESTANT_G_eagle-5-1 | -2.4623 | 3.0021 | 3.9317 |
| CONTESTANT_H_eagle-11-2 | 2026-12-04 | 2026-12-11 | 5 | -1.1589 | 2.2128 | CONTESTANT_G_eagle-11-2 | -1.8326 | 2.4488 | 0.6737 |
| CONTESTANT_H_eagle-44-6 | 2026-12-04 | 2026-12-11 | 5 | 0.1293 | 0.8292 | CONTESTANT_G_eagle-44-6 | -0.0351 | 0.7605 | 0.1644 |
| CONTESTANT_H_eagle-66-9 | 2026-12-04 | 2026-12-11 | 5 | 0.0490 | 0.6470 | CONTESTANT_G_eagle-66-9 | -0.0639 | 0.5587 | 0.1128 |
| CONTESTANT_H_eagle-88-12 | 2026-12-04 | 2026-12-11 | 5 | 0.2453 | 0.5405 | CONTESTANT_G_eagle-88-12 | 0.2420 | 0.5183 | 0.0033 |
| CONTESTANT_H_whale-shark | 2026-12-04 | 2026-12-11 | 5 | 0.5412 | 0.3867 | CONTESTANT_G_whale-shark | 0.5687 | 0.3495 | -0.0275 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-12-11 | 45 | 0.8351 | 7.2491 | CONTESTANT_A_robot | -4.5387 | 11.5800 | 5.3738 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-12-11 | 45 | -0.8380 | 6.5359 | CONTESTANT_A_sloth-1 | -2.8620 | 10.3958 | 2.0240 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-12-11 | 45 | -4.2268 | 6.9241 | CONTESTANT_A_sloth-2 | -6.4374 | 9.9462 | 2.2106 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-12-11 | 45 | -1.7600 | 6.2288 | CONTESTANT_A_sloth-3 | -2.2394 | 7.0696 | 0.4794 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-12-11 | 45 | -4.1234 | 5.5199 | CONTESTANT_A_sloth-4 | -5.1612 | 7.1747 | 1.0378 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-12-11 | 45 | -1.2067 | 6.6099 | CONTESTANT_A_snail-1 | -2.7510 | 10.3086 | 1.5443 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-12-11 | 45 | -4.1565 | 6.8054 | CONTESTANT_A_snail-2 | -5.6680 | 9.4807 | 1.5114 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-12-11 | 45 | -1.6750 | 6.0334 | CONTESTANT_A_snail-3 | -2.3446 | 6.7642 | 0.6696 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-12-11 | 45 | -3.3721 | 5.6050 | CONTESTANT_A_snail-4 | -5.2416 | 7.2500 | 1.8695 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-12-11 | 45 | -9.7116 | 12.4071 | CONTESTANT_A_rabbit-1 | -1.4196 | 12.6664 | -8.2920 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-12-11 | 45 | -9.2660 | 11.8700 | CONTESTANT_A_rabbit-2 | 0.0655 | 12.6980 | -9.3315 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-12-11 | 45 | -12.8642 | 17.6157 | CONTESTANT_A_turtle | -17.1293 | 21.7313 | 4.2651 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-12-11 | 45 | -8.6596 | 12.8398 | CONTESTANT_A_koala | -7.8820 | 13.6078 | -0.7776 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-12-11 | 45 | 3.1721 | 2.7463 | CONTESTANT_A_meerkat-10 | 1.2484 | 4.1756 | 1.9237 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-12-11 | 45 | 4.2973 | 3.0861 | CONTESTANT_A_meerkat-20 | 3.6174 | 2.4347 | 0.6799 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-12-11 | 45 | 1.3544 | 3.2902 | CONTESTANT_A_meerkat-30 | 0.5433 | 4.2684 | 0.8111 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-12-11 | 45 | 2.7041 | 2.2313 | CONTESTANT_A_meerkat-40 | 2.2708 | 3.0262 | 0.4334 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-12-11 | 45 | -2.3924 | 4.8999 | CONTESTANT_A_meerkat-50 | -0.9976 | 3.5049 | -1.3947 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-12-11 | 45 | -5.6133 | 9.1638 | CONTESTANT_A_meerkat-60 | -3.1739 | 5.5113 | -2.4394 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-12-11 | 45 | -11.1840 | 15.4630 | CONTESTANT_A_meerkat-70 | -4.8185 | 9.0786 | -6.3655 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-12-11 | 45 | -4.7372 | 10.8802 | CONTESTANT_A_meerkat-80 | -6.8124 | 11.0934 | 2.0752 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-12-11 | 45 | -7.4999 | 11.5427 | CONTESTANT_A_meerkat-90 | -8.5261 | 13.6381 | 1.0262 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-12-11 | 45 | -0.4430 | 15.1785 | CONTESTANT_A_eagle-5-1 | -26.9705 | 35.9263 | 26.5275 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-12-11 | 45 | -7.4188 | 14.3923 | CONTESTANT_A_eagle-11-2 | -15.8898 | 25.3248 | 8.4711 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-12-11 | 45 | 1.3572 | 4.6943 | CONTESTANT_A_eagle-44-6 | -0.8679 | 7.3507 | 2.2251 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-12-11 | 45 | 1.0543 | 4.0042 | CONTESTANT_A_eagle-66-9 | 1.0796 | 5.5510 | -0.0253 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-12-11 | 45 | 1.5298 | 2.1388 | CONTESTANT_A_eagle-88-12 | -0.5856 | 4.6005 | 2.1154 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-12-11 | 45 | -0.0539 | 2.5089 | CONTESTANT_A_whale-shark | -1.5185 | 3.5043 | 1.4645 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-12-11 | 30 | -0.2789 | 7.8425 | CONTESTANT_G_robot | 1.4876 | 7.2491 | -1.7665 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-12-11 | 30 | -1.1760 | 7.4306 | CONTESTANT_G_sloth-1 | -0.1445 | 6.5359 | -1.0315 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-12-11 | 30 | -1.7510 | 6.8985 | CONTESTANT_G_sloth-2 | -3.2734 | 6.9241 | 1.5224 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-12-11 | 30 | -0.4604 | 6.4839 | CONTESTANT_G_sloth-3 | 0.2325 | 6.2288 | -0.6929 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-12-11 | 30 | 0.7629 | 4.4258 | CONTESTANT_G_sloth-4 | 1.1405 | 4.2435 | -0.3776 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-12-11 | 30 | -1.3882 | 7.4843 | CONTESTANT_G_snail-1 | -0.4192 | 6.6099 | -0.9690 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-12-11 | 30 | -1.5696 | 7.0923 | CONTESTANT_G_snail-2 | -3.3184 | 6.8054 | 1.7488 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-12-11 | 30 | -0.2815 | 6.2912 | CONTESTANT_G_snail-3 | 0.4533 | 6.0334 | -0.7348 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-12-11 | 30 | 1.6650 | 4.4146 | CONTESTANT_G_snail-4 | 2.0786 | 4.6006 | -0.4136 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-12-11 | 30 | 0.7258 | 7.3254 | CONTESTANT_G_rabbit-1 | -3.5770 | 9.3506 | 4.3028 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-12-11 | 30 | 1.6325 | 6.7687 | CONTESTANT_G_rabbit-2 | -3.3362 | 9.1025 | 4.9687 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-12-11 | 30 | -4.2396 | 10.2404 | CONTESTANT_G_turtle | -2.2273 | 10.6537 | -2.0124 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-12-11 | 30 | 0.0106 | 11.2055 | CONTESTANT_G_koala | -0.6435 | 10.9062 | 0.6542 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-12-11 | 30 | 1.5190 | 2.8575 | CONTESTANT_G_meerkat-10 | 1.7226 | 2.7463 | -0.2036 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-12-11 | 30 | 1.9552 | 2.5219 | CONTESTANT_G_meerkat-20 | 2.8012 | 1.7412 | -0.8460 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-12-11 | 30 | 3.1425 | 2.1042 | CONTESTANT_G_meerkat-30 | 2.3464 | 2.0888 | 0.7961 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-12-11 | 30 | 3.1201 | 2.0618 | CONTESTANT_G_meerkat-40 | 2.4057 | 2.2313 | 0.7145 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-12-11 | 30 | 1.4640 | 5.9164 | CONTESTANT_G_meerkat-50 | 0.8422 | 4.8999 | 0.6218 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-12-11 | 30 | -0.9066 | 6.6243 | CONTESTANT_G_meerkat-60 | -1.3900 | 7.3568 | 0.4834 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-12-11 | 30 | -0.1653 | 10.5330 | CONTESTANT_G_meerkat-70 | -1.3212 | 11.0174 | 1.1559 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-12-11 | 30 | 1.4303 | 8.3683 | CONTESTANT_G_meerkat-80 | 2.0921 | 9.7375 | -0.6619 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-12-11 | 30 | -1.5835 | 12.5372 | CONTESTANT_G_meerkat-90 | -1.1389 | 10.6042 | -0.4446 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-12-11 | 30 | -0.8493 | 9.6787 | CONTESTANT_G_eagle-5-1 | -0.1856 | 15.1785 | -0.6636 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-12-11 | 30 | -4.1670 | 11.1665 | CONTESTANT_G_eagle-11-2 | -4.8023 | 12.6534 | 0.6353 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-12-11 | 30 | -0.0754 | 5.0002 | CONTESTANT_G_eagle-44-6 | 0.3805 | 4.6943 | -0.4559 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-12-11 | 30 | 0.1463 | 4.5768 | CONTESTANT_G_eagle-66-9 | 0.9183 | 4.0042 | -0.7720 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-12-11 | 30 | 0.0840 | 2.7661 | CONTESTANT_G_eagle-88-12 | 0.8322 | 2.1388 | -0.7481 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-12-11 | 30 | 0.2158 | 3.0536 | CONTESTANT_G_whale-shark | 0.6831 | 2.5089 | -0.4673 |

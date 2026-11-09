# Episode 18 — Weekly review through 2026-11-06

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-10-30; cutoff: 2026-11-06. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment.

## ⚡ TL;DR

- 2026-10-30 → 2026-11-06: 5 return sessions, 6 NAV observations including the reporting anchor; 1 scheduled rebalance.
- Period leader CONTESTANT_A_meerkat-90: +5.4885%; end NAV 0.877640.
- Cumulative leader CONTESTANT_B_eagle-5-1: +17.0052%; end NAV 1.170052.
- 142/168 full-season contestant paths gained during this segment; median path return +1.4044%.
- Market index segment return +1.7258%; end normalized NAV 0.837286.
- Taotie +1.1181% for the segment, end NAV 1.011126; Ghost scenario +2.3480%, NAV 0.954241.
- Cumulative leader raw p=0.00416996, Bonferroni p=1; N=100,000 per matched random spec.
- At this cutoff: 67/168 full-season paths with raw p<0.05 and 26/168 with Bonferroni p<0.05 in this pool, within the visible 840-item family.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_meerkat-90 | 5.4885 | -12.2360 | 0.8776 | 1.4111 | 0.98256 | 1 |
| CONTESTANT_C_meerkat-90 | 5.4177 | -11.9820 | 0.8802 | 1.2141 | 0.97967 | 1 |
| CONTESTANT_E_eagle-5-1 | 5.3617 | 4.2682 | 1.0427 | 0.8243 | 0.113839 | 1 |
| CONTESTANT_A_koala | 5.0337 | -21.3547 | 0.7865 | 1.4461 | 0.99999 | 1 |
| CONTESTANT_D_koala | 5.0130 | -25.6326 | 0.7437 | 1.6346 | 1 | 1 |
| CONTESTANT_B_meerkat-70 | 4.8817 | -3.6997 | 0.9630 | 1.3827 | 0.430306 | 1 |
| CONTESTANT_C_meerkat-60 | 4.7752 | -2.1744 | 0.9783 | 1.2884 | 0.280627 | 1 |
| CONTESTANT_C_meerkat-80 | 4.7449 | -15.8655 | 0.8413 | 0.8873 | 0.99897 | 1 |
| CONTESTANT_B_meerkat-80 | 4.4705 | -8.9932 | 0.9101 | 1.4476 | 0.895551 | 1 |
| CONTESTANT_C_meerkat-70 | 4.3030 | -11.5698 | 0.8843 | 1.1177 | 0.97351 | 1 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | -0.0031 | 17.0052 | 1.1701 | 1.3279 | 0.00416996 | 1 |
| CONTESTANT_B_rabbit-1 | -0.8214 | 14.8237 | 1.1482 | 2.6498 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-11-2 | 0.6379 | 13.5984 | 1.1360 | 0.6190 | 0.000369996 | 0.310797 |
| CONTESTANT_B_robot | -0.0656 | 13.1551 | 1.1316 | 0.7119 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-11-2 | 0.7433 | 13.0363 | 1.1304 | 1.0801 | 0.000519995 | 0.436796 |
| CONTESTANT_B_eagle-44-6 | -0.8397 | 12.9349 | 1.1293 | 0.9604 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-2 | -0.7075 | 12.9033 | 1.1290 | 3.6991 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-1 | -0.6689 | 12.8974 | 1.1290 | 2.8233 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_meerkat-20 | 2.2257 | 12.8671 | 1.1287 | 0.1002 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_meerkat-20 | 0.4706 | 12.7504 | 1.1275 | 0.4072 | 9.9999e-06 | 0.00839992 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_snail-3 | -1.4841 | -6.8848 | 0.9312 | 1.9245 | 0.752552 | 1 |
| CONTESTANT_D_sloth-3 | -1.4879 | -5.5417 | 0.9446 | 1.9299 | 0.625004 | 1 |
| CONTESTANT_C_eagle-5-1 | -2.2501 | 8.6907 | 1.0869 | 5.1814 | 0.0430096 | 1 |
| CONTESTANT_A_eagle-11-2 | -4.2276 | -6.3894 | 0.9361 | 6.0991 | 0.581104 | 1 |
| CONTESTANT_A_eagle-5-1 | -10.0136 | -20.0778 | 0.7992 | 10.1107 | 0.95525 | 1 |

## Six full-season contestants: A–F

Each row includes all 28 animals; no selection of winning combinations. Later entrants are reported separately below.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | 0.9488 | 1.0237 | 22 | 5.4885 | -10.0136 | 1.8114 |
| CONTESTANT_B | 1.1232 | 0.5460 | 20 | 4.8817 | -0.8397 | 1.0366 |
| CONTESTANT_C | 1.4012 | 0.8879 | 21 | 5.4177 | -2.2501 | 1.0671 |
| CONTESTANT_D | 1.2019 | 0.6402 | 24 | 5.0130 | -1.4879 | 1.0136 |
| CONTESTANT_E | 2.3352 | 2.1787 | 28 | 5.3617 | 0.5582 | 0.9092 |
| CONTESTANT_F | 2.0265 | 1.9619 | 27 | 4.0413 | -0.1616 | 0.7580 |

## All animal policies

Each row summarizes segment returns across the six full-season contestants; the range describes contestant-policy interaction.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | 0.4673 | 1.1372 | 2.4938 | -4.2276 |
| eagle-44-6 | 0.4120 | 0.3894 | 2.1186 | -0.8397 |
| eagle-5-1 | -0.5550 | 0.2817 | 5.3617 | -10.0136 |
| eagle-66-9 | 1.0497 | 0.8893 | 1.9069 | 0.5342 |
| eagle-88-12 | 1.3396 | 1.0241 | 2.2387 | 0.7912 |
| koala | 4.1144 | 3.9498 | 5.0337 | 3.1640 |
| meerkat-10 | 0.8259 | 0.7083 | 2.1438 | -0.7339 |
| meerkat-20 | 1.0480 | 0.3582 | 3.7547 | -0.2471 |
| meerkat-30 | 0.8261 | 0.6548 | 1.7708 | 0.2914 |
| meerkat-40 | 2.5973 | 2.5483 | 3.2624 | 1.9841 |
| meerkat-50 | 3.3638 | 3.3921 | 3.9015 | 2.6236 |
| meerkat-60 | 3.2675 | 2.9622 | 4.7752 | 2.7448 |
| meerkat-70 | 3.3379 | 3.5972 | 4.8817 | 1.7010 |
| meerkat-80 | 3.8007 | 4.0633 | 4.7449 | 2.0168 |
| meerkat-90 | 3.8404 | 3.6072 | 5.4885 | 1.7003 |
| rabbit-1 | 0.6318 | 0.4012 | 2.4380 | -0.8214 |
| rabbit-2 | 0.6172 | 0.5059 | 2.3947 | -0.7075 |
| robot | 0.1072 | 0.3022 | 0.8636 | -1.2673 |
| sloth-1 | 1.1179 | 1.0053 | 2.6660 | 0.0970 |
| sloth-2 | 1.2631 | 0.7485 | 3.0102 | -0.1321 |
| sloth-3 | 0.6780 | 1.2485 | 2.0509 | -1.4879 |
| sloth-4 | 0.9467 | 0.8405 | 2.3655 | -0.1741 |
| snail-1 | 1.0969 | 0.9897 | 2.6512 | 0.1246 |
| snail-2 | 1.2325 | 0.7867 | 3.0492 | -0.5095 |
| snail-3 | 0.7017 | 1.2752 | 2.0571 | -1.4841 |
| snail-4 | 0.9486 | 0.8174 | 2.4330 | -0.1190 |
| turtle | 1.0125 | 0.8465 | 2.4177 | -0.2505 |
| whale-shark | 2.0816 | 1.9936 | 2.7247 | 1.6320 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 15.3753 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

Contestant averages describe consistency across animals; the best row describes realized performance in this window. Pool membership, fees, lots, cash exposure and signal cross-sections all contribute to differences across environments. The results do not identify a single macro cause or disclose contestant architecture.

## Random-control and execution contract

Matching uses TopK/DropN only: ten random specifications and one deterministic passive reference. Delay, warm/cold starts, inversion and percentile selection do not introduce extra species. The p values above test cumulative returns from inception, not segment returns. The upper tail includes ties: p=(k+1)/(N+1). At N=100,000, minimum p is 9.9999e-06, never zero. Bonferroni/Holm/BH/BY are stored separately. The 840-item raw threshold is 5.952381e-05, with strict inequality; at the formal count, up to four exceedances can pass Bonferroni. The same monkeys retain cash and positions across weeks; actual daily NAV and pointwise quantiles are saved, while weekly settlements define reporting segments. Earlier cutoffs and repeated daily or weekly reviews are descriptive monitoring. Correction does not cover all historical windows jointly or hidden prior research selection. Monte Carlo intervals measure simulation tail uncertainty and add no market history.

Execution requires finite positive same-day quotes; missing-price sells retain the position. Valuation may carry the last valid close with stale-mark counts. Pool membership is separate from affordability. Decision-close intent is frozen before Monday execution. Taotie uses a 1.0 standard-account capital ratio and the same allocation policy. Ghost is a capital-granularity scenario, not a costless equal-weight index. Turnover is gross buys plus gross sells divided by starting assets.

This remains daily-bar research: full-day volume is a retrospective tradability proxy. Complete verified corporate-action, opening direction-limit and capacity data are unavailable. Factor changes are not guessed into dividend payments, and adjusted prices are not mixed with unchanged nominal shares to claim a total-return repair. Strict execution fails its preflight without required coverage.

## Observation participants: reporting and since-entry comparisons

These paths are excluded from full-season standings and the 840-item tests. The declared source participant is used as the reference when available, with the same animal and identical close anchors. Differences are observation returns minus reference returns in percentage points. Each window uses its own NAV ratio; the segment return difference is not the change in a cumulative gap. No inherited random-control p value is assigned. All animals remain visible, and variants are not independent market samples. Inherited signal queues can leave delayed animals temporarily equal to their source; this does not identify long-term retraining benefits.

CONTESTANT_G is a retrained branch of CONTESTANT_A.

CONTESTANT_H is a retrained branch of CONTESTANT_G.

### Reporting segment

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-30 | 2026-11-06 | 5 | 0.2416 | 2.0124 | CONTESTANT_A_robot | -1.2673 | 2.7583 | 1.5090 |
| CONTESTANT_G_sloth-1 | 2026-10-30 | 2026-11-06 | 5 | 0.4195 | 0.8979 | CONTESTANT_A_sloth-1 | 0.9756 | 2.2654 | -0.5561 |
| CONTESTANT_G_sloth-2 | 2026-10-30 | 2026-11-06 | 5 | 1.1105 | 0.6348 | CONTESTANT_A_sloth-2 | 0.8867 | 1.5940 | 0.2238 |
| CONTESTANT_G_sloth-3 | 2026-10-30 | 2026-11-06 | 5 | 1.8117 | 0.5648 | CONTESTANT_A_sloth-3 | 1.4995 | 0.3538 | 0.3121 |
| CONTESTANT_G_sloth-4 | 2026-10-30 | 2026-11-06 | 5 | 2.3655 | 0.3327 | CONTESTANT_A_sloth-4 | 2.3655 | 0.3327 | -0.0000 |
| CONTESTANT_G_snail-1 | 2026-10-30 | 2026-11-06 | 5 | 0.3717 | 0.9065 | CONTESTANT_A_snail-1 | 0.9886 | 2.2109 | -0.6169 |
| CONTESTANT_G_snail-2 | 2026-10-30 | 2026-11-06 | 5 | 1.0832 | 0.6402 | CONTESTANT_A_snail-2 | 0.9704 | 1.4421 | 0.1128 |
| CONTESTANT_G_snail-3 | 2026-10-30 | 2026-11-06 | 5 | 1.8853 | 0.5683 | CONTESTANT_A_snail-3 | 1.5658 | 0.3546 | 0.3196 |
| CONTESTANT_G_snail-4 | 2026-10-30 | 2026-11-06 | 5 | 2.4330 | 0.2803 | CONTESTANT_A_snail-4 | 2.4330 | 0.2803 | 0.0000 |
| CONTESTANT_G_rabbit-1 | 2026-10-30 | 2026-11-06 | 5 | -0.8525 | 4.1871 | CONTESTANT_A_rabbit-1 | 0.2442 | 3.9885 | -1.0967 |
| CONTESTANT_G_rabbit-2 | 2026-10-30 | 2026-11-06 | 5 | -0.2688 | 3.9576 | CONTESTANT_A_rabbit-2 | -0.1663 | 4.2743 | -0.1025 |
| CONTESTANT_G_turtle | 2026-10-30 | 2026-11-06 | 5 | 0.9470 | 2.4327 | CONTESTANT_A_turtle | -0.2505 | 3.1333 | 1.1975 |
| CONTESTANT_G_koala | 2026-10-30 | 2026-11-06 | 5 | 4.9506 | 1.3764 | CONTESTANT_A_koala | 5.0337 | 1.4461 | -0.0831 |
| CONTESTANT_G_meerkat-10 | 2026-10-30 | 2026-11-06 | 5 | 0.9657 | 0.9505 | CONTESTANT_A_meerkat-10 | 0.0560 | 1.4253 | 0.9097 |
| CONTESTANT_G_meerkat-20 | 2026-10-30 | 2026-11-06 | 5 | 1.2970 | 0.3930 | CONTESTANT_A_meerkat-20 | 0.2459 | 1.0281 | 1.0511 |
| CONTESTANT_G_meerkat-30 | 2026-10-30 | 2026-11-06 | 5 | 2.3914 | 0.0000 | CONTESTANT_A_meerkat-30 | 0.5230 | 0.3959 | 1.8684 |
| CONTESTANT_G_meerkat-40 | 2026-10-30 | 2026-11-06 | 5 | 2.2023 | 0.0602 | CONTESTANT_A_meerkat-40 | 1.9841 | 0.0999 | 0.2182 |
| CONTESTANT_G_meerkat-50 | 2026-10-30 | 2026-11-06 | 5 | 3.2233 | 0.6661 | CONTESTANT_A_meerkat-50 | 2.6236 | 0.3984 | 0.5997 |
| CONTESTANT_G_meerkat-60 | 2026-10-30 | 2026-11-06 | 5 | 1.5287 | 0.8865 | CONTESTANT_A_meerkat-60 | 3.0346 | 0.4496 | -1.5059 |
| CONTESTANT_G_meerkat-70 | 2026-10-30 | 2026-11-06 | 5 | 4.2313 | 1.2532 | CONTESTANT_A_meerkat-70 | 4.2234 | 0.8519 | 0.0079 |
| CONTESTANT_G_meerkat-80 | 2026-10-30 | 2026-11-06 | 5 | 4.7931 | 0.9630 | CONTESTANT_A_meerkat-80 | 4.2928 | 0.9385 | 0.5004 |
| CONTESTANT_G_meerkat-90 | 2026-10-30 | 2026-11-06 | 5 | 4.5886 | 1.1026 | CONTESTANT_A_meerkat-90 | 5.4885 | 1.4111 | -0.8999 |
| CONTESTANT_G_eagle-5-1 | 2026-10-30 | 2026-11-06 | 5 | 1.1428 | 2.3883 | CONTESTANT_A_eagle-5-1 | -10.0136 | 10.1107 | 11.1563 |
| CONTESTANT_G_eagle-11-2 | 2026-10-30 | 2026-11-06 | 5 | -2.3885 | 4.8893 | CONTESTANT_A_eagle-11-2 | -4.2276 | 6.0991 | 1.8391 |
| CONTESTANT_G_eagle-44-6 | 2026-10-30 | 2026-11-06 | 5 | -0.0272 | 1.0138 | CONTESTANT_A_eagle-44-6 | -0.8047 | 1.5313 | 0.7776 |
| CONTESTANT_G_eagle-66-9 | 2026-10-30 | 2026-11-06 | 5 | 1.6750 | 0.5820 | CONTESTANT_A_eagle-66-9 | 1.0588 | 0.6933 | 0.6163 |
| CONTESTANT_G_eagle-88-12 | 2026-10-30 | 2026-11-06 | 5 | 1.4073 | 0.3882 | CONTESTANT_A_eagle-88-12 | 1.1563 | 0.5703 | 0.2510 |
| CONTESTANT_G_whale-shark | 2026-10-30 | 2026-11-06 | 5 | 1.9198 | 0.1334 | CONTESTANT_A_whale-shark | 1.6477 | 0.2809 | 0.2721 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-11-06 | 5 | -0.4629 | 1.9776 | CONTESTANT_G_robot | 0.2416 | 2.0124 | -0.7046 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-11-06 | 5 | 0.4195 | 0.8979 | CONTESTANT_G_sloth-1 | 0.4195 | 0.8979 | 0.0000 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-11-06 | 5 | 1.1105 | 0.6348 | CONTESTANT_G_sloth-2 | 1.1105 | 0.6348 | 0.0000 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-11-06 | 5 | 1.8117 | 0.5648 | CONTESTANT_G_sloth-3 | 1.8117 | 0.5648 | 0.0000 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-11-06 | 5 | 2.3655 | 0.3327 | CONTESTANT_G_sloth-4 | 2.3655 | 0.3327 | 0.0000 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-11-06 | 5 | 0.3717 | 0.9065 | CONTESTANT_G_snail-1 | 0.3717 | 0.9065 | -0.0000 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-11-06 | 5 | 1.0832 | 0.6402 | CONTESTANT_G_snail-2 | 1.0832 | 0.6402 | 0.0000 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-11-06 | 5 | 1.8853 | 0.5683 | CONTESTANT_G_snail-3 | 1.8853 | 0.5683 | 0.0000 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-11-06 | 5 | 2.4330 | 0.2803 | CONTESTANT_G_snail-4 | 2.4330 | 0.2803 | -0.0000 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-11-06 | 5 | 1.1120 | 2.3220 | CONTESTANT_G_rabbit-1 | -0.8525 | 4.1871 | 1.9645 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-11-06 | 5 | 1.1324 | 2.3237 | CONTESTANT_G_rabbit-2 | -0.2688 | 3.9576 | 1.4012 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-11-06 | 5 | -0.2220 | 2.5402 | CONTESTANT_G_turtle | 0.9470 | 2.4327 | -1.1690 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-11-06 | 5 | 5.4352 | 1.5933 | CONTESTANT_G_koala | 4.9506 | 1.3764 | 0.4847 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-11-06 | 5 | 1.7846 | 0.1438 | CONTESTANT_G_meerkat-10 | 0.9657 | 0.9505 | 0.8189 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-11-06 | 5 | 1.7738 | 0.6479 | CONTESTANT_G_meerkat-20 | 1.2970 | 0.3930 | 0.4768 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-11-06 | 5 | 2.5176 | 0.0000 | CONTESTANT_G_meerkat-30 | 2.3914 | 0.0000 | 0.1261 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-11-06 | 5 | 2.0282 | 0.0617 | CONTESTANT_G_meerkat-40 | 2.2023 | 0.0602 | -0.1741 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-11-06 | 5 | 3.7818 | 0.4585 | CONTESTANT_G_meerkat-50 | 3.2233 | 0.6661 | 0.5585 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-11-06 | 5 | 2.7486 | 0.6169 | CONTESTANT_G_meerkat-60 | 1.5287 | 0.8865 | 1.2199 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-11-06 | 5 | 4.4160 | 1.3700 | CONTESTANT_G_meerkat-70 | 4.2313 | 1.2532 | 0.1847 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-11-06 | 5 | 3.7765 | 1.0821 | CONTESTANT_G_meerkat-80 | 4.7931 | 0.9630 | -1.0166 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-11-06 | 5 | 4.2991 | 1.4194 | CONTESTANT_G_meerkat-90 | 4.5886 | 1.1026 | -0.2895 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-11-06 | 5 | 0.6841 | 3.0078 | CONTESTANT_G_eagle-5-1 | 1.1428 | 2.3883 | -0.4587 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-11-06 | 5 | -3.1080 | 5.1868 | CONTESTANT_G_eagle-11-2 | -2.3885 | 4.8893 | -0.7196 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-11-06 | 5 | -0.2692 | 0.9357 | CONTESTANT_G_eagle-44-6 | -0.0272 | 1.0138 | -0.2420 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-11-06 | 5 | 1.7675 | 0.4945 | CONTESTANT_G_eagle-66-9 | 1.6750 | 0.5820 | 0.0924 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-11-06 | 5 | 1.3731 | 0.4245 | CONTESTANT_G_eagle-88-12 | 1.4073 | 0.3882 | -0.0342 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-11-06 | 5 | 1.6557 | 0.1619 | CONTESTANT_G_whale-shark | 1.9198 | 0.1334 | -0.2641 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-11-06 | 20 | -0.4029 | 2.8650 | CONTESTANT_A_robot | -4.3527 | 5.7204 | 3.9498 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-11-06 | 20 | -0.2779 | 2.5397 | CONTESTANT_A_sloth-1 | -1.1706 | 3.4122 | 0.8926 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-11-06 | 20 | 0.1139 | 2.9218 | CONTESTANT_A_sloth-2 | -2.0746 | 3.8465 | 2.1885 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-11-06 | 20 | -0.2122 | 2.5415 | CONTESTANT_A_sloth-3 | -0.5182 | 2.3347 | 0.3059 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-11-06 | 20 | -2.9621 | 5.5199 | CONTESTANT_A_sloth-4 | -2.9621 | 5.5199 | 0.0000 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-11-06 | 20 | -0.4220 | 2.5290 | CONTESTANT_A_snail-1 | -1.0473 | 3.2984 | 0.6253 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-11-06 | 20 | 0.2069 | 2.9098 | CONTESTANT_A_snail-2 | -1.2027 | 3.1326 | 1.4097 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-11-06 | 20 | -0.2733 | 2.6750 | CONTESTANT_A_snail-3 | -0.5861 | 2.4658 | 0.3128 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-11-06 | 20 | -3.0366 | 5.6050 | CONTESTANT_A_snail-4 | -3.0366 | 5.6050 | -0.0000 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-11-06 | 20 | -7.1604 | 9.4072 | CONTESTANT_A_rabbit-1 | -4.0393 | 8.9026 | -3.1211 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-11-06 | 20 | -6.3868 | 9.0600 | CONTESTANT_A_rabbit-2 | -3.0967 | 8.6057 | -3.2901 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-11-06 | 20 | -10.0353 | 11.0444 | CONTESTANT_A_turtle | -12.2613 | 13.1557 | 2.2260 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-11-06 | 20 | -3.5169 | 8.7628 | CONTESTANT_A_koala | -2.0911 | 7.6148 | -1.4257 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-11-06 | 20 | 2.4044 | 2.0082 | CONTESTANT_A_meerkat-10 | 1.6169 | 2.2422 | 0.7875 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-11-06 | 20 | 2.7712 | 3.0861 | CONTESTANT_A_meerkat-20 | 1.9887 | 2.4347 | 0.7825 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-11-06 | 20 | 1.3990 | 3.2902 | CONTESTANT_A_meerkat-30 | -0.7150 | 4.2684 | 2.1140 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-11-06 | 20 | 2.5002 | 2.1530 | CONTESTANT_A_meerkat-40 | 3.1750 | 3.0262 | -0.6748 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-11-06 | 20 | -0.0876 | 3.4163 | CONTESTANT_A_meerkat-50 | 0.1240 | 3.1048 | -0.2116 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-11-06 | 20 | -2.8196 | 5.5977 | CONTESTANT_A_meerkat-60 | -2.6440 | 5.5113 | -0.1757 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-11-06 | 20 | -6.1866 | 9.9949 | CONTESTANT_A_meerkat-70 | -3.6255 | 7.5309 | -2.5610 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-11-06 | 20 | -2.2168 | 7.0505 | CONTESTANT_A_meerkat-80 | -3.7568 | 7.7183 | 1.5400 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-11-06 | 20 | -2.1409 | 6.7039 | CONTESTANT_A_meerkat-90 | -3.3396 | 8.3688 | 1.1988 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-11-06 | 20 | 0.8820 | 2.3883 | CONTESTANT_A_eagle-5-1 | -26.3241 | 26.3241 | 27.2061 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-11-06 | 20 | -5.0712 | 7.3343 | CONTESTANT_A_eagle-11-2 | -16.2062 | 16.7352 | 11.1350 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-11-06 | 20 | 0.9456 | 2.3547 | CONTESTANT_A_eagle-44-6 | -0.5950 | 3.1799 | 1.5406 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-11-06 | 20 | 1.8120 | 2.2929 | CONTESTANT_A_eagle-66-9 | 1.1950 | 2.0988 | 0.6170 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-11-06 | 20 | 2.1090 | 2.0170 | CONTESTANT_A_eagle-88-12 | 1.2516 | 2.1262 | 0.8574 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-11-06 | 20 | 1.1737 | 2.3798 | CONTESTANT_A_whale-shark | 0.4214 | 2.5807 | 0.7523 |

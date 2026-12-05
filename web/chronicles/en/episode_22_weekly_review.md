# Episode 22 — From 815 Gainers to 29

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-11-27; cutoff: 2026-12-04. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment.

## ⚡ TL;DR

- 2026-11-27 → 2026-12-04: 5 return sessions, 6 NAV observations including the reporting anchor; 1 scheduled rebalance.
- Period leader CONTESTANT_B_eagle-5-1: +4.3929%; end NAV 1.264497.
- Cumulative leader CONTESTANT_B_eagle-5-1: +26.4497%; end NAV 1.264497.
- 64/168 full-season contestant paths gained during this segment; median path return -0.3531%.
- Market index segment return -1.4095%; end normalized NAV 0.827272.
- Taotie -0.6065% for the segment, end NAV 0.991126; Ghost scenario -0.4682%, NAV 0.925761.
- Cumulative leader raw p=0.000169998, Bonferroni p=0.142799; N=100,000 per matched random spec.
- At this cutoff: 76/168 full-season paths with raw p<0.05 and 44/168 with Bonferroni p<0.05 in this pool, within the visible 840-item family.

## This week in the pool

The November 27 close decision was executed at November 30 open. 64 of 168 full-season paths gained through December 4 close. The index returned -1.4095% and Taotie -0.6065%. Taotie averaged 43.1116% cash at the five closes and held 158 names at the cutoff.

Across all five pools, 815 of 840 full-season paths gained on November 30 and 29 gained on December 4. Eagles won the week in all five pools. B’s Eagle-5-1 kept the csirun300 cumulative lead and ended 3.4431 percentage points ahead of second place.

For Robot, G minus A was +0.2129 percentage points this week and +5.7873 from October 9. H minus G was -0.3934 points this week and -2.4961 from October 30. The formerly equal H/G Sloth-4 and Snail-4 curves now differ on their common window.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | 4.3929 | 26.4497 | 1.2645 | 3.7204 | 0.000169998 | 0.142799 |
| CONTESTANT_D_eagle-5-1 | 3.2289 | 17.1253 | 1.1713 | 4.1292 | 0.00279997 | 1 |
| CONTESTANT_A_eagle-11-2 | 2.6542 | -4.8988 | 0.9510 | 6.0118 | 0.271017 | 1 |
| CONTESTANT_C_eagle-5-1 | 2.6539 | 12.4452 | 1.1245 | 3.8096 | 0.0098899 | 1 |
| CONTESTANT_D_eagle-11-2 | 2.5953 | 22.3553 | 1.2236 | 2.1894 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-2 | 2.4845 | 15.8916 | 1.1589 | 0.3049 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-1 | 2.4072 | 19.0621 | 1.1906 | 0.2979 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_A_rabbit-2 | 2.3495 | 9.9663 | 1.0997 | 1.1939 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_A_eagle-5-1 | 2.2135 | -20.7883 | 0.7921 | 5.3738 | 0.912331 | 1 |
| CONTESTANT_B_rabbit-2 | 2.1472 | 20.7225 | 1.2072 | 0.3976 | 9.9999e-06 | 0.00839992 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | 4.3929 | 26.4497 | 1.2645 | 3.7204 | 0.000169998 | 0.142799 |
| CONTESTANT_B_eagle-11-2 | 1.9037 | 23.0066 | 1.2301 | 2.1433 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-1 | 1.8143 | 22.5440 | 1.2254 | 0.7260 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-11-2 | 2.5953 | 22.3553 | 1.2236 | 2.1894 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-2 | 2.1472 | 20.7225 | 1.2072 | 0.3976 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_robot | 1.1865 | 20.3181 | 1.2032 | 2.0709 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-1 | 2.4072 | 19.0621 | 1.1906 | 0.2979 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-5-1 | 3.2289 | 17.1253 | 1.1713 | 4.1292 | 0.00279997 | 1 |
| CONTESTANT_D_rabbit-2 | 2.4845 | 15.8916 | 1.1589 | 0.3049 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-44-6 | 0.2133 | 15.6500 | 1.1565 | 1.0994 | 9.9999e-06 | 0.00839992 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_E_rabbit-1 | -1.8847 | -5.4612 | 0.9454 | 2.6068 | 0.209218 | 1 |
| CONTESTANT_F_rabbit-2 | -2.0899 | -9.2912 | 0.9071 | 3.0135 | 0.463005 | 1 |
| CONTESTANT_F_rabbit-1 | -2.1812 | -11.9421 | 0.8806 | 3.0668 | 0.809022 | 1 |
| CONTESTANT_E_rabbit-2 | -2.2554 | -8.5193 | 0.9148 | 2.7338 | 0.386386 | 1 |
| CONTESTANT_B_meerkat-60 | -2.7697 | -14.9621 | 0.8504 | 2.7697 | 0.97044 | 1 |

## Six full-season contestants: A–F

Each row includes all 28 animals; no selection of winning combinations. Later entrants are reported separately below.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | 0.0169 | -0.1761 | 11 | 2.6542 | -1.4891 | 2.7756 |
| CONTESTANT_B | 0.2737 | 0.3074 | 18 | 4.3929 | -2.7697 | 1.7597 |
| CONTESTANT_C | 0.0590 | -0.1417 | 12 | 2.6539 | -1.2401 | 1.6279 |
| CONTESTANT_D | 0.5270 | 0.5858 | 20 | 3.2289 | -1.6975 | 1.5395 |
| CONTESTANT_E | -1.1036 | -1.1717 | 1 | 0.4614 | -2.2554 | 2.1565 |
| CONTESTANT_F | -0.9440 | -1.0354 | 2 | 0.9782 | -2.1812 | 1.7415 |

## All animal policies

Each row summarizes segment returns across the six full-season contestants; the range describes contestant-policy interaction.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | 1.0194 | 1.8980 | 2.6542 | -1.6526 |
| eagle-44-6 | -0.2963 | 0.0513 | 0.5548 | -1.5799 |
| eagle-5-1 | 1.8354 | 2.4337 | 4.3929 | -1.4557 |
| eagle-66-9 | -0.3890 | -0.0601 | 0.6868 | -1.7778 |
| eagle-88-12 | -0.5602 | -0.5586 | 0.2842 | -1.3645 |
| koala | -0.1583 | -0.3531 | 0.8658 | -1.0516 |
| meerkat-10 | -0.4332 | -0.3482 | 0.7092 | -1.8272 |
| meerkat-20 | -0.2525 | -0.3760 | 0.9118 | -1.0846 |
| meerkat-30 | -0.2968 | -0.4391 | 1.0040 | -1.1178 |
| meerkat-40 | -0.7636 | -0.5914 | -0.1433 | -1.8741 |
| meerkat-50 | -1.0402 | -1.1677 | -0.2904 | -1.6975 |
| meerkat-60 | -1.2270 | -1.0802 | 0.1314 | -2.7697 |
| meerkat-70 | -0.7417 | -0.7534 | 0.4321 | -1.6242 |
| meerkat-80 | -0.5469 | -0.6142 | 0.1024 | -1.1117 |
| meerkat-90 | 0.3515 | 0.3837 | 0.9782 | -0.3831 |
| rabbit-1 | 0.2771 | 0.7536 | 2.4072 | -2.1812 |
| rabbit-2 | 0.4156 | 1.0025 | 2.4845 | -2.2554 |
| robot | 0.1357 | 0.5038 | 1.1865 | -1.4515 |
| sloth-1 | -0.1873 | -0.1025 | 0.5884 | -0.9505 |
| sloth-2 | -0.1947 | -0.0852 | 0.9895 | -1.6134 |
| sloth-3 | -0.1278 | -0.3184 | 1.5189 | -1.4478 |
| sloth-4 | -0.3219 | -0.3957 | 0.4789 | -1.3391 |
| snail-1 | -0.2109 | -0.1157 | 0.4620 | -1.0018 |
| snail-2 | -0.2225 | -0.1953 | 1.1159 | -1.6281 |
| snail-3 | -0.1278 | -0.3858 | 1.5219 | -1.4276 |
| snail-4 | -0.3697 | -0.4392 | 0.5634 | -1.4026 |
| turtle | -0.0984 | -0.0721 | 0.9152 | -0.8188 |
| whale-shark | -0.9327 | -1.0650 | -0.4230 | -1.2768 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 5.8486 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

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
| CONTESTANT_G_robot | 2026-11-27 | 2026-12-04 | 5 | 0.4267 | 3.5259 | CONTESTANT_A_robot | 0.2137 | 3.8857 | 0.2129 |
| CONTESTANT_G_sloth-1 | 2026-11-27 | 2026-12-04 | 5 | 0.1633 | 4.6076 | CONTESTANT_A_sloth-1 | -0.8820 | 5.2136 | 1.0453 |
| CONTESTANT_G_sloth-2 | 2026-11-27 | 2026-12-04 | 5 | -0.5979 | 3.8941 | CONTESTANT_A_sloth-2 | -0.6897 | 5.2595 | 0.0918 |
| CONTESTANT_G_sloth-3 | 2026-11-27 | 2026-12-04 | 5 | -0.1890 | 4.2366 | CONTESTANT_A_sloth-3 | -0.3954 | 4.4418 | 0.2064 |
| CONTESTANT_G_sloth-4 | 2026-11-27 | 2026-12-04 | 5 | 0.0999 | 2.6869 | CONTESTANT_A_sloth-4 | -0.6720 | 4.4854 | 0.7719 |
| CONTESTANT_G_snail-1 | 2026-11-27 | 2026-12-04 | 5 | 0.1234 | 4.6211 | CONTESTANT_A_snail-1 | -0.8392 | 5.1641 | 0.9626 |
| CONTESTANT_G_snail-2 | 2026-11-27 | 2026-12-04 | 5 | -0.5933 | 3.9179 | CONTESTANT_A_snail-2 | -0.9013 | 5.2464 | 0.3080 |
| CONTESTANT_G_snail-3 | 2026-11-27 | 2026-12-04 | 5 | -0.2067 | 4.1544 | CONTESTANT_A_snail-3 | -0.5550 | 4.2042 | 0.3483 |
| CONTESTANT_G_snail-4 | 2026-11-27 | 2026-12-04 | 5 | 0.4295 | 2.8509 | CONTESTANT_A_snail-4 | -0.7906 | 4.5788 | 1.2201 |
| CONTESTANT_G_rabbit-1 | 2026-11-27 | 2026-12-04 | 5 | -1.0575 | 3.4401 | CONTESTANT_A_rabbit-1 | 1.6485 | 1.9265 | -2.7060 |
| CONTESTANT_G_rabbit-2 | 2026-11-27 | 2026-12-04 | 5 | -1.0270 | 3.3768 | CONTESTANT_A_rabbit-2 | 2.3495 | 1.1939 | -3.3765 |
| CONTESTANT_G_turtle | 2026-11-27 | 2026-12-04 | 5 | 0.7668 | 4.1032 | CONTESTANT_A_turtle | -0.2090 | 4.4947 | 0.9757 |
| CONTESTANT_G_koala | 2026-11-27 | 2026-12-04 | 5 | -0.6625 | 2.7213 | CONTESTANT_A_koala | 0.8658 | 1.1427 | -1.5283 |
| CONTESTANT_G_meerkat-10 | 2026-11-27 | 2026-12-04 | 5 | 0.7254 | 1.2518 | CONTESTANT_A_meerkat-10 | -0.7352 | 1.2049 | 1.4605 |
| CONTESTANT_G_meerkat-20 | 2026-11-27 | 2026-12-04 | 5 | -0.1301 | 0.3499 | CONTESTANT_A_meerkat-20 | -0.2279 | 0.6209 | 0.0978 |
| CONTESTANT_G_meerkat-30 | 2026-11-27 | 2026-12-04 | 5 | -0.1964 | 0.5635 | CONTESTANT_A_meerkat-30 | 0.0971 | 0.4797 | -0.2934 |
| CONTESTANT_G_meerkat-40 | 2026-11-27 | 2026-12-04 | 5 | -0.7179 | 0.7179 | CONTESTANT_A_meerkat-40 | -0.1433 | 0.3810 | -0.5747 |
| CONTESTANT_G_meerkat-50 | 2026-11-27 | 2026-12-04 | 5 | -2.1472 | 2.4629 | CONTESTANT_A_meerkat-50 | -1.4891 | 1.4891 | -0.6581 |
| CONTESTANT_G_meerkat-60 | 2026-11-27 | 2026-12-04 | 5 | -2.2302 | 2.2302 | CONTESTANT_A_meerkat-60 | 0.1314 | 0.4502 | -2.3616 |
| CONTESTANT_G_meerkat-70 | 2026-11-27 | 2026-12-04 | 5 | 0.3453 | 1.1504 | CONTESTANT_A_meerkat-70 | 0.4321 | 0.6605 | -0.0868 |
| CONTESTANT_G_meerkat-80 | 2026-11-27 | 2026-12-04 | 5 | 1.3378 | 0.4727 | CONTESTANT_A_meerkat-80 | 0.1024 | 1.6475 | 1.2354 |
| CONTESTANT_G_meerkat-90 | 2026-11-27 | 2026-12-04 | 5 | 0.0595 | 1.3216 | CONTESTANT_A_meerkat-90 | 0.3645 | 0.8441 | -0.3049 |
| CONTESTANT_G_eagle-5-1 | 2026-11-27 | 2026-12-04 | 5 | 2.2453 | 4.9291 | CONTESTANT_A_eagle-5-1 | 2.2135 | 5.3738 | 0.0318 |
| CONTESTANT_G_eagle-11-2 | 2026-11-27 | 2026-12-04 | 5 | 0.9812 | 3.8776 | CONTESTANT_A_eagle-11-2 | 2.6542 | 6.0118 | -1.6730 |
| CONTESTANT_G_eagle-44-6 | 2026-11-27 | 2026-12-04 | 5 | -0.0113 | 2.1861 | CONTESTANT_A_eagle-44-6 | -0.1108 | 2.6941 | 0.0995 |
| CONTESTANT_G_eagle-66-9 | 2026-11-27 | 2026-12-04 | 5 | -0.1909 | 1.5655 | CONTESTANT_A_eagle-66-9 | -0.0368 | 1.9368 | -0.1542 |
| CONTESTANT_G_eagle-88-12 | 2026-11-27 | 2026-12-04 | 5 | -0.6707 | 1.1338 | CONTESTANT_A_eagle-88-12 | -0.8590 | 1.4259 | 0.1883 |
| CONTESTANT_G_whale-shark | 2026-11-27 | 2026-12-04 | 5 | -0.8598 | 1.3235 | CONTESTANT_A_whale-shark | -1.0630 | 1.2585 | 0.2033 |
| CONTESTANT_H_robot | 2026-11-27 | 2026-12-04 | 5 | 0.0332 | 2.7499 | CONTESTANT_G_robot | 0.4267 | 3.5259 | -0.3934 |
| CONTESTANT_H_sloth-1 | 2026-11-27 | 2026-12-04 | 5 | 0.0775 | 3.0935 | CONTESTANT_G_sloth-1 | 0.1633 | 4.6076 | -0.0858 |
| CONTESTANT_H_sloth-2 | 2026-11-27 | 2026-12-04 | 5 | 0.2054 | 3.4382 | CONTESTANT_G_sloth-2 | -0.5979 | 3.8941 | 0.8033 |
| CONTESTANT_H_sloth-3 | 2026-11-27 | 2026-12-04 | 5 | -0.2150 | 4.3924 | CONTESTANT_G_sloth-3 | -0.1890 | 4.2366 | -0.0259 |
| CONTESTANT_H_sloth-4 | 2026-11-27 | 2026-12-04 | 5 | -0.0504 | 2.6545 | CONTESTANT_G_sloth-4 | 0.0999 | 2.6869 | -0.1503 |
| CONTESTANT_H_snail-1 | 2026-11-27 | 2026-12-04 | 5 | 0.0472 | 3.0597 | CONTESTANT_G_snail-1 | 0.1234 | 4.6211 | -0.0762 |
| CONTESTANT_H_snail-2 | 2026-11-27 | 2026-12-04 | 5 | 0.5358 | 3.7665 | CONTESTANT_G_snail-2 | -0.5933 | 3.9179 | 1.1291 |
| CONTESTANT_H_snail-3 | 2026-11-27 | 2026-12-04 | 5 | -0.2312 | 4.3145 | CONTESTANT_G_snail-3 | -0.2067 | 4.1544 | -0.0245 |
| CONTESTANT_H_snail-4 | 2026-11-27 | 2026-12-04 | 5 | 0.0334 | 2.6509 | CONTESTANT_G_snail-4 | 0.4295 | 2.8509 | -0.3961 |
| CONTESTANT_H_rabbit-1 | 2026-11-27 | 2026-12-04 | 5 | -1.1097 | 3.9592 | CONTESTANT_G_rabbit-1 | -1.0575 | 3.4401 | -0.0522 |
| CONTESTANT_H_rabbit-2 | 2026-11-27 | 2026-12-04 | 5 | -1.0881 | 3.8467 | CONTESTANT_G_rabbit-2 | -1.0270 | 3.3768 | -0.0611 |
| CONTESTANT_H_turtle | 2026-11-27 | 2026-12-04 | 5 | -0.2816 | 3.6703 | CONTESTANT_G_turtle | 0.7668 | 4.1032 | -1.0484 |
| CONTESTANT_H_koala | 2026-11-27 | 2026-12-04 | 5 | 1.0835 | 0.9794 | CONTESTANT_G_koala | -0.6625 | 2.7213 | 1.7460 |
| CONTESTANT_H_meerkat-10 | 2026-11-27 | 2026-12-04 | 5 | -0.1685 | 1.9043 | CONTESTANT_G_meerkat-10 | 0.7254 | 1.2518 | -0.8939 |
| CONTESTANT_H_meerkat-20 | 2026-11-27 | 2026-12-04 | 5 | -0.9013 | 1.5329 | CONTESTANT_G_meerkat-20 | -0.1301 | 0.3499 | -0.7712 |
| CONTESTANT_H_meerkat-30 | 2026-11-27 | 2026-12-04 | 5 | -0.9281 | 1.4336 | CONTESTANT_G_meerkat-30 | -0.1964 | 0.5635 | -0.7318 |
| CONTESTANT_H_meerkat-40 | 2026-11-27 | 2026-12-04 | 5 | -0.9536 | 0.9802 | CONTESTANT_G_meerkat-40 | -0.7179 | 0.7179 | -0.2357 |
| CONTESTANT_H_meerkat-50 | 2026-11-27 | 2026-12-04 | 5 | -0.8021 | 1.0565 | CONTESTANT_G_meerkat-50 | -2.1472 | 2.4629 | 1.3451 |
| CONTESTANT_H_meerkat-60 | 2026-11-27 | 2026-12-04 | 5 | -1.2636 | 2.3350 | CONTESTANT_G_meerkat-60 | -2.2302 | 2.2302 | 0.9666 |
| CONTESTANT_H_meerkat-70 | 2026-11-27 | 2026-12-04 | 5 | 0.5953 | 0.7306 | CONTESTANT_G_meerkat-70 | 0.3453 | 1.1504 | 0.2500 |
| CONTESTANT_H_meerkat-80 | 2026-11-27 | 2026-12-04 | 5 | 1.2750 | 0.3364 | CONTESTANT_G_meerkat-80 | 1.3378 | 0.4727 | -0.0628 |
| CONTESTANT_H_meerkat-90 | 2026-11-27 | 2026-12-04 | 5 | 0.4330 | 0.5792 | CONTESTANT_G_meerkat-90 | 0.0595 | 1.3216 | 0.3735 |
| CONTESTANT_H_eagle-5-1 | 2026-11-27 | 2026-12-04 | 5 | -1.8936 | 2.4740 | CONTESTANT_G_eagle-5-1 | 2.2453 | 4.9291 | -4.1389 |
| CONTESTANT_H_eagle-11-2 | 2026-11-27 | 2026-12-04 | 5 | -0.9468 | 4.7073 | CONTESTANT_G_eagle-11-2 | 0.9812 | 3.8776 | -1.9280 |
| CONTESTANT_H_eagle-44-6 | 2026-11-27 | 2026-12-04 | 5 | -0.2434 | 2.4311 | CONTESTANT_G_eagle-44-6 | -0.0113 | 2.1861 | -0.2321 |
| CONTESTANT_H_eagle-66-9 | 2026-11-27 | 2026-12-04 | 5 | -0.4793 | 2.0307 | CONTESTANT_G_eagle-66-9 | -0.1909 | 1.5655 | -0.2884 |
| CONTESTANT_H_eagle-88-12 | 2026-11-27 | 2026-12-04 | 5 | -0.9580 | 1.4571 | CONTESTANT_G_eagle-88-12 | -0.6707 | 1.1338 | -0.2873 |
| CONTESTANT_H_whale-shark | 2026-11-27 | 2026-12-04 | 5 | -0.9065 | 1.4988 | CONTESTANT_G_whale-shark | -0.8598 | 1.3235 | -0.0468 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-12-04 | 40 | 1.7207 | 7.2491 | CONTESTANT_A_robot | -4.0666 | 11.5800 | 5.7873 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-12-04 | 40 | 1.2079 | 6.3949 | CONTESTANT_A_sloth-1 | -1.3218 | 10.3958 | 2.5296 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-12-04 | 40 | -2.6919 | 6.9241 | CONTESTANT_A_sloth-2 | -4.1631 | 9.9462 | 1.4712 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-12-04 | 40 | 0.1713 | 4.3094 | CONTESTANT_A_sloth-3 | 0.1654 | 5.9268 | 0.0059 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-12-04 | 40 | -2.5648 | 5.5199 | CONTESTANT_A_sloth-4 | -2.6938 | 6.8177 | 0.1291 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-12-04 | 40 | 0.8971 | 6.4765 | CONTESTANT_A_snail-1 | -1.1785 | 10.3086 | 2.0756 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-12-04 | 40 | -2.5340 | 6.8054 | CONTESTANT_A_snail-2 | -3.4640 | 9.4807 | 0.9300 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-12-04 | 40 | 0.1327 | 4.1653 | CONTESTANT_A_snail-3 | -0.0017 | 5.9034 | 0.1344 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-12-04 | 40 | -1.5998 | 5.6050 | CONTESTANT_A_snail-4 | -2.7739 | 6.7850 | 1.1741 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-12-04 | 40 | -9.4883 | 12.4071 | CONTESTANT_A_rabbit-1 | -2.2218 | 12.6664 | -7.2665 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-12-04 | 40 | -8.8176 | 11.8700 | CONTESTANT_A_rabbit-2 | -0.7022 | 12.6980 | -8.1154 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-12-04 | 40 | -11.1619 | 17.6157 | CONTESTANT_A_turtle | -16.1303 | 21.7313 | 4.9684 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-12-04 | 40 | -9.9154 | 12.8398 | CONTESTANT_A_koala | -9.3363 | 13.6078 | -0.5791 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-12-04 | 40 | 3.7822 | 2.7463 | CONTESTANT_A_meerkat-10 | 1.3379 | 4.1756 | 2.4443 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-12-04 | 40 | 4.1652 | 3.0861 | CONTESTANT_A_meerkat-20 | 4.1047 | 2.4347 | 0.0605 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-12-04 | 40 | 0.4086 | 3.2902 | CONTESTANT_A_meerkat-30 | -0.1182 | 4.2684 | 0.5268 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-12-04 | 40 | 2.5001 | 2.2313 | CONTESTANT_A_meerkat-40 | 1.6787 | 3.0262 | 0.8213 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-12-04 | 40 | -4.1511 | 4.8999 | CONTESTANT_A_meerkat-50 | -3.0151 | 3.5049 | -1.1360 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-12-04 | 40 | -8.2459 | 9.1638 | CONTESTANT_A_meerkat-60 | -4.1868 | 5.5113 | -4.0591 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-12-04 | 40 | -11.8466 | 15.4630 | CONTESTANT_A_meerkat-70 | -6.8989 | 9.0786 | -4.9477 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-12-04 | 40 | -6.5388 | 10.8802 | CONTESTANT_A_meerkat-80 | -8.1652 | 11.0934 | 1.6264 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-12-04 | 40 | -7.8500 | 11.5427 | CONTESTANT_A_meerkat-90 | -9.9999 | 13.6381 | 2.1499 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-12-04 | 40 | 2.0704 | 15.1785 | CONTESTANT_A_eagle-5-1 | -26.9791 | 35.9263 | 29.0495 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-12-04 | 40 | -5.6904 | 14.3923 | CONTESTANT_A_eagle-11-2 | -14.8719 | 25.3248 | 9.1815 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-12-04 | 40 | 1.3929 | 4.6943 | CONTESTANT_A_eagle-44-6 | -0.9763 | 7.3507 | 2.3692 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-12-04 | 40 | 1.1188 | 4.0042 | CONTESTANT_A_eagle-66-9 | 0.8670 | 5.5510 | 0.2518 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-12-04 | 40 | 1.2848 | 2.1388 | CONTESTANT_A_eagle-88-12 | -1.0184 | 4.6005 | 2.3032 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-12-04 | 40 | -0.6191 | 2.5089 | CONTESTANT_A_whale-shark | -1.9778 | 3.5043 | 1.3587 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-12-04 | 25 | -0.1171 | 7.8425 | CONTESTANT_G_robot | 2.3790 | 7.2491 | -2.4961 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-12-04 | 25 | -0.4104 | 7.4306 | CONTESTANT_G_sloth-1 | 1.9156 | 6.3949 | -2.3260 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-12-04 | 25 | -0.2910 | 6.8985 | CONTESTANT_G_sloth-2 | -1.7232 | 6.9241 | 1.4322 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-12-04 | 25 | 1.7659 | 4.7454 | CONTESTANT_G_sloth-3 | 2.2030 | 4.3094 | -0.4372 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-12-04 | 25 | 2.6304 | 2.6545 | CONTESTANT_G_sloth-4 | 2.7847 | 2.6869 | -0.1543 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-12-04 | 25 | -0.5922 | 7.4843 | CONTESTANT_G_snail-1 | 1.7013 | 6.4765 | -2.2935 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-12-04 | 25 | 0.2487 | 7.0923 | CONTESTANT_G_snail-2 | -1.6817 | 6.8054 | 1.9304 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-12-04 | 25 | 1.8219 | 4.6219 | CONTESTANT_G_snail-3 | 2.3002 | 4.1653 | -0.4782 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-12-04 | 25 | 3.5408 | 2.6509 | CONTESTANT_G_snail-4 | 3.9508 | 2.8509 | -0.4100 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-12-04 | 25 | 0.4388 | 7.3254 | CONTESTANT_G_rabbit-1 | -3.3385 | 9.3506 | 3.7774 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-12-04 | 25 | 1.3661 | 6.7687 | CONTESTANT_G_rabbit-2 | -2.8585 | 9.1025 | 4.2246 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-12-04 | 25 | -2.6256 | 10.2404 | CONTESTANT_G_turtle | -0.3171 | 10.6537 | -2.3085 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-12-04 | 25 | -0.1854 | 11.2055 | CONTESTANT_G_koala | -2.0095 | 10.9062 | 1.8241 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-12-04 | 25 | 2.5152 | 1.9043 | CONTESTANT_G_meerkat-10 | 2.3242 | 2.7463 | 0.1910 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-12-04 | 25 | 1.1566 | 2.5219 | CONTESTANT_G_meerkat-20 | 2.6710 | 1.7412 | -1.5144 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-12-04 | 25 | 1.8525 | 2.1042 | CONTESTANT_G_meerkat-30 | 1.3913 | 2.0888 | 0.4612 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-12-04 | 25 | 2.6110 | 2.0618 | CONTESTANT_G_meerkat-40 | 2.2022 | 2.2313 | 0.4087 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-12-04 | 25 | 0.4310 | 5.9164 | CONTESTANT_G_meerkat-50 | -0.9749 | 4.8999 | 1.4059 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-12-04 | 25 | -2.0079 | 6.6243 | CONTESTANT_G_meerkat-60 | -4.1404 | 7.3568 | 2.1325 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-12-04 | 25 | -1.0691 | 10.5330 | CONTESTANT_G_meerkat-70 | -2.0572 | 11.0174 | 0.9881 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-12-04 | 25 | 0.6372 | 8.3683 | CONTESTANT_G_meerkat-80 | 0.1613 | 9.7375 | 0.4759 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-12-04 | 25 | -2.8198 | 12.5372 | CONTESTANT_G_meerkat-90 | -1.5131 | 10.6042 | -1.3066 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-12-04 | 25 | -2.2851 | 9.6787 | CONTESTANT_G_eagle-5-1 | 2.3342 | 15.1785 | -4.6193 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-12-04 | 25 | -3.0433 | 11.1665 | CONTESTANT_G_eagle-11-2 | -3.0251 | 12.6534 | -0.0182 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-12-04 | 25 | -0.2044 | 5.0002 | CONTESTANT_G_eagle-44-6 | 0.4158 | 4.6943 | -0.6202 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-12-04 | 25 | 0.0973 | 4.5768 | CONTESTANT_G_eagle-66-9 | 0.9828 | 4.0042 | -0.8855 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-12-04 | 25 | -0.1609 | 2.7661 | CONTESTANT_G_eagle-88-12 | 0.5888 | 2.1388 | -0.7496 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-12-04 | 25 | -0.3237 | 3.0536 | CONTESTANT_G_whale-shark | 0.1137 | 2.5089 | -0.4374 |

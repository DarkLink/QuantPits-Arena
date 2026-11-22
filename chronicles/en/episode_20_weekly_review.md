# Episode 20 — Two Meerkats, Two Crowns

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-11-13; cutoff: 2026-11-20. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment.

## ⚡ TL;DR

- 2026-11-13 → 2026-11-20: 5 return sessions, 6 NAV observations including the reporting anchor; 1 scheduled rebalance.
- Period leader CONTESTANT_B_meerkat-10: +2.5291%; end NAV 1.144347.
- Cumulative leader CONTESTANT_D_meerkat-20: +16.3900%; end NAV 1.163900.
- 47/168 full-season contestant paths gained during this segment; median path return -0.8788%.
- Market index segment return -1.5367%; end normalized NAV 0.816694.
- Taotie -0.1003% for the segment, end NAV 0.997656; Ghost scenario -1.0063%, NAV 0.927639. Taotie's five-session mean closing cash ratio was 43.8596%, with 156 holdings at the cutoff.
- Cumulative leader raw p=9.9999e-06, Bonferroni p=0.00839992; N=100,000 per matched random spec.
- At this cutoff: 75/168 full-season paths with raw p<0.05 and 34/168 with Bonferroni p<0.05 in this pool, within the visible 840-item family.

## This week's evidence

The return anchor is November 13 close; the five return sessions are November 16–20. The November 13 decision was executed at November 16 open. This pool contains 224 participant paths: 168 full-season A–F paths and 56 G/H observation paths, with their own windows.

CONTESTANT_B_meerkat-10 leads the A–F week at +2.5291%. The cumulative leader is CONTESTANT_D_meerkat-20 at +16.3900% and NAV 1.163900. This week 47/168 full-season paths gained, the median returned -0.8788%, and CONTESTANT_A_eagle-11-2 recorded -10.0675%. The weekly ranking and the season ranking describe different windows.

The market index returned -1.5367% and Taotie -0.1003%. Taotie's mean closing cash ratio over the five sessions was 43.8596%, with 156 holdings at the cutoff. Its return concerns a different invested portfolio and cash exposure; the gap against the index does not isolate selection skill.

For the fixed Robot handler, G−A is +1.2745 pp this week and +5.9041 pp over October 9–November 20. H−G is +0.4599 pp this week and -0.1241 pp over October 30–November 20; H−A is +3.4971 pp over that same entry window. Each pair uses identical dates. A weekly return difference is not the weekly change in a cumulative gap.

G now has 30 return sessions / 31 NAV observations; H has 15 / 16. H/G Sloth-3/4 and Snail-3/4 still have equal normalized paths over H's entry window: four pairs per pool, 20 across five pools. Delay-1 and delay-2 paths have diverged. All 28 animals remain visible below for both reporting and entry windows; the variants are not independent market samples.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_meerkat-10 | 2.5291 | 14.4347 | 1.1443 | 0.0000 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_C_snail-3 | 2.3425 | 8.9622 | 1.0896 | 0.2400 | 4.99995e-05 | 0.0419996 |
| CONTESTANT_C_sloth-3 | 2.3403 | 8.8992 | 1.0890 | 0.2512 | 4.99995e-05 | 0.0419996 |
| CONTESTANT_C_meerkat-10 | 2.1992 | 11.6503 | 1.1165 | 0.0110 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_A_meerkat-50 | 2.1601 | 0.7225 | 1.0072 | 0.0000 | 0.0218698 | 1 |
| CONTESTANT_D_meerkat-20 | 2.0617 | 16.3900 | 1.1639 | 0.3006 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_F_eagle-5-1 | 2.0353 | 9.4160 | 1.0942 | 0.3011 | 0.0208998 | 1 |
| CONTESTANT_D_meerkat-30 | 1.9439 | 10.8665 | 1.1087 | 0.1996 | 1.99998e-05 | 0.0167998 |
| CONTESTANT_C_snail-4 | 1.8280 | 5.5089 | 1.0551 | 0.2544 | 0.000809992 | 0.680393 |
| CONTESTANT_C_sloth-4 | 1.8092 | 4.2182 | 1.0422 | 0.2614 | 0.00208998 | 1 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_meerkat-20 | 2.0617 | 16.3900 | 1.1639 | 0.3006 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-11-2 | -1.8909 | 15.0017 | 1.1500 | 2.1792 | 5.99994e-05 | 0.0503995 |
| CONTESTANT_B_meerkat-10 | 2.5291 | 14.4347 | 1.1443 | 0.0000 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_robot | -0.7802 | 13.6891 | 1.1369 | 1.7932 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-11-2 | -2.0206 | 13.5252 | 1.1353 | 3.2482 | 0.000179998 | 0.151198 |
| CONTESTANT_C_meerkat-30 | 0.9817 | 13.1441 | 1.1314 | 0.7215 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-5-1 | -4.1139 | 13.0639 | 1.1306 | 4.1139 | 0.00792992 | 1 |
| CONTESTANT_B_eagle-44-6 | -0.4073 | 12.9811 | 1.1298 | 0.7289 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-1 | -2.7063 | 12.9106 | 1.1291 | 2.7063 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-44-6 | 0.4777 | 12.7611 | 1.1276 | 0.6714 | 9.9999e-06 | 0.00839992 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_koala | -7.7145 | -33.6791 | 0.6632 | 7.7145 | 1 | 1 |
| CONTESTANT_A_turtle | -7.9035 | -24.8450 | 0.7515 | 7.9035 | 0.99994 | 1 |
| CONTESTANT_E_eagle-5-1 | -8.6528 | -6.8847 | 0.9312 | 8.6528 | 0.402356 | 1 |
| CONTESTANT_A_eagle-5-1 | -9.6049 | -29.7186 | 0.7028 | 9.8415 | 0.99071 | 1 |
| CONTESTANT_A_eagle-11-2 | -10.0675 | -16.1800 | 0.8382 | 10.0675 | 0.908831 | 1 |

## Six full-season contestants: A–F

Each row includes all 28 animals; no selection of winning combinations. Later entrants are reported separately below.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | -3.2858 | -3.1596 | 6 | 2.1601 | -10.0675 | 3.6412 |
| CONTESTANT_B | -0.9012 | -0.5585 | 12 | 2.5291 | -6.0535 | 1.7131 |
| CONTESTANT_C | -1.0199 | -0.3698 | 9 | 2.3425 | -6.4383 | 1.7988 |
| CONTESTANT_D | -0.8748 | -0.9343 | 10 | 2.0617 | -7.7145 | 1.7670 |
| CONTESTANT_E | -1.4607 | -1.0673 | 2 | 0.3192 | -8.6528 | 1.7586 |
| CONTESTANT_F | -0.7351 | -0.7202 | 8 | 2.0353 | -3.5623 | 1.2612 |

## All animal policies

Each row summarizes segment returns across the six full-season contestants; the range describes contestant-policy interaction.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | -4.1296 | -2.5628 | -1.4494 | -10.0675 |
| eagle-44-6 | -0.6868 | -0.2521 | 0.8291 | -3.2156 |
| eagle-5-1 | -4.9200 | -5.1780 | 2.0353 | -9.6049 |
| eagle-66-9 | -0.7683 | -0.5785 | 0.3954 | -2.4163 |
| eagle-88-12 | -0.3956 | -0.5603 | 0.7960 | -1.1404 |
| koala | -5.2041 | -5.9525 | -1.6043 | -7.7145 |
| meerkat-10 | 0.5417 | 0.5020 | 2.5291 | -1.8877 |
| meerkat-20 | 0.7517 | 0.9444 | 2.0617 | -0.7566 |
| meerkat-30 | 0.4629 | 0.7000 | 1.9439 | -1.4787 |
| meerkat-40 | -0.0712 | -0.3934 | 1.5398 | -1.2023 |
| meerkat-50 | 0.4859 | 0.4508 | 2.1601 | -1.0630 |
| meerkat-60 | -1.0538 | -1.0045 | 0.3707 | -2.2645 |
| meerkat-70 | -2.0623 | -2.1250 | -0.1444 | -3.5183 |
| meerkat-80 | -2.3345 | -2.2725 | -1.0615 | -4.3603 |
| meerkat-90 | -3.1340 | -3.2261 | -0.4170 | -5.0621 |
| rabbit-1 | -2.8660 | -2.6220 | -1.8941 | -5.3069 |
| rabbit-2 | -2.9444 | -2.4540 | -2.0867 | -5.7867 |
| robot | -1.8212 | -1.5409 | 0.2000 | -5.2364 |
| sloth-1 | -1.3721 | -0.6232 | 0.1087 | -5.4343 |
| sloth-2 | -1.3988 | -0.9796 | 0.4035 | -5.3862 |
| sloth-3 | 0.2235 | 0.3722 | 2.3403 | -3.1662 |
| sloth-4 | -0.3811 | -0.4693 | 1.8092 | -3.0820 |
| snail-1 | -1.3435 | -0.5714 | 0.1401 | -5.3888 |
| snail-2 | -1.3577 | -0.9588 | 0.3579 | -5.1089 |
| snail-3 | 0.2829 | 0.3303 | 2.3425 | -3.1530 |
| snail-4 | -0.3693 | -0.5179 | 1.8280 | -3.1415 |
| turtle | -2.5758 | -1.8562 | -0.2752 | -7.9035 |
| whale-shark | -0.1869 | -0.1391 | 0.3114 | -0.6487 |

## Mechanisms and interpretation

Across the six full-season contestants, Eagle-5-1 returned between -9.6049% and +2.0353% this week. Concentration is therefore interpreted together with the contestant and the realized portfolio. Delayed paths also differ in exposure and holding history; their returns do not identify an isolated prediction half-life. No industry, factor or liquidity attribution has been established for this week's decline.

## Random-control and execution contract

The displayed p values test cumulative July 3–November 20 returns, not the five-session week. Each matched random specification has N=100,000; upper-tail p=(k+1)/(N+1) includes ties, with minimum 1/100001. The deterministic reference has p N/A. This pool has 75/168 raw cumulative p values below 0.05 and 34/168 Bonferroni values below 0.05 within the complete 840-item family. Across five pools the counts are 322/840 and 124/840, versus 321 and 118 on November 13. Those cumulative counts do not certify this week's winners. Repeated cutoffs and hidden research selection are not jointly covered.

Historical signals, NAV, trades and daily control curves are preserved. Membership follows the decision cross-section; execution requires valid current quotes, and missing-price marks can carry the last valid close. This remains retrospective daily-bar research without complete verified corporate actions, opening direction-limit or capacity data. A completed report does not establish a pre-market commitment.

## Observation participants: reporting and since-entry comparisons

These paths are excluded from full-season standings and the 840-item tests. The declared source participant is used as the reference when available, with the same animal and identical close anchors. Differences are observation returns minus reference returns in percentage points. Each window uses its own NAV ratio; the segment return difference is not the change in a cumulative gap. No inherited random-control p value is assigned. All animals remain visible, and variants are not independent market samples. Inherited signal queues can leave delayed animals temporarily equal to their source; this does not identify long-term retraining benefits.

G uses A as its same-animal comparison reference.

H uses G as its same-animal comparison reference; H versus A is also summarized above over H's entry window.

### Reporting segment

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-11-13 | 2026-11-20 | 5 | -3.9619 | 3.9619 | CONTESTANT_A_robot | -5.2364 | 5.2364 | 1.2745 |
| CONTESTANT_G_sloth-1 | 2026-11-13 | 2026-11-20 | 5 | -3.4705 | 3.4705 | CONTESTANT_A_sloth-1 | -5.4343 | 5.4343 | 1.9638 |
| CONTESTANT_G_sloth-2 | 2026-11-13 | 2026-11-20 | 5 | -4.9756 | 4.9756 | CONTESTANT_A_sloth-2 | -5.3862 | 5.3862 | 0.4106 |
| CONTESTANT_G_sloth-3 | 2026-11-13 | 2026-11-20 | 5 | -2.9023 | 2.9023 | CONTESTANT_A_sloth-3 | -3.1662 | 3.1662 | 0.2639 |
| CONTESTANT_G_sloth-4 | 2026-11-13 | 2026-11-20 | 5 | 0.0631 | 0.6679 | CONTESTANT_A_sloth-4 | -3.0820 | 3.0820 | 3.1451 |
| CONTESTANT_G_snail-1 | 2026-11-13 | 2026-11-20 | 5 | -3.6051 | 3.6051 | CONTESTANT_A_snail-1 | -5.3888 | 5.3888 | 1.7837 |
| CONTESTANT_G_snail-2 | 2026-11-13 | 2026-11-20 | 5 | -4.9071 | 4.9071 | CONTESTANT_A_snail-2 | -5.1089 | 5.1089 | 0.2018 |
| CONTESTANT_G_snail-3 | 2026-11-13 | 2026-11-20 | 5 | -2.6824 | 2.6824 | CONTESTANT_A_snail-3 | -3.1530 | 3.1530 | 0.4706 |
| CONTESTANT_G_snail-4 | 2026-11-13 | 2026-11-20 | 5 | 0.2147 | 0.6299 | CONTESTANT_A_snail-4 | -3.1415 | 3.1415 | 3.3562 |
| CONTESTANT_G_rabbit-1 | 2026-11-13 | 2026-11-20 | 5 | -3.9928 | 3.9928 | CONTESTANT_A_rabbit-1 | -5.3069 | 5.3069 | 1.3141 |
| CONTESTANT_G_rabbit-2 | 2026-11-13 | 2026-11-20 | 5 | -3.8235 | 3.8235 | CONTESTANT_A_rabbit-2 | -5.7867 | 5.7867 | 1.9632 |
| CONTESTANT_G_turtle | 2026-11-13 | 2026-11-20 | 5 | -6.1577 | 6.1577 | CONTESTANT_A_turtle | -7.9035 | 7.9035 | 1.7458 |
| CONTESTANT_G_koala | 2026-11-13 | 2026-11-20 | 5 | -5.2397 | 5.2397 | CONTESTANT_A_koala | -5.8515 | 5.8515 | 0.6118 |
| CONTESTANT_G_meerkat-10 | 2026-11-13 | 2026-11-20 | 5 | -1.3895 | 1.5238 | CONTESTANT_A_meerkat-10 | -0.5946 | 1.2330 | -0.7948 |
| CONTESTANT_G_meerkat-20 | 2026-11-13 | 2026-11-20 | 5 | 2.4671 | 0.3369 | CONTESTANT_A_meerkat-20 | 0.9027 | 0.4560 | 1.5644 |
| CONTESTANT_G_meerkat-30 | 2026-11-13 | 2026-11-20 | 5 | 1.6732 | 0.1613 | CONTESTANT_A_meerkat-30 | 0.4183 | 0.7138 | 1.2549 |
| CONTESTANT_G_meerkat-40 | 2026-11-13 | 2026-11-20 | 5 | 2.3303 | 0.0097 | CONTESTANT_A_meerkat-40 | 1.1109 | 0.3764 | 1.2194 |
| CONTESTANT_G_meerkat-50 | 2026-11-13 | 2026-11-20 | 5 | 0.2178 | 0.7700 | CONTESTANT_A_meerkat-50 | 2.1601 | 0.0000 | -1.9423 |
| CONTESTANT_G_meerkat-60 | 2026-11-13 | 2026-11-20 | 5 | -0.6721 | 1.8858 | CONTESTANT_A_meerkat-60 | 0.3707 | 1.0128 | -1.0428 |
| CONTESTANT_G_meerkat-70 | 2026-11-13 | 2026-11-20 | 5 | -3.2933 | 3.2933 | CONTESTANT_A_meerkat-70 | -0.1444 | 0.6033 | -3.1488 |
| CONTESTANT_G_meerkat-80 | 2026-11-13 | 2026-11-20 | 5 | -4.0038 | 4.0038 | CONTESTANT_A_meerkat-80 | -1.3712 | 1.5610 | -2.6326 |
| CONTESTANT_G_meerkat-90 | 2026-11-13 | 2026-11-20 | 5 | -4.0797 | 4.0797 | CONTESTANT_A_meerkat-90 | -4.5268 | 4.5268 | 0.4472 |
| CONTESTANT_G_eagle-5-1 | 2026-11-13 | 2026-11-20 | 5 | -11.3515 | 11.3515 | CONTESTANT_A_eagle-5-1 | -9.6049 | 9.8415 | -1.7467 |
| CONTESTANT_G_eagle-11-2 | 2026-11-13 | 2026-11-20 | 5 | -7.8823 | 7.8823 | CONTESTANT_A_eagle-11-2 | -10.0675 | 10.0675 | 2.1852 |
| CONTESTANT_G_eagle-44-6 | 2026-11-13 | 2026-11-20 | 5 | -1.5507 | 1.5507 | CONTESTANT_A_eagle-44-6 | -3.2156 | 3.2156 | 1.6649 |
| CONTESTANT_G_eagle-66-9 | 2026-11-13 | 2026-11-20 | 5 | -1.1516 | 1.2782 | CONTESTANT_A_eagle-66-9 | -2.4163 | 2.4163 | 1.2647 |
| CONTESTANT_G_eagle-88-12 | 2026-11-13 | 2026-11-20 | 5 | 0.2996 | 0.5652 | CONTESTANT_A_eagle-88-12 | -1.1404 | 1.3479 | 1.4400 |
| CONTESTANT_G_whale-shark | 2026-11-13 | 2026-11-20 | 5 | 0.3715 | 0.4828 | CONTESTANT_A_whale-shark | 0.0636 | 0.6352 | 0.3079 |
| CONTESTANT_H_robot | 2026-11-13 | 2026-11-20 | 5 | -3.5020 | 3.5020 | CONTESTANT_G_robot | -3.9619 | 3.9619 | 0.4599 |
| CONTESTANT_H_sloth-1 | 2026-11-13 | 2026-11-20 | 5 | -4.3830 | 4.3830 | CONTESTANT_G_sloth-1 | -3.4705 | 3.4705 | -0.9125 |
| CONTESTANT_H_sloth-2 | 2026-11-13 | 2026-11-20 | 5 | -4.6757 | 4.6757 | CONTESTANT_G_sloth-2 | -4.9756 | 4.9756 | 0.3000 |
| CONTESTANT_H_sloth-3 | 2026-11-13 | 2026-11-20 | 5 | -2.9023 | 2.9023 | CONTESTANT_G_sloth-3 | -2.9023 | 2.9023 | 0.0000 |
| CONTESTANT_H_sloth-4 | 2026-11-13 | 2026-11-20 | 5 | 0.0631 | 0.6679 | CONTESTANT_G_sloth-4 | 0.0631 | 0.6679 | 0.0000 |
| CONTESTANT_H_snail-1 | 2026-11-13 | 2026-11-20 | 5 | -4.4997 | 4.4997 | CONTESTANT_G_snail-1 | -3.6051 | 3.6051 | -0.8947 |
| CONTESTANT_H_snail-2 | 2026-11-13 | 2026-11-20 | 5 | -4.5711 | 4.5711 | CONTESTANT_G_snail-2 | -4.9071 | 4.9071 | 0.3360 |
| CONTESTANT_H_snail-3 | 2026-11-13 | 2026-11-20 | 5 | -2.6824 | 2.6824 | CONTESTANT_G_snail-3 | -2.6824 | 2.6824 | 0.0000 |
| CONTESTANT_H_snail-4 | 2026-11-13 | 2026-11-20 | 5 | 0.2147 | 0.6299 | CONTESTANT_G_snail-4 | 0.2147 | 0.6299 | 0.0000 |
| CONTESTANT_H_rabbit-1 | 2026-11-13 | 2026-11-20 | 5 | -2.6347 | 3.0825 | CONTESTANT_G_rabbit-1 | -3.9928 | 3.9928 | 1.3581 |
| CONTESTANT_H_rabbit-2 | 2026-11-13 | 2026-11-20 | 5 | -2.1762 | 2.6816 | CONTESTANT_G_rabbit-2 | -3.8235 | 3.8235 | 1.6473 |
| CONTESTANT_H_turtle | 2026-11-13 | 2026-11-20 | 5 | -5.4874 | 5.4874 | CONTESTANT_G_turtle | -6.1577 | 6.1577 | 0.6703 |
| CONTESTANT_H_koala | 2026-11-13 | 2026-11-20 | 5 | -6.2535 | 6.2535 | CONTESTANT_G_koala | -5.2397 | 5.2397 | -1.0138 |
| CONTESTANT_H_meerkat-10 | 2026-11-13 | 2026-11-20 | 5 | 0.6304 | 0.4216 | CONTESTANT_G_meerkat-10 | -1.3895 | 1.5238 | 2.0199 |
| CONTESTANT_H_meerkat-20 | 2026-11-13 | 2026-11-20 | 5 | 1.1466 | 0.6123 | CONTESTANT_G_meerkat-20 | 2.4671 | 0.3369 | -1.3206 |
| CONTESTANT_H_meerkat-30 | 2026-11-13 | 2026-11-20 | 5 | 1.8331 | 0.1936 | CONTESTANT_G_meerkat-30 | 1.6732 | 0.1613 | 0.1599 |
| CONTESTANT_H_meerkat-40 | 2026-11-13 | 2026-11-20 | 5 | 2.3649 | 0.0879 | CONTESTANT_G_meerkat-40 | 2.3303 | 0.0097 | 0.0346 |
| CONTESTANT_H_meerkat-50 | 2026-11-13 | 2026-11-20 | 5 | -1.4443 | 1.5811 | CONTESTANT_G_meerkat-50 | 0.2178 | 0.7700 | -1.6621 |
| CONTESTANT_H_meerkat-60 | 2026-11-13 | 2026-11-20 | 5 | -0.4222 | 1.1080 | CONTESTANT_G_meerkat-60 | -0.6721 | 1.8858 | 0.2500 |
| CONTESTANT_H_meerkat-70 | 2026-11-13 | 2026-11-20 | 5 | -3.3474 | 3.3474 | CONTESTANT_G_meerkat-70 | -3.2933 | 3.2933 | -0.0541 |
| CONTESTANT_H_meerkat-80 | 2026-11-13 | 2026-11-20 | 5 | -3.4551 | 3.4551 | CONTESTANT_G_meerkat-80 | -4.0038 | 4.0038 | 0.5488 |
| CONTESTANT_H_meerkat-90 | 2026-11-13 | 2026-11-20 | 5 | -5.7441 | 5.7441 | CONTESTANT_G_meerkat-90 | -4.0797 | 4.0797 | -1.6645 |
| CONTESTANT_H_eagle-5-1 | 2026-11-13 | 2026-11-20 | 5 | -3.0873 | 4.6506 | CONTESTANT_G_eagle-5-1 | -11.3515 | 11.3515 | 8.2642 |
| CONTESTANT_H_eagle-11-2 | 2026-11-13 | 2026-11-20 | 5 | -6.1348 | 6.1348 | CONTESTANT_G_eagle-11-2 | -7.8823 | 7.8823 | 1.7475 |
| CONTESTANT_H_eagle-44-6 | 2026-11-13 | 2026-11-20 | 5 | -1.7212 | 1.7212 | CONTESTANT_G_eagle-44-6 | -1.5507 | 1.5507 | -0.1705 |
| CONTESTANT_H_eagle-66-9 | 2026-11-13 | 2026-11-20 | 5 | -1.4032 | 1.4032 | CONTESTANT_G_eagle-66-9 | -1.1516 | 1.2782 | -0.2516 |
| CONTESTANT_H_eagle-88-12 | 2026-11-13 | 2026-11-20 | 5 | -0.0916 | 0.7099 | CONTESTANT_G_eagle-88-12 | 0.2996 | 0.5652 | -0.3911 |
| CONTESTANT_H_whale-shark | 2026-11-13 | 2026-11-20 | 5 | 0.1825 | 0.5197 | CONTESTANT_G_whale-shark | 0.3715 | 0.4828 | -0.1890 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-11-20 | 30 | -4.0799 | 6.7852 | CONTESTANT_A_robot | -9.9840 | 10.7283 | 5.9041 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-11-20 | 30 | -4.0950 | 5.8214 | CONTESTANT_A_sloth-1 | -7.0309 | 9.2541 | 2.9359 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-11-20 | 30 | -5.6445 | 6.4464 | CONTESTANT_A_sloth-2 | -8.7634 | 8.8829 | 3.1189 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-11-20 | 30 | -3.6715 | 4.0662 | CONTESTANT_A_sloth-3 | -4.3805 | 5.3312 | 0.7090 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-11-20 | 30 | -3.5065 | 5.5199 | CONTESTANT_A_sloth-4 | -5.7044 | 5.7044 | 2.1979 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-11-20 | 30 | -4.3487 | 5.9389 | CONTESTANT_A_snail-1 | -6.8621 | 9.1298 | 2.5134 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-11-20 | 30 | -5.5183 | 6.3664 | CONTESTANT_A_snail-2 | -7.7864 | 8.3756 | 2.2681 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-11-20 | 30 | -3.5558 | 3.8926 | CONTESTANT_A_snail-3 | -4.4275 | 5.3265 | 0.8717 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-11-20 | 30 | -3.4783 | 5.6050 | CONTESTANT_A_snail-4 | -5.7527 | 5.7527 | 2.2744 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-11-20 | 30 | -10.7551 | 11.9988 | CONTESTANT_A_rabbit-1 | -9.5689 | 11.1177 | -1.1862 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-11-20 | 30 | -9.9578 | 11.4527 | CONTESTANT_A_rabbit-2 | -9.1738 | 11.3138 | -0.7840 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-11-20 | 30 | -16.8614 | 16.8614 | CONTESTANT_A_turtle | -21.2310 | 21.2310 | 4.3697 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-11-20 | 30 | -11.1951 | 11.1951 | CONTESTANT_A_koala | -11.5232 | 11.5232 | 0.3282 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-11-20 | 30 | 1.2901 | 2.0609 | CONTESTANT_A_meerkat-10 | -0.4270 | 3.4081 | 1.7171 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-11-20 | 30 | 4.3451 | 3.0861 | CONTESTANT_A_meerkat-20 | 2.9264 | 2.4347 | 1.4187 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-11-20 | 30 | 2.0087 | 3.2902 | CONTESTANT_A_meerkat-30 | -0.3263 | 4.2684 | 2.3350 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-11-20 | 30 | 4.3685 | 2.1530 | CONTESTANT_A_meerkat-40 | 2.4940 | 3.0262 | 1.8745 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-11-20 | 30 | -1.7537 | 3.4163 | CONTESTANT_A_meerkat-50 | -0.1675 | 3.2327 | -1.5862 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-11-20 | 30 | -7.0108 | 7.0108 | CONTESTANT_A_meerkat-60 | -3.7660 | 5.5113 | -3.2448 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-11-20 | 30 | -12.3598 | 12.3598 | CONTESTANT_A_meerkat-70 | -6.3219 | 7.5309 | -6.0379 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-11-20 | 30 | -8.9107 | 8.9107 | CONTESTANT_A_meerkat-80 | -8.4717 | 8.4717 | -0.4391 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-11-20 | 30 | -9.0065 | 9.0065 | CONTESTANT_A_meerkat-90 | -10.4907 | 10.4907 | 1.4843 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-11-20 | 30 | -11.3315 | 15.1785 | CONTESTANT_A_eagle-5-1 | -35.2115 | 35.3811 | 23.8800 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-11-20 | 30 | -12.2991 | 14.3898 | CONTESTANT_A_eagle-11-2 | -24.9701 | 24.9701 | 12.6710 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-11-20 | 30 | -0.7826 | 3.5750 | CONTESTANT_A_eagle-44-6 | -4.1924 | 5.9952 | 3.4098 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-11-20 | 30 | -0.2613 | 2.6868 | CONTESTANT_A_eagle-66-9 | -2.1663 | 4.2658 | 1.9050 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-11-20 | 30 | 1.7621 | 2.0170 | CONTESTANT_A_eagle-88-12 | -1.2090 | 2.9866 | 2.9711 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-11-20 | 30 | 0.2236 | 2.3798 | CONTESTANT_A_whale-shark | -1.1971 | 2.5807 | 1.4208 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-11-20 | 15 | -3.5832 | 6.9202 | CONTESTANT_G_robot | -3.4591 | 6.7852 | -0.1241 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-11-20 | 15 | -4.3747 | 6.6060 | CONTESTANT_G_sloth-1 | -3.4243 | 5.8214 | -0.9504 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-11-20 | 15 | -4.4045 | 6.1510 | CONTESTANT_G_sloth-2 | -4.7053 | 6.4464 | 0.3008 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-11-20 | 15 | -1.7178 | 4.0662 | CONTESTANT_G_sloth-3 | -1.7178 | 4.0662 | 0.0000 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-11-20 | 15 | 1.7912 | 1.9713 | CONTESTANT_G_sloth-4 | 1.7912 | 1.9713 | 0.0000 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-11-20 | 15 | -4.5081 | 6.7068 | CONTESTANT_G_snail-1 | -3.5863 | 5.9389 | -0.9218 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-11-20 | 15 | -4.3553 | 6.0355 | CONTESTANT_G_snail-2 | -4.6921 | 6.3664 | 0.3368 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-11-20 | 15 | -1.4682 | 3.8926 | CONTESTANT_G_snail-3 | -1.4682 | 3.8926 | 0.0000 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-11-20 | 15 | 1.9664 | 2.0069 | CONTESTANT_G_snail-4 | 1.9664 | 2.0069 | 0.0000 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-11-20 | 15 | -1.4925 | 6.7856 | CONTESTANT_G_rabbit-1 | -4.6914 | 8.9280 | 3.1989 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-11-20 | 15 | -0.9708 | 6.4018 | CONTESTANT_G_rabbit-2 | -4.0732 | 8.6721 | 3.1024 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-11-20 | 15 | -7.0944 | 9.2529 | CONTESTANT_G_turtle | -6.7124 | 9.8356 | -0.3820 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-11-20 | 15 | -3.4710 | 9.9058 | CONTESTANT_G_koala | -3.4015 | 9.2249 | -0.0695 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-11-20 | 15 | 1.5216 | 1.2436 | CONTESTANT_G_meerkat-10 | -0.1329 | 2.0609 | 1.6545 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-11-20 | 15 | 1.0359 | 2.5219 | CONTESTANT_G_meerkat-20 | 2.8483 | 1.7412 | -1.8124 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-11-20 | 15 | 3.3105 | 1.7539 | CONTESTANT_G_meerkat-30 | 3.0071 | 1.6164 | 0.3035 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-11-20 | 15 | 4.2411 | 1.3626 | CONTESTANT_G_meerkat-40 | 4.0652 | 1.3121 | 0.1759 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-11-20 | 15 | -0.1047 | 4.1862 | CONTESTANT_G_meerkat-50 | 1.5020 | 2.5349 | -1.6067 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-11-20 | 15 | -0.3808 | 3.7050 | CONTESTANT_G_meerkat-60 | -2.8501 | 5.1610 | 2.4693 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-11-20 | 15 | -1.6888 | 7.1365 | CONTESTANT_G_meerkat-70 | -2.6275 | 7.7511 | 0.9388 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-11-20 | 15 | -2.1274 | 6.7095 | CONTESTANT_G_meerkat-80 | -2.3806 | 7.7427 | 0.2532 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-11-20 | 15 | -4.7596 | 9.9815 | CONTESTANT_G_meerkat-90 | -2.7491 | 8.0410 | -2.0105 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-11-20 | 15 | -3.6296 | 9.6787 | CONTESTANT_G_eagle-5-1 | -11.1023 | 15.1785 | 7.4728 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-11-20 | 15 | -8.5461 | 10.7785 | CONTESTANT_G_eagle-11-2 | -9.8206 | 12.6509 | 1.2745 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-11-20 | 15 | -2.2701 | 3.5928 | CONTESTANT_G_eagle-44-6 | -1.7387 | 3.5750 | -0.5314 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-11-20 | 15 | -0.8330 | 3.2912 | CONTESTANT_G_eagle-66-9 | -0.3955 | 2.6868 | -0.4375 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-11-20 | 15 | 0.0781 | 1.6965 | CONTESTANT_G_eagle-88-12 | 1.0628 | 1.0510 | -0.9848 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-11-20 | 15 | 0.2747 | 1.6976 | CONTESTANT_G_whale-shark | 0.9627 | 1.5695 | -0.6880 |

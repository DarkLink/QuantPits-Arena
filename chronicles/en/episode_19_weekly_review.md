# Episode 19 — The Week's Eagle, the Season's Crown

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-11-06; cutoff: 2026-11-13. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment.

## ⚡ TL;DR

- 2026-11-06 → 2026-11-13: 5 return sessions, 6 NAV observations including the reporting anchor; 1 scheduled rebalance.
- Period leader CONTESTANT_D_eagle-5-1: +4.2175%; end NAV 1.090256.
- Cumulative leader CONTESTANT_B_eagle-5-1: +17.9147%; end NAV 1.179147.
- 48/168 full-season contestant paths gained during this segment; median path return -1.3262%.
- Market index segment return -0.9370%; end normalized NAV 0.829440.
- Taotie -1.2331% for the segment, end NAV 0.998658; Ghost scenario -1.7996%, NAV 0.937069.
- Cumulative leader raw p=0.00193998, Bonferroni p=1; N=100,000 per matched random spec.
- At this cutoff: 72/168 full-season paths with raw p<0.05 and 37/168 with Bonferroni p<0.05 in this pool, within the visible 840-item family.

## This week's contrast

The November 6 close is the return anchor; the five return sessions are November 9–13. The November 6 decision was executed at November 9 open. This pool contains 224 participant paths: 168 full-season A–F paths and 56 G/H observation paths. The two groups retain their separate windows.

CONTESTANT_D_eagle-5-1 wins the A–F week at +4.2175%, while CONTESTANT_B_eagle-5-1 leads the full-season standings at +17.9147% (NAV 1.179147). The market index returned -0.9370% and Taotie -1.2331%; 48/168 full-season paths gained and the path median was -1.3262%. The selected winner and the typical path therefore describe different parts of this week's distribution.

For the fixed Robot handler, G−A is +0.9683 pp this week and +4.8871 pp over October 9–November 13. H−G is +0.0994 pp this week and -0.6076 pp over October 30–November 13; H−A is +1.8616 pp over that same entry window. Each difference uses identical start and end dates for its pair. Weekly differences cannot be substituted for changes in cumulative gaps.

G now has 25 return sessions / 26 NAV observations; H has 10 / 11. H/G Sloth-2/3/4 and Snail-2/3/4 remain equal over H's entry window, while the delay-1 paths have diverged. These six pairs per pool correspond to 30 across the five pools. The complete 28-animal comparisons for both reporting and entry windows remain below.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_eagle-5-1 | 4.2175 | 9.0256 | 1.0903 | 2.6140 | 0.0247798 | 1 |
| CONTESTANT_D_eagle-11-2 | 3.6996 | 17.2182 | 1.1722 | 1.0608 | 2.99997e-05 | 0.0251997 |
| CONTESTANT_D_robot | 2.1362 | 10.8567 | 1.1086 | 0.7890 | 1.99998e-05 | 0.0167998 |
| CONTESTANT_B_eagle-11-2 | 1.9965 | 15.8664 | 1.1587 | 2.2879 | 5.99994e-05 | 0.0503995 |
| CONTESTANT_D_snail-4 | 1.6502 | -4.1959 | 0.9580 | 0.5453 | 0.293267 | 1 |
| CONTESTANT_D_sloth-4 | 1.6396 | -5.6393 | 0.9436 | 0.5452 | 0.436296 | 1 |
| CONTESTANT_B_sloth-4 | 1.4042 | -6.9463 | 0.9305 | 0.5380 | 0.577444 | 1 |
| CONTESTANT_B_snail-4 | 1.3180 | -1.1913 | 0.9881 | 0.5975 | 0.0883691 | 1 |
| CONTESTANT_B_robot | 1.2620 | 14.5831 | 1.1458 | 1.3146 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_meerkat-20 | 1.1428 | 14.0389 | 1.1404 | 0.7765 | 9.9999e-06 | 0.00839992 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | 0.7773 | 17.9147 | 1.1791 | 3.5457 | 0.00193998 | 1 |
| CONTESTANT_D_eagle-11-2 | 3.6996 | 17.2182 | 1.1722 | 1.0608 | 2.99997e-05 | 0.0251997 |
| CONTESTANT_B_rabbit-1 | 1.0692 | 16.0513 | 1.1605 | 3.2716 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-11-2 | 1.9965 | 15.8664 | 1.1587 | 2.2879 | 5.99994e-05 | 0.0503995 |
| CONTESTANT_B_robot | 1.2620 | 14.5831 | 1.1458 | 1.3146 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_meerkat-20 | 1.1428 | 14.0389 | 1.1404 | 0.7765 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-2 | 0.8674 | 13.8826 | 1.1388 | 2.8287 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-44-6 | 0.4501 | 13.4432 | 1.1344 | 0.7876 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-1 | 0.2387 | 13.1669 | 1.1317 | 3.1597 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-44-6 | 0.6914 | 12.2250 | 1.1222 | 0.3555 | 9.9999e-06 | 0.00839992 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_meerkat-80 | -3.5767 | -13.5662 | 0.8643 | 3.5767 | 0.97554 | 1 |
| CONTESTANT_D_meerkat-80 | -3.6037 | -14.1035 | 0.8590 | 3.6037 | 0.98289 | 1 |
| CONTESTANT_C_meerkat-90 | -3.6740 | -15.2158 | 0.8478 | 3.6740 | 0.99211 | 1 |
| CONTESTANT_B_koala | -3.8492 | -31.1544 | 0.6885 | 3.8492 | 1 | 1 |
| CONTESTANT_A_koala | -4.0171 | -24.5139 | 0.7549 | 4.0171 | 1 | 1 |

## Six full-season contestants: A–F

Each row includes all 28 animals; no selection of winning combinations. Later entrants are reported separately below.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | -1.3251 | -1.1162 | 3 | 0.3513 | -4.0171 | 3.2003 |
| CONTESTANT_B | -0.5392 | 0.1902 | 16 | 1.9965 | -3.8492 | 1.7513 |
| CONTESTANT_C | -0.7552 | -0.3148 | 10 | 0.7822 | -3.6740 | 1.9583 |
| CONTESTANT_D | 0.0457 | 0.5589 | 18 | 4.2175 | -3.6037 | 1.4803 |
| CONTESTANT_E | -2.0778 | -2.1193 | 0 | -1.4127 | -3.1140 | 2.2267 |
| CONTESTANT_F | -1.4901 | -1.5128 | 1 | 0.0663 | -3.2088 | 1.8638 |

## All animal policies

Each row summarizes segment returns across the six full-season contestants; the range describes contestant-policy interaction.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | 0.3718 | -0.3289 | 3.6996 | -1.8085 |
| eagle-44-6 | -0.5358 | 0.0167 | 0.6914 | -2.9449 |
| eagle-5-1 | -0.0659 | -0.2171 | 4.2175 | -2.7191 |
| eagle-66-9 | -0.7456 | -0.7534 | 0.2062 | -1.8289 |
| eagle-88-12 | -1.0433 | -1.0817 | -0.1599 | -1.8154 |
| koala | -3.2489 | -3.2869 | -2.0626 | -4.0171 |
| meerkat-10 | -0.8073 | -0.8953 | 0.4263 | -1.8276 |
| meerkat-20 | -0.6624 | -0.6656 | 1.1428 | -2.0744 |
| meerkat-30 | -0.9867 | -0.4169 | 0.1046 | -3.1140 |
| meerkat-40 | -1.7372 | -1.7497 | -1.0784 | -2.3023 |
| meerkat-50 | -2.5527 | -2.5551 | -2.1643 | -2.9386 |
| meerkat-60 | -2.4410 | -2.6237 | -1.5176 | -3.2624 |
| meerkat-70 | -2.3216 | -2.3288 | -1.4117 | -3.2595 |
| meerkat-80 | -3.0325 | -3.3569 | -1.7900 | -3.6037 |
| meerkat-90 | -2.6790 | -3.0089 | -0.8130 | -3.6740 |
| rabbit-1 | -0.2982 | -0.1926 | 1.0692 | -1.4127 |
| rabbit-2 | -0.6038 | -0.3893 | 0.8674 | -2.0655 |
| robot | 0.1105 | 0.2515 | 2.1362 | -2.5508 |
| sloth-1 | -0.3701 | -0.3215 | 1.0274 | -2.1832 |
| sloth-2 | -0.4698 | -0.2806 | 0.9994 | -2.2832 |
| sloth-3 | -0.4527 | -0.2441 | 0.8100 | -1.8443 |
| sloth-4 | 0.1719 | 0.4740 | 1.6396 | -1.5396 |
| snail-1 | -0.3675 | -0.3155 | 1.0277 | -2.1911 |
| snail-2 | -0.5043 | -0.2981 | 1.0004 | -2.3109 |
| snail-3 | -0.4457 | -0.1881 | 0.7915 | -1.8075 |
| snail-4 | 0.1383 | 0.4466 | 1.6502 | -1.6033 |
| turtle | -1.3791 | -1.7754 | 1.0302 | -2.5188 |
| whale-shark | -1.7030 | -1.7153 | -1.2435 | -2.1816 |

## Mechanisms and interpretation

The leading Eagle-5-1 path is a contestant–handler result in this window. The six-contestant and all-animal tables retain the other outcomes; a selected concentrated winner does not establish a benefit for every contestant. The data above do not identify an industry, factor or liquidity cause for the negative median.

## Random-control and execution contract

The displayed p values test cumulative July 3–November 13 returns, not this five-session week. Each matched random specification has N=100,000; upper-tail p=(k+1)/(N+1) includes ties, with minimum 1/100001. The deterministic reference has p N/A. At this cutoff, 72/168 full-season paths in this pool have raw p<0.05 and 37/168 have Bonferroni p<0.05 within the complete 840-item family. These are descriptive cutoff statistics; repeated reviews and hidden research selection are not jointly covered.

Earlier signals, NAV, trades and daily control curves remain unchanged. Historical quotes retain their frozen vintage; only new sessions use the refreshed source. This remains retrospective daily-bar research without complete verified corporate actions, opening direction-limit or capacity coverage. A completed report does not establish a pre-market commitment.

## Observation participants: reporting and since-entry comparisons

These paths are excluded from full-season standings and the 840-item tests. The declared source participant is used as the reference when available, with the same animal and identical close anchors. Differences are observation returns minus reference returns in percentage points. Each window uses its own NAV ratio; the segment return difference is not the change in a cumulative gap. No inherited random-control p value is assigned. All animals remain visible, and variants are not independent market samples. Inherited signal queues can leave delayed animals temporarily equal to their source; this does not identify long-term retraining benefits.

CONTESTANT_G is a retrained branch of CONTESTANT_A.

CONTESTANT_H is a retrained branch of CONTESTANT_G.

### Reporting segment

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-11-06 | 2026-11-13 | 5 | 0.2812 | 2.9398 | CONTESTANT_A_robot | -0.6871 | 4.4003 | 0.9683 |
| CONTESTANT_G_sloth-1 | 2026-11-06 | 2026-11-13 | 5 | -0.3700 | 2.4354 | CONTESTANT_A_sloth-1 | -0.5239 | 4.0394 | 0.1539 |
| CONTESTANT_G_sloth-2 | 2026-11-06 | 2026-11-13 | 5 | -0.8169 | 1.5477 | CONTESTANT_A_sloth-2 | -1.5266 | 3.5609 | 0.7097 |
| CONTESTANT_G_sloth-3 | 2026-11-06 | 2026-11-13 | 5 | -0.5812 | 1.1987 | CONTESTANT_A_sloth-3 | -0.7397 | 2.2358 | 0.1585 |
| CONTESTANT_G_sloth-4 | 2026-11-06 | 2026-11-13 | 5 | -0.6237 | 1.9713 | CONTESTANT_A_sloth-4 | 0.2641 | 1.0496 | -0.8878 |
| CONTESTANT_G_snail-1 | 2026-11-06 | 2026-11-13 | 5 | -0.3509 | 2.4211 | CONTESTANT_A_snail-1 | -0.5153 | 3.9541 | 0.1644 |
| CONTESTANT_G_snail-2 | 2026-11-06 | 2026-11-13 | 5 | -0.8479 | 1.5346 | CONTESTANT_A_snail-2 | -1.6386 | 3.4426 | 0.7907 |
| CONTESTANT_G_snail-3 | 2026-11-06 | 2026-11-13 | 5 | -0.6259 | 1.2436 | CONTESTANT_A_snail-3 | -0.7341 | 2.2443 | 0.1083 |
| CONTESTANT_G_snail-4 | 2026-11-06 | 2026-11-13 | 5 | -0.6688 | 2.0069 | CONTESTANT_A_snail-4 | 0.3513 | 1.1067 | -1.0202 |
| CONTESTANT_G_rabbit-1 | 2026-11-06 | 2026-11-13 | 5 | 0.1259 | 5.1405 | CONTESTANT_A_rabbit-1 | -0.4809 | 5.7320 | 0.6068 |
| CONTESTANT_G_rabbit-2 | 2026-11-06 | 2026-11-13 | 5 | 0.0092 | 5.0414 | CONTESTANT_A_rabbit-2 | -0.5143 | 5.8665 | 0.5236 |
| CONTESTANT_G_turtle | 2026-11-06 | 2026-11-13 | 5 | -1.5237 | 3.6401 | CONTESTANT_A_turtle | -2.5188 | 4.6787 | 0.9951 |
| CONTESTANT_G_koala | 2026-11-06 | 2026-11-13 | 5 | -2.8687 | 3.2176 | CONTESTANT_A_koala | -4.0171 | 4.0171 | 1.1484 |
| CONTESTANT_G_meerkat-10 | 2026-11-06 | 2026-11-13 | 5 | 0.3056 | 0.6809 | CONTESTANT_A_meerkat-10 | -1.4252 | 1.4937 | 1.7308 |
| CONTESTANT_G_meerkat-20 | 2026-11-06 | 2026-11-13 | 5 | -0.9131 | 1.7412 | CONTESTANT_A_meerkat-20 | 0.0166 | 1.1198 | -0.9297 |
| CONTESTANT_G_meerkat-30 | 2026-11-06 | 2026-11-13 | 5 | -1.0543 | 1.6164 | CONTESTANT_A_meerkat-30 | -0.0267 | 0.8720 | -1.0276 |
| CONTESTANT_G_meerkat-40 | 2026-11-06 | 2026-11-13 | 5 | -0.4960 | 1.3121 | CONTESTANT_A_meerkat-40 | -1.7515 | 2.3455 | 1.2555 |
| CONTESTANT_G_meerkat-50 | 2026-11-06 | 2026-11-13 | 5 | -1.8813 | 1.8813 | CONTESTANT_A_meerkat-50 | -2.3994 | 2.8619 | 0.5182 |
| CONTESTANT_G_meerkat-60 | 2026-11-06 | 2026-11-13 | 5 | -3.6653 | 3.6653 | CONTESTANT_A_meerkat-60 | -1.5176 | 1.7648 | -2.1477 |
| CONTESTANT_G_meerkat-70 | 2026-11-06 | 2026-11-13 | 5 | -3.3991 | 3.3991 | CONTESTANT_A_meerkat-70 | -2.6573 | 2.6573 | -0.7418 |
| CONTESTANT_G_meerkat-80 | 2026-11-06 | 2026-11-13 | 5 | -2.9603 | 2.9603 | CONTESTANT_A_meerkat-80 | -3.5767 | 3.5767 | 0.6164 |
| CONTESTANT_G_meerkat-90 | 2026-11-06 | 2026-11-13 | 5 | -3.0610 | 3.0610 | CONTESTANT_A_meerkat-90 | -3.0075 | 3.0075 | -0.0536 |
| CONTESTANT_G_eagle-5-1 | 2026-11-06 | 2026-11-13 | 5 | -0.8519 | 4.3170 | CONTESTANT_A_eagle-5-1 | -2.7191 | 8.8813 | 1.8672 |
| CONTESTANT_G_eagle-11-2 | 2026-11-06 | 2026-11-13 | 5 | 0.2913 | 5.1766 | CONTESTANT_A_eagle-11-2 | -0.4352 | 7.3746 | 0.7265 |
| CONTESTANT_G_eagle-44-6 | 2026-11-06 | 2026-11-13 | 5 | -0.1639 | 2.0562 | CONTESTANT_A_eagle-44-6 | -0.4167 | 2.2108 | 0.2529 |
| CONTESTANT_G_eagle-66-9 | 2026-11-06 | 2026-11-13 | 5 | -0.8951 | 1.5530 | CONTESTANT_A_eagle-66-9 | -0.9277 | 1.8953 | 0.0327 |
| CONTESTANT_G_eagle-88-12 | 2026-11-06 | 2026-11-13 | 5 | -0.6374 | 1.0510 | CONTESTANT_A_eagle-88-12 | -1.3046 | 1.5446 | 0.6672 |
| CONTESTANT_G_whale-shark | 2026-11-06 | 2026-11-13 | 5 | -1.3057 | 1.4381 | CONTESTANT_A_whale-shark | -1.6743 | 1.6743 | 0.3686 |
| CONTESTANT_H_robot | 2026-11-06 | 2026-11-13 | 5 | 0.3806 | 3.5422 | CONTESTANT_G_robot | 0.2812 | 2.9398 | 0.0994 |
| CONTESTANT_H_sloth-1 | 2026-11-06 | 2026-11-13 | 5 | -0.4090 | 2.3249 | CONTESTANT_G_sloth-1 | -0.3700 | 2.4354 | -0.0390 |
| CONTESTANT_H_sloth-2 | 2026-11-06 | 2026-11-13 | 5 | -0.8169 | 1.5477 | CONTESTANT_G_sloth-2 | -0.8169 | 1.5477 | -0.0000 |
| CONTESTANT_H_sloth-3 | 2026-11-06 | 2026-11-13 | 5 | -0.5812 | 1.1987 | CONTESTANT_G_sloth-3 | -0.5812 | 1.1987 | 0.0000 |
| CONTESTANT_H_sloth-4 | 2026-11-06 | 2026-11-13 | 5 | -0.6237 | 1.9713 | CONTESTANT_G_sloth-4 | -0.6237 | 1.9713 | -0.0000 |
| CONTESTANT_H_snail-1 | 2026-11-06 | 2026-11-13 | 5 | -0.3790 | 2.3111 | CONTESTANT_G_snail-1 | -0.3509 | 2.4211 | -0.0281 |
| CONTESTANT_H_snail-2 | 2026-11-06 | 2026-11-13 | 5 | -0.8479 | 1.5346 | CONTESTANT_G_snail-2 | -0.8479 | 1.5346 | 0.0000 |
| CONTESTANT_H_snail-3 | 2026-11-06 | 2026-11-13 | 5 | -0.6259 | 1.2436 | CONTESTANT_G_snail-3 | -0.6259 | 1.2436 | 0.0000 |
| CONTESTANT_H_snail-4 | 2026-11-06 | 2026-11-13 | 5 | -0.6688 | 2.0069 | CONTESTANT_G_snail-4 | -0.6688 | 2.0069 | 0.0000 |
| CONTESTANT_H_rabbit-1 | 2026-11-06 | 2026-11-13 | 5 | 0.0604 | 3.8209 | CONTESTANT_G_rabbit-1 | 0.1259 | 5.1405 | -0.0655 |
| CONTESTANT_H_rabbit-2 | 2026-11-06 | 2026-11-13 | 5 | 0.0987 | 3.8227 | CONTESTANT_G_rabbit-2 | 0.0092 | 5.0414 | 0.0895 |
| CONTESTANT_H_turtle | 2026-11-06 | 2026-11-13 | 5 | -1.4816 | 3.5044 | CONTESTANT_G_turtle | -1.5237 | 3.6401 | 0.0421 |
| CONTESTANT_H_koala | 2026-11-06 | 2026-11-13 | 5 | -2.3399 | 3.1349 | CONTESTANT_G_koala | -2.8687 | 3.2176 | 0.5287 |
| CONTESTANT_H_meerkat-10 | 2026-11-06 | 2026-11-13 | 5 | -0.8832 | 1.1052 | CONTESTANT_G_meerkat-10 | 0.3056 | 0.6809 | -1.1888 |
| CONTESTANT_H_meerkat-20 | 2026-11-06 | 2026-11-13 | 5 | -1.8504 | 2.5219 | CONTESTANT_G_meerkat-20 | -0.9131 | 1.7412 | -0.9372 |
| CONTESTANT_H_meerkat-30 | 2026-11-06 | 2026-11-13 | 5 | -1.0406 | 1.7539 | CONTESTANT_G_meerkat-30 | -1.0543 | 1.6164 | 0.0137 |
| CONTESTANT_H_meerkat-40 | 2026-11-06 | 2026-11-13 | 5 | -0.1915 | 1.3626 | CONTESTANT_G_meerkat-40 | -0.4960 | 1.3121 | 0.3045 |
| CONTESTANT_H_meerkat-50 | 2026-11-06 | 2026-11-13 | 5 | -2.3343 | 2.3343 | CONTESTANT_G_meerkat-50 | -1.8813 | 1.8813 | -0.4530 |
| CONTESTANT_H_meerkat-60 | 2026-11-06 | 2026-11-13 | 5 | -2.6346 | 2.6833 | CONTESTANT_G_meerkat-60 | -3.6653 | 3.6653 | 1.0307 |
| CONTESTANT_H_meerkat-70 | 2026-11-06 | 2026-11-13 | 5 | -2.5858 | 2.5858 | CONTESTANT_G_meerkat-70 | -3.3991 | 3.3991 | 0.8133 |
| CONTESTANT_H_meerkat-80 | 2026-11-06 | 2026-11-13 | 5 | -2.3139 | 2.4900 | CONTESTANT_G_meerkat-80 | -2.9603 | 2.9603 | 0.6464 |
| CONTESTANT_H_meerkat-90 | 2026-11-06 | 2026-11-13 | 5 | -3.1204 | 3.1204 | CONTESTANT_G_meerkat-90 | -3.0610 | 3.0610 | -0.0594 |
| CONTESTANT_H_eagle-5-1 | 2026-11-06 | 2026-11-13 | 5 | -1.2352 | 5.2733 | CONTESTANT_G_eagle-5-1 | -0.8519 | 4.3170 | -0.3832 |
| CONTESTANT_H_eagle-11-2 | 2026-11-06 | 2026-11-13 | 5 | 0.5564 | 4.9472 | CONTESTANT_G_eagle-11-2 | 0.2913 | 5.1766 | 0.2651 |
| CONTESTANT_H_eagle-44-6 | 2026-11-06 | 2026-11-13 | 5 | -0.2902 | 1.9044 | CONTESTANT_G_eagle-44-6 | -0.1639 | 2.0562 | -0.1263 |
| CONTESTANT_H_eagle-66-9 | 2026-11-06 | 2026-11-13 | 5 | -1.1685 | 1.9149 | CONTESTANT_G_eagle-66-9 | -0.8951 | 1.5530 | -0.2734 |
| CONTESTANT_H_eagle-88-12 | 2026-11-06 | 2026-11-13 | 5 | -1.1870 | 1.5076 | CONTESTANT_G_eagle-88-12 | -0.6374 | 1.0510 | -0.5496 |
| CONTESTANT_H_whale-shark | 2026-11-06 | 2026-11-13 | 5 | -1.5382 | 1.5382 | CONTESTANT_G_whale-shark | -1.3057 | 1.4381 | -0.2325 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-11-13 | 25 | -0.1229 | 2.9398 | CONTESTANT_A_robot | -5.0099 | 5.7954 | 4.8871 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-11-13 | 25 | -0.6469 | 2.5397 | CONTESTANT_A_sloth-1 | -1.6884 | 4.0394 | 1.0414 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-11-13 | 25 | -0.7039 | 2.9218 | CONTESTANT_A_sloth-2 | -3.5695 | 3.8465 | 2.8656 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-11-13 | 25 | -0.7922 | 2.5415 | CONTESTANT_A_sloth-3 | -1.2540 | 2.3347 | 0.4618 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-11-13 | 25 | -3.5674 | 5.5199 | CONTESTANT_A_sloth-4 | -2.7059 | 5.5199 | -0.8615 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-11-13 | 25 | -0.7714 | 2.5290 | CONTESTANT_A_snail-1 | -1.5572 | 3.9541 | 0.7858 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-11-13 | 25 | -0.6427 | 2.9098 | CONTESTANT_A_snail-2 | -2.8216 | 3.4426 | 2.1789 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-11-13 | 25 | -0.8975 | 2.6750 | CONTESTANT_A_snail-3 | -1.3160 | 2.4658 | 0.4185 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-11-13 | 25 | -3.6851 | 5.6050 | CONTESTANT_A_snail-4 | -2.6959 | 5.6050 | -0.9892 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-11-13 | 25 | -7.0435 | 9.4072 | CONTESTANT_A_rabbit-1 | -4.5008 | 8.9026 | -2.5427 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-11-13 | 25 | -6.3782 | 9.0600 | CONTESTANT_A_rabbit-2 | -3.5951 | 8.6057 | -2.7830 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-11-13 | 25 | -11.4060 | 11.4060 | CONTESTANT_A_turtle | -14.4713 | 14.4713 | 3.0652 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-11-13 | 25 | -6.2847 | 8.7628 | CONTESTANT_A_koala | -6.0242 | 7.6148 | -0.2604 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-11-13 | 25 | 2.7173 | 2.0082 | CONTESTANT_A_meerkat-10 | 0.1686 | 2.8303 | 2.5487 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-11-13 | 25 | 1.8328 | 3.0861 | CONTESTANT_A_meerkat-20 | 2.0056 | 2.4347 | -0.1729 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-11-13 | 25 | 0.3300 | 3.2902 | CONTESTANT_A_meerkat-30 | -0.7415 | 4.2684 | 1.0715 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-11-13 | 25 | 1.9918 | 2.1530 | CONTESTANT_A_meerkat-40 | 1.3679 | 3.0262 | 0.6239 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-11-13 | 25 | -1.9672 | 3.4163 | CONTESTANT_A_meerkat-50 | -2.2784 | 3.2327 | 0.3112 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-11-13 | 25 | -6.3816 | 6.3816 | CONTESTANT_A_meerkat-60 | -4.1214 | 5.5113 | -2.2602 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-11-13 | 25 | -9.3753 | 9.9949 | CONTESTANT_A_meerkat-70 | -6.1865 | 7.5309 | -3.1889 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-11-13 | 25 | -5.1115 | 7.0505 | CONTESTANT_A_meerkat-80 | -7.1992 | 7.7183 | 2.0876 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-11-13 | 25 | -5.1364 | 6.7039 | CONTESTANT_A_meerkat-90 | -6.2467 | 8.3688 | 1.1103 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-11-13 | 25 | 0.0226 | 4.3170 | CONTESTANT_A_eagle-5-1 | -28.3275 | 28.3275 | 28.3500 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-11-13 | 25 | -4.7947 | 7.3343 | CONTESTANT_A_eagle-11-2 | -16.5709 | 16.7352 | 11.7761 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-11-13 | 25 | 0.7801 | 2.3547 | CONTESTANT_A_eagle-44-6 | -1.0093 | 3.1799 | 1.7895 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-11-13 | 25 | 0.9007 | 2.2929 | CONTESTANT_A_eagle-66-9 | 0.2562 | 2.0988 | 0.6445 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-11-13 | 25 | 1.4582 | 2.0170 | CONTESTANT_A_eagle-88-12 | -0.0694 | 2.1262 | 1.5275 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-11-13 | 25 | -0.1473 | 2.3798 | CONTESTANT_A_whale-shark | -1.2599 | 2.5807 | 1.1126 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-11-13 | 10 | -0.0841 | 3.5422 | CONTESTANT_G_robot | 0.5235 | 2.9398 | -0.6076 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-11-13 | 10 | 0.0087 | 2.3249 | CONTESTANT_G_sloth-1 | 0.0479 | 2.4354 | -0.0392 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-11-13 | 10 | 0.2845 | 1.5477 | CONTESTANT_G_sloth-2 | 0.2845 | 1.5477 | 0.0000 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-11-13 | 10 | 1.2199 | 1.1987 | CONTESTANT_G_sloth-3 | 1.2199 | 1.1987 | 0.0000 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-11-13 | 10 | 1.7270 | 1.9713 | CONTESTANT_G_sloth-4 | 1.7270 | 1.9713 | 0.0000 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-11-13 | 10 | -0.0087 | 2.3111 | CONTESTANT_G_snail-1 | 0.0195 | 2.4211 | -0.0282 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-11-13 | 10 | 0.2261 | 1.5346 | CONTESTANT_G_snail-2 | 0.2261 | 1.5346 | 0.0000 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-11-13 | 10 | 1.2477 | 1.2436 | CONTESTANT_G_snail-3 | 1.2477 | 1.2436 | 0.0000 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-11-13 | 10 | 1.7479 | 2.0069 | CONTESTANT_G_snail-4 | 1.7479 | 2.0069 | 0.0000 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-11-13 | 10 | 1.1731 | 3.8209 | CONTESTANT_G_rabbit-1 | -0.7277 | 5.1405 | 1.9008 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-11-13 | 10 | 1.2322 | 3.8227 | CONTESTANT_G_rabbit-2 | -0.2597 | 5.0414 | 1.4919 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-11-13 | 10 | -1.7003 | 3.9842 | CONTESTANT_G_turtle | -0.5911 | 3.9193 | -1.1092 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-11-13 | 10 | 2.9681 | 3.8960 | CONTESTANT_G_koala | 1.9399 | 4.2056 | 1.0283 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-11-13 | 10 | 0.8857 | 1.2436 | CONTESTANT_G_meerkat-10 | 1.2743 | 0.9505 | -0.3886 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-11-13 | 10 | -0.1094 | 2.5219 | CONTESTANT_G_meerkat-20 | 0.3720 | 1.7412 | -0.4814 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-11-13 | 10 | 1.4508 | 1.7539 | CONTESTANT_G_meerkat-30 | 1.3119 | 1.6164 | 0.1389 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-11-13 | 10 | 1.8328 | 1.3626 | CONTESTANT_G_meerkat-40 | 1.6954 | 1.3121 | 0.1375 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-11-13 | 10 | 1.3593 | 2.7820 | CONTESTANT_G_meerkat-50 | 1.2814 | 2.5349 | 0.0779 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-11-13 | 10 | 0.0416 | 3.2836 | CONTESTANT_G_meerkat-60 | -2.1927 | 4.5193 | 2.2342 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-11-13 | 10 | 1.7160 | 3.9204 | CONTESTANT_G_meerkat-70 | 0.6884 | 4.6097 | 1.0276 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-11-13 | 10 | 1.3752 | 3.3709 | CONTESTANT_G_meerkat-80 | 1.6909 | 3.8948 | -0.3157 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-11-13 | 10 | 1.0445 | 4.4956 | CONTESTANT_G_meerkat-90 | 1.3871 | 4.1299 | -0.3426 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-11-13 | 10 | -0.5595 | 5.2733 | CONTESTANT_G_eagle-5-1 | 0.2811 | 4.3170 | -0.8406 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-11-13 | 10 | -2.5689 | 5.1868 | CONTESTANT_G_eagle-11-2 | -2.1042 | 5.1766 | -0.4648 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-11-13 | 10 | -0.5586 | 1.9044 | CONTESTANT_G_eagle-44-6 | -0.1910 | 2.0562 | -0.3676 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-11-13 | 10 | 0.5783 | 1.9149 | CONTESTANT_G_eagle-66-9 | 0.7650 | 1.5530 | -0.1867 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-11-13 | 10 | 0.1698 | 1.6064 | CONTESTANT_G_eagle-88-12 | 0.7610 | 1.0510 | -0.5912 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-11-13 | 10 | 0.0921 | 1.6976 | CONTESTANT_G_whale-shark | 0.5890 | 1.5695 | -0.4969 |

# Episode 24 — Eagles Return to the 300 Pools

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-12-11; cutoff: 2026-12-18. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment. CONTESTANT_I, CONTESTANT_J, CONTESTANT_K enter the full-season standings through retrospective replay from 2026-07-03. They are fusion models trained in June 2026.

## ⚡ TL;DR

- From 2026-12-11 to 2026-12-18, 5 return sessions and 6 NAV observations including the reporting anchor. 1 scheduled rebalance (2026-12-14 at the open).
- Period leader CONTESTANT_A_eagle-5-1: +2.0675%; end NAV 0.808590.
- Cumulative leader CONTESTANT_B_eagle-5-1: +25.3575%; end NAV 1.253575.
- 112/252 full-season paths gained during this segment. The median was -0.0819%.
- Market index segment return +0.0238%; end normalized NAV 0.824155.
- Taotie -0.0947% for the segment, end NAV 0.997784; Ghost scenario -0.2058%, NAV 0.932936.
- Cumulative leader raw p=0.000349997, Bonferroni p=0.440996; N=100,000 per matched random spec.
- At this cutoff, 139/252 paths had raw p<0.05 and 65/252 had Bonferroni p<0.05 within the 1,260-item five-pool family.

## This week in the arena

Two 300 pools awarded their weekly lead to A’s Eagle-5-1. Meerkats took the other three pools, including I in CSI 500. All five cumulative leaders still belonged to B. Each weekly winner ended below its inception NAV of 1.0000.

Across the five pools, **587/1,260** full-season paths gained on the week. Daily gainers numbered **1,096/1,260** on December 14 and **283/1,260** on December 18. CSI 1000 had just **3/252** daily gainers on Friday.

At the December 18 close, CONTESTANT_A_eagle-5-1 had gained +2.07% over five sessions, ending at NAV 0.808590. CONTESTANT_B_eagle-5-1 retained the cumulative lead at NAV 1.253575. The daily count of advancing full-season paths went from 224/252 on Monday to 123/252 on Friday. Taotie held an average end-of-day cash share of 42.49% during the five sessions. Its weekly return was -0.09% while the index returned +0.02%.

For Robot, G gained -0.19 percentage points relative to A over this week and +5.22 since October 9. H’s lead over G was -0.17 points for the week and -1.94 since October 30. These comparisons use identical animals and dates.

The cumulative counts changed from the previous five-pool release’s 620 raw and 219 adjusted values below 0.05 to 626 and 226. These counts describe the updated cumulative window.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_eagle-5-1 | 2.0675 | -19.1410 | 0.8086 | 1.2544 | 0.886981 | 1 |
| CONTESTANT_J_eagle-5-1 | 1.6604 | 2.1917 | 1.0219 | 0.9660 | 0.121319 | 1 |
| CONTESTANT_I_eagle-5-1 | 1.5097 | 3.4841 | 1.0348 | 0.5216 | 0.095829 | 1 |
| CONTESTANT_K_eagle-5-1 | 1.3689 | 11.2232 | 1.1122 | 0.3508 | 0.0174298 | 1 |
| CONTESTANT_B_eagle-5-1 | 1.3092 | 25.3575 | 1.2536 | 0.3807 | 0.000349997 | 0.440996 |
| CONTESTANT_A_eagle-11-2 | 1.2539 | -4.8577 | 0.9514 | 0.8551 | 0.308697 | 1 |
| CONTESTANT_A_sloth-2 | 1.2535 | -3.9776 | 0.9602 | 0.9768 | 0.238788 | 1 |
| CONTESTANT_A_snail-2 | 1.2408 | -8.4369 | 0.9156 | 0.8621 | 0.655943 | 1 |
| CONTESTANT_A_sloth-4 | 1.2113 | -11.8847 | 0.8812 | 0.9202 | 0.896811 | 1 |
| CONTESTANT_A_snail-4 | 1.1770 | -11.1453 | 0.8885 | 0.9241 | 0.859841 | 1 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | 1.3092 | 25.3575 | 1.2536 | 0.3807 | 0.000349997 | 0.440996 |
| CONTESTANT_B_rabbit-1 | -0.4027 | 21.7114 | 1.2171 | 1.1255 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_eagle-11-2 | 0.0140 | 21.0048 | 1.2100 | 0.3826 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_J_rabbit-1 | -0.1564 | 19.7856 | 1.1979 | 1.2506 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_rabbit-2 | -0.4935 | 19.7722 | 1.1977 | 1.1362 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_eagle-11-2 | -1.0596 | 19.4152 | 1.1942 | 1.0596 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_K_rabbit-1 | -0.1807 | 19.0467 | 1.1905 | 1.1495 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_robot | 0.2477 | 18.9294 | 1.1893 | 0.2456 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_rabbit-1 | -0.4544 | 18.7688 | 1.1877 | 1.0342 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_rabbit-2 | 0.2117 | 17.0072 | 1.1701 | 1.2718 | 9.9999e-06 | 0.0125999 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_meerkat-90 | -1.3325 | -22.8065 | 0.7719 | 1.7748 | 0.99999 | 1 |
| CONTESTANT_C_koala | -1.3858 | -30.8794 | 0.6912 | 1.5533 | 1 | 1 |
| CONTESTANT_B_meerkat-90 | -1.3933 | -28.1872 | 0.7181 | 1.5421 | 1 | 1 |
| CONTESTANT_K_meerkat-80 | -1.6336 | -14.1571 | 0.8584 | 2.1393 | 0.9666 | 1 |
| CONTESTANT_J_meerkat-80 | -1.9781 | -19.8298 | 0.8017 | 2.6285 | 0.99951 | 1 |

## Full-season contestants

Each row includes all 28 animals for one contestant.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | 0.3073 | 0.0444 | 14 | 2.0675 | -0.9123 | 1.0709 |
| CONTESTANT_B | -0.0709 | -0.1011 | 12 | 1.3092 | -1.3933 | 0.8888 |
| CONTESTANT_C | -0.0321 | 0.0425 | 15 | 0.9198 | -1.3858 | 0.7990 |
| CONTESTANT_D | -0.3218 | -0.2529 | 4 | 0.3025 | -1.3325 | 0.9313 |
| CONTESTANT_E | -0.0645 | -0.0622 | 13 | 0.8489 | -1.2737 | 1.1758 |
| CONTESTANT_F | 0.2173 | 0.0527 | 15 | 1.1766 | -0.8831 | 0.7869 |
| CONTESTANT_I | -0.0770 | -0.1202 | 11 | 1.5097 | -1.2750 | 0.8835 |
| CONTESTANT_J | 0.0332 | 0.0074 | 15 | 1.6604 | -1.9781 | 0.9305 |
| CONTESTANT_K | 0.0846 | -0.1371 | 13 | 1.3689 | -1.6336 | 0.8359 |

## All animal policies

Each row summarizes segment returns for one animal across all full-season contestants.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | 0.4614 | 0.5644 | 1.2539 | -1.0596 |
| eagle-44-6 | -0.0935 | -0.0692 | 0.3281 | -0.4006 |
| eagle-5-1 | 0.6495 | 1.3092 | 2.0675 | -0.7929 |
| eagle-66-9 | -0.1119 | -0.1103 | 0.1989 | -0.2501 |
| eagle-88-12 | -0.2200 | -0.2395 | -0.0056 | -0.4105 |
| koala | -0.3275 | -0.3772 | 0.6207 | -1.3858 |
| meerkat-10 | -0.0265 | 0.0165 | 0.5959 | -0.5650 |
| meerkat-20 | -0.2481 | -0.3136 | 0.2197 | -0.4109 |
| meerkat-30 | -0.3078 | -0.2723 | 0.2647 | -0.8831 |
| meerkat-40 | -0.0556 | -0.2369 | 0.8489 | -0.7950 |
| meerkat-50 | -0.3336 | -0.2242 | 0.3577 | -1.2903 |
| meerkat-60 | -0.3383 | -0.3245 | 0.3025 | -0.7900 |
| meerkat-70 | -0.5753 | -0.5749 | 0.1399 | -1.3162 |
| meerkat-80 | -0.7265 | -0.5701 | 0.3241 | -1.9781 |
| meerkat-90 | -0.9597 | -1.2535 | -0.2061 | -1.3933 |
| rabbit-1 | -0.1006 | -0.1564 | 0.9198 | -0.4544 |
| rabbit-2 | -0.1817 | -0.1078 | 0.4014 | -0.6082 |
| robot | 0.0072 | -0.0816 | 0.6423 | -0.4650 |
| sloth-1 | 0.2305 | 0.0234 | 1.1699 | -0.2519 |
| sloth-2 | 0.5459 | 0.6516 | 1.2535 | -0.5666 |
| sloth-3 | 0.4994 | 0.5264 | 1.1728 | -0.4862 |
| sloth-4 | 0.4959 | 0.3076 | 1.2113 | -0.1513 |
| snail-1 | 0.2396 | 0.0793 | 1.1766 | -0.2724 |
| snail-2 | 0.5514 | 0.7147 | 1.2408 | -0.5705 |
| snail-3 | 0.5020 | 0.5516 | 1.1596 | -0.4913 |
| snail-4 | 0.4679 | 0.1706 | 1.1770 | -0.2539 |
| turtle | 0.3403 | 0.4157 | 0.9069 | -0.6043 |
| whale-shark | -0.1476 | -0.1219 | 0.0017 | -0.3554 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 2.8604 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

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
| CONTESTANT_G_robot | 2026-12-11 | 2026-12-18 | 5 | 0.4534 | 0.4283 | CONTESTANT_A_robot | 0.6423 | 0.5119 | -0.1890 |
| CONTESTANT_G_sloth-1 | 2026-12-11 | 2026-12-18 | 5 | 0.7150 | 0.5657 | CONTESTANT_A_sloth-1 | 0.7315 | 0.8102 | -0.0165 |
| CONTESTANT_G_sloth-2 | 2026-12-11 | 2026-12-18 | 5 | 0.8550 | 0.5681 | CONTESTANT_A_sloth-2 | 1.2535 | 0.9768 | -0.3985 |
| CONTESTANT_G_sloth-3 | 2026-12-11 | 2026-12-18 | 5 | 1.0831 | 0.7091 | CONTESTANT_A_sloth-3 | 1.1728 | 1.0221 | -0.0898 |
| CONTESTANT_G_sloth-4 | 2026-12-11 | 2026-12-18 | 5 | 0.4459 | 0.6444 | CONTESTANT_A_sloth-4 | 1.2113 | 0.9202 | -0.7654 |
| CONTESTANT_G_snail-1 | 2026-12-11 | 2026-12-18 | 5 | 0.7228 | 0.5805 | CONTESTANT_A_snail-1 | 0.7248 | 0.8118 | -0.0019 |
| CONTESTANT_G_snail-2 | 2026-12-11 | 2026-12-18 | 5 | 0.8863 | 0.5940 | CONTESTANT_A_snail-2 | 1.2408 | 0.8621 | -0.3545 |
| CONTESTANT_G_snail-3 | 2026-12-11 | 2026-12-18 | 5 | 0.9750 | 0.6483 | CONTESTANT_A_snail-3 | 1.1596 | 1.0411 | -0.1845 |
| CONTESTANT_G_snail-4 | 2026-12-11 | 2026-12-18 | 5 | 0.7178 | 0.7314 | CONTESTANT_A_snail-4 | 1.1770 | 0.9241 | -0.4593 |
| CONTESTANT_G_rabbit-1 | 2026-12-11 | 2026-12-18 | 5 | -0.1175 | 1.5658 | CONTESTANT_A_rabbit-1 | -0.0413 | 0.2451 | -0.0762 |
| CONTESTANT_G_rabbit-2 | 2026-12-11 | 2026-12-18 | 5 | -0.0958 | 1.8722 | CONTESTANT_A_rabbit-2 | 0.0906 | 0.7601 | -0.1864 |
| CONTESTANT_G_turtle | 2026-12-11 | 2026-12-18 | 5 | 0.6424 | 0.6919 | CONTESTANT_A_turtle | 0.4789 | 1.0721 | 0.1634 |
| CONTESTANT_G_koala | 2026-12-11 | 2026-12-18 | 5 | -0.5698 | 1.0995 | CONTESTANT_A_koala | -0.4022 | 1.4150 | -0.1675 |
| CONTESTANT_G_meerkat-10 | 2026-12-11 | 2026-12-18 | 5 | -0.2132 | 0.3564 | CONTESTANT_A_meerkat-10 | 0.1772 | 0.3725 | -0.3904 |
| CONTESTANT_G_meerkat-20 | 2026-12-11 | 2026-12-18 | 5 | -0.4403 | 1.2841 | CONTESTANT_A_meerkat-20 | -0.3521 | 1.1138 | -0.0882 |
| CONTESTANT_G_meerkat-30 | 2026-12-11 | 2026-12-18 | 5 | -0.6935 | 0.9754 | CONTESTANT_A_meerkat-30 | -0.1660 | 1.6985 | -0.5275 |
| CONTESTANT_G_meerkat-40 | 2026-12-11 | 2026-12-18 | 5 | -0.5621 | 0.8185 | CONTESTANT_A_meerkat-40 | -0.4829 | 0.9947 | -0.0792 |
| CONTESTANT_G_meerkat-50 | 2026-12-11 | 2026-12-18 | 5 | -0.2854 | 0.9590 | CONTESTANT_A_meerkat-50 | -0.1947 | 1.3257 | -0.0907 |
| CONTESTANT_G_meerkat-60 | 2026-12-11 | 2026-12-18 | 5 | 0.4001 | 1.6893 | CONTESTANT_A_meerkat-60 | -0.5479 | 1.9968 | 0.9480 |
| CONTESTANT_G_meerkat-70 | 2026-12-11 | 2026-12-18 | 5 | -0.7985 | 1.7154 | CONTESTANT_A_meerkat-70 | -0.5372 | 1.9902 | -0.2613 |
| CONTESTANT_G_meerkat-80 | 2026-12-11 | 2026-12-18 | 5 | -0.8538 | 1.4430 | CONTESTANT_A_meerkat-80 | -0.7251 | 2.1057 | -0.1287 |
| CONTESTANT_G_meerkat-90 | 2026-12-11 | 2026-12-18 | 5 | -0.6958 | 1.5601 | CONTESTANT_A_meerkat-90 | -0.9123 | 1.8367 | 0.2165 |
| CONTESTANT_G_eagle-5-1 | 2026-12-11 | 2026-12-18 | 5 | 0.8242 | 0.6621 | CONTESTANT_A_eagle-5-1 | 2.0675 | 1.2544 | -1.2433 |
| CONTESTANT_G_eagle-11-2 | 2026-12-11 | 2026-12-18 | 5 | 0.4856 | 0.4034 | CONTESTANT_A_eagle-11-2 | 1.2539 | 0.8551 | -0.7683 |
| CONTESTANT_G_eagle-44-6 | 2026-12-11 | 2026-12-18 | 5 | -0.0906 | 0.9400 | CONTESTANT_A_eagle-44-6 | -0.0099 | 0.5211 | -0.0807 |
| CONTESTANT_G_eagle-66-9 | 2026-12-11 | 2026-12-18 | 5 | -0.0140 | 0.6825 | CONTESTANT_A_eagle-66-9 | -0.0018 | 0.6096 | -0.0122 |
| CONTESTANT_G_eagle-88-12 | 2026-12-11 | 2026-12-18 | 5 | -0.3508 | 1.1570 | CONTESTANT_A_eagle-88-12 | -0.0567 | 0.8758 | -0.2941 |
| CONTESTANT_G_whale-shark | 2026-12-11 | 2026-12-18 | 5 | -0.3153 | 1.1417 | CONTESTANT_A_whale-shark | -0.3476 | 1.0615 | 0.0323 |
| CONTESTANT_H_robot | 2026-12-11 | 2026-12-18 | 5 | 0.2881 | 0.4156 | CONTESTANT_G_robot | 0.4534 | 0.4283 | -0.1653 |
| CONTESTANT_H_sloth-1 | 2026-12-11 | 2026-12-18 | 5 | 0.6860 | 0.5537 | CONTESTANT_G_sloth-1 | 0.7150 | 0.5657 | -0.0290 |
| CONTESTANT_H_sloth-2 | 2026-12-11 | 2026-12-18 | 5 | 0.9728 | 0.5257 | CONTESTANT_G_sloth-2 | 0.8550 | 0.5681 | 0.1178 |
| CONTESTANT_H_sloth-3 | 2026-12-11 | 2026-12-18 | 5 | 1.4848 | 0.6655 | CONTESTANT_G_sloth-3 | 1.0831 | 0.7091 | 0.4017 |
| CONTESTANT_H_sloth-4 | 2026-12-11 | 2026-12-18 | 5 | -0.0044 | 0.9265 | CONTESTANT_G_sloth-4 | 0.4459 | 0.6444 | -0.4503 |
| CONTESTANT_H_snail-1 | 2026-12-11 | 2026-12-18 | 5 | 0.7343 | 0.5679 | CONTESTANT_G_snail-1 | 0.7228 | 0.5805 | 0.0115 |
| CONTESTANT_H_snail-2 | 2026-12-11 | 2026-12-18 | 5 | 1.1291 | 0.4975 | CONTESTANT_G_snail-2 | 0.8863 | 0.5940 | 0.2428 |
| CONTESTANT_H_snail-3 | 2026-12-11 | 2026-12-18 | 5 | 1.4116 | 0.6059 | CONTESTANT_G_snail-3 | 0.9750 | 0.6483 | 0.4366 |
| CONTESTANT_H_snail-4 | 2026-12-11 | 2026-12-18 | 5 | 0.3110 | 0.8430 | CONTESTANT_G_snail-4 | 0.7178 | 0.7314 | -0.4068 |
| CONTESTANT_H_rabbit-1 | 2026-12-11 | 2026-12-18 | 5 | -0.0795 | 1.1898 | CONTESTANT_G_rabbit-1 | -0.1175 | 1.5658 | 0.0380 |
| CONTESTANT_H_rabbit-2 | 2026-12-11 | 2026-12-18 | 5 | 0.3648 | 0.8578 | CONTESTANT_G_rabbit-2 | -0.0958 | 1.8722 | 0.4606 |
| CONTESTANT_H_turtle | 2026-12-11 | 2026-12-18 | 5 | 0.7909 | 0.7325 | CONTESTANT_G_turtle | 0.6424 | 0.6919 | 0.1485 |
| CONTESTANT_H_koala | 2026-12-11 | 2026-12-18 | 5 | 0.0663 | 0.5640 | CONTESTANT_G_koala | -0.5698 | 1.0995 | 0.6360 |
| CONTESTANT_H_meerkat-10 | 2026-12-11 | 2026-12-18 | 5 | -0.0265 | 0.5177 | CONTESTANT_G_meerkat-10 | -0.2132 | 0.3564 | 0.1867 |
| CONTESTANT_H_meerkat-20 | 2026-12-11 | 2026-12-18 | 5 | -0.7269 | 1.0814 | CONTESTANT_G_meerkat-20 | -0.4403 | 1.2841 | -0.2866 |
| CONTESTANT_H_meerkat-30 | 2026-12-11 | 2026-12-18 | 5 | -0.0593 | 1.1340 | CONTESTANT_G_meerkat-30 | -0.6935 | 0.9754 | 0.6342 |
| CONTESTANT_H_meerkat-40 | 2026-12-11 | 2026-12-18 | 5 | -0.4038 | 1.3512 | CONTESTANT_G_meerkat-40 | -0.5621 | 0.8185 | 0.1583 |
| CONTESTANT_H_meerkat-50 | 2026-12-11 | 2026-12-18 | 5 | -1.1678 | 1.8362 | CONTESTANT_G_meerkat-50 | -0.2854 | 0.9590 | -0.8824 |
| CONTESTANT_H_meerkat-60 | 2026-12-11 | 2026-12-18 | 5 | -0.8559 | 2.3101 | CONTESTANT_G_meerkat-60 | 0.4001 | 1.6893 | -1.2559 |
| CONTESTANT_H_meerkat-70 | 2026-12-11 | 2026-12-18 | 5 | 0.0612 | 1.0126 | CONTESTANT_G_meerkat-70 | -0.7985 | 1.7154 | 0.8598 |
| CONTESTANT_H_meerkat-80 | 2026-12-11 | 2026-12-18 | 5 | -0.4425 | 1.0062 | CONTESTANT_G_meerkat-80 | -0.8538 | 1.4430 | 0.4113 |
| CONTESTANT_H_meerkat-90 | 2026-12-11 | 2026-12-18 | 5 | -0.5154 | 1.1755 | CONTESTANT_G_meerkat-90 | -0.6958 | 1.5601 | 0.1804 |
| CONTESTANT_H_eagle-5-1 | 2026-12-11 | 2026-12-18 | 5 | 1.2453 | 0.5801 | CONTESTANT_G_eagle-5-1 | 0.8242 | 0.6621 | 0.4211 |
| CONTESTANT_H_eagle-11-2 | 2026-12-11 | 2026-12-18 | 5 | 1.5260 | 1.0569 | CONTESTANT_G_eagle-11-2 | 0.4856 | 0.4034 | 1.0404 |
| CONTESTANT_H_eagle-44-6 | 2026-12-11 | 2026-12-18 | 5 | -0.2453 | 1.0762 | CONTESTANT_G_eagle-44-6 | -0.0906 | 0.9400 | -0.1547 |
| CONTESTANT_H_eagle-66-9 | 2026-12-11 | 2026-12-18 | 5 | -0.1921 | 0.9746 | CONTESTANT_G_eagle-66-9 | -0.0140 | 0.6825 | -0.1781 |
| CONTESTANT_H_eagle-88-12 | 2026-12-11 | 2026-12-18 | 5 | -0.4832 | 1.0854 | CONTESTANT_G_eagle-88-12 | -0.3508 | 1.1570 | -0.1324 |
| CONTESTANT_H_whale-shark | 2026-12-11 | 2026-12-18 | 5 | -0.2434 | 1.0605 | CONTESTANT_G_whale-shark | -0.3153 | 1.1417 | 0.0719 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-12-18 | 50 | 1.2922 | 7.2491 | CONTESTANT_A_robot | -3.9255 | 11.5800 | 5.2177 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-12-18 | 50 | -0.1289 | 6.5359 | CONTESTANT_A_sloth-1 | -2.1514 | 10.3958 | 2.0224 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-12-18 | 50 | -3.4079 | 6.9241 | CONTESTANT_A_sloth-2 | -5.2645 | 9.9462 | 1.8566 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-12-18 | 50 | -0.6960 | 6.2288 | CONTESTANT_A_sloth-3 | -1.0929 | 7.0696 | 0.3969 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-12-18 | 50 | -3.6958 | 5.5199 | CONTESTANT_A_sloth-4 | -4.0124 | 7.1747 | 0.3165 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-12-18 | 50 | -0.4926 | 6.6099 | CONTESTANT_A_snail-1 | -2.0462 | 10.3086 | 1.5536 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-12-18 | 50 | -3.3071 | 6.8054 | CONTESTANT_A_snail-2 | -4.4975 | 9.4807 | 1.1904 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-12-18 | 50 | -0.7163 | 6.0334 | CONTESTANT_A_snail-3 | -1.2122 | 6.7642 | 0.4959 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-12-18 | 50 | -2.6785 | 5.6050 | CONTESTANT_A_snail-4 | -4.1263 | 7.2500 | 1.4477 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-12-18 | 50 | -9.8177 | 12.4071 | CONTESTANT_A_rabbit-1 | -1.4603 | 12.6664 | -8.3574 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-12-18 | 50 | -9.3529 | 11.8700 | CONTESTANT_A_rabbit-2 | 0.1561 | 12.6980 | -9.5090 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-12-18 | 50 | -12.3044 | 17.6157 | CONTESTANT_A_turtle | -16.7324 | 21.7313 | 4.4280 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-12-18 | 50 | -9.1801 | 12.8398 | CONTESTANT_A_koala | -8.2525 | 13.6078 | -0.9275 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-12-18 | 50 | 2.9521 | 2.7463 | CONTESTANT_A_meerkat-10 | 1.4278 | 4.1756 | 1.5243 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-12-18 | 50 | 3.8381 | 3.0861 | CONTESTANT_A_meerkat-20 | 3.2526 | 2.4347 | 0.5855 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-12-18 | 50 | 0.6515 | 3.2902 | CONTESTANT_A_meerkat-30 | 0.3764 | 4.2684 | 0.2751 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-12-18 | 50 | 2.1268 | 2.2939 | CONTESTANT_A_meerkat-40 | 1.7768 | 3.0262 | 0.3500 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-12-18 | 50 | -2.6709 | 4.8999 | CONTESTANT_A_meerkat-50 | -1.1904 | 3.5049 | -1.4805 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-12-18 | 50 | -5.2357 | 9.1638 | CONTESTANT_A_meerkat-60 | -3.7045 | 5.5113 | -1.5312 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-12-18 | 50 | -11.8933 | 15.4630 | CONTESTANT_A_meerkat-70 | -5.3298 | 9.0786 | -6.5634 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-12-18 | 50 | -5.5505 | 10.8802 | CONTESTANT_A_meerkat-80 | -7.4880 | 11.0934 | 1.9375 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-12-18 | 50 | -8.1435 | 11.5427 | CONTESTANT_A_meerkat-90 | -9.3607 | 13.6381 | 1.2171 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-12-18 | 50 | 0.3776 | 15.1785 | CONTESTANT_A_eagle-5-1 | -25.4606 | 35.9263 | 25.8382 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-12-18 | 50 | -6.9692 | 14.3923 | CONTESTANT_A_eagle-11-2 | -14.8352 | 25.3248 | 7.8660 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-12-18 | 50 | 1.2654 | 4.6943 | CONTESTANT_A_eagle-44-6 | -0.8777 | 7.3507 | 2.1432 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-12-18 | 50 | 1.0401 | 4.0042 | CONTESTANT_A_eagle-66-9 | 1.0778 | 5.5510 | -0.0377 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-12-18 | 50 | 1.1737 | 2.1388 | CONTESTANT_A_eagle-88-12 | -0.6420 | 4.6005 | 1.8156 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-12-18 | 50 | -0.3690 | 2.5089 | CONTESTANT_A_whale-shark | -1.8608 | 3.5043 | 1.4918 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-12-18 | 35 | 0.0084 | 7.8425 | CONTESTANT_G_robot | 1.9477 | 7.2491 | -1.9393 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-12-18 | 35 | -0.4980 | 7.4306 | CONTESTANT_G_sloth-1 | 0.5695 | 6.5359 | -1.0675 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-12-18 | 35 | -0.7952 | 6.8985 | CONTESTANT_G_sloth-2 | -2.4464 | 6.9241 | 1.6511 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-12-18 | 35 | 1.0176 | 6.4839 | CONTESTANT_G_sloth-3 | 1.3181 | 6.2288 | -0.3005 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-12-18 | 35 | 0.7585 | 4.4300 | CONTESTANT_G_sloth-4 | 1.5915 | 4.2435 | -0.8331 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-12-18 | 35 | -0.6641 | 7.4843 | CONTESTANT_G_snail-1 | 0.3005 | 6.6099 | -0.9646 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-12-18 | 35 | -0.4582 | 7.0923 | CONTESTANT_G_snail-2 | -2.4615 | 6.8054 | 2.0033 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-12-18 | 35 | 1.1261 | 6.2912 | CONTESTANT_G_snail-3 | 1.4328 | 6.0334 | -0.3067 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-12-18 | 35 | 1.9811 | 4.4211 | CONTESTANT_G_snail-4 | 2.8112 | 4.6006 | -0.8301 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-12-18 | 35 | 0.6457 | 7.3254 | CONTESTANT_G_rabbit-1 | -3.6903 | 9.3506 | 4.3360 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-12-18 | 35 | 2.0032 | 6.7687 | CONTESTANT_G_rabbit-2 | -3.4288 | 9.1025 | 5.4320 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-12-18 | 35 | -3.4823 | 10.2404 | CONTESTANT_G_turtle | -1.5992 | 10.6537 | -1.8831 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-12-18 | 35 | 0.0769 | 11.2055 | CONTESTANT_G_koala | -1.2097 | 10.9062 | 1.2865 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-12-18 | 35 | 1.4921 | 2.8833 | CONTESTANT_G_meerkat-10 | 1.5057 | 2.7463 | -0.0136 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-12-18 | 35 | 1.2141 | 2.5219 | CONTESTANT_G_meerkat-20 | 2.3486 | 1.7412 | -1.1345 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-12-18 | 35 | 3.0813 | 2.1042 | CONTESTANT_G_meerkat-30 | 1.6366 | 2.0888 | 1.4447 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-12-18 | 35 | 2.7037 | 2.0618 | CONTESTANT_G_meerkat-40 | 1.8300 | 2.2939 | 0.8737 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-12-18 | 35 | 0.2790 | 5.9164 | CONTESTANT_G_meerkat-50 | 0.5544 | 4.8999 | -0.2753 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-12-18 | 35 | -1.7547 | 6.6243 | CONTESTANT_G_meerkat-60 | -0.9955 | 7.3568 | -0.7592 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-12-18 | 35 | -0.1042 | 10.5330 | CONTESTANT_G_meerkat-70 | -2.1091 | 11.0174 | 2.0050 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-12-18 | 35 | 0.9814 | 8.3683 | CONTESTANT_G_meerkat-80 | 1.2205 | 9.7375 | -0.2390 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-12-18 | 35 | -2.0908 | 12.5372 | CONTESTANT_G_meerkat-90 | -1.8268 | 10.6042 | -0.2639 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-12-18 | 35 | 0.3854 | 9.6787 | CONTESTANT_G_eagle-5-1 | 0.6371 | 15.1785 | -0.2516 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-12-18 | 35 | -2.7046 | 11.1665 | CONTESTANT_G_eagle-11-2 | -4.3400 | 12.6534 | 1.6354 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-12-18 | 35 | -0.3205 | 5.0002 | CONTESTANT_G_eagle-44-6 | 0.2896 | 4.6943 | -0.6101 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-12-18 | 35 | -0.0460 | 4.5768 | CONTESTANT_G_eagle-66-9 | 0.9042 | 4.0042 | -0.9502 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-12-18 | 35 | -0.3996 | 2.7661 | CONTESTANT_G_eagle-88-12 | 0.4784 | 2.1388 | -0.8781 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-12-18 | 35 | -0.0281 | 3.0536 | CONTESTANT_G_whale-shark | 0.3657 | 2.5089 | -0.3938 |

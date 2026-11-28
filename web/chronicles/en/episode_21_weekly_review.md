# Episode 21 — From One Gainer to 831

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-11-20; cutoff: 2026-11-27. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment.

## ⚡ TL;DR

- 2026-11-20 → 2026-11-27: 5 return sessions, 6 NAV observations including the reporting anchor; 1 scheduled rebalance.
- Period leader CONTESTANT_A_eagle-11-2: +10.5253%; end NAV 0.926423.
- Cumulative leader CONTESTANT_B_eagle-5-1: +21.1286%; end NAV 1.211286.
- 133/168 full-season contestant paths gained during this segment; median path return +0.9323%.
- Market index segment return +2.7434%; end normalized NAV 0.839099.
- Taotie -0.0483% for the segment, end NAV 0.997174; Ghost scenario +0.2670%, NAV 0.930116.
- Cumulative leader raw p=0.000819992, Bonferroni p=0.688793; N=100,000 per matched random spec.
- At this cutoff: 77/168 full-season paths with raw p<0.05 and 42/168 with Bonferroni p<0.05 in this pool, within the visible 840-item family.

## The week across five pools

Across the five testbeds, 772 of 840 full-season paths gained from November 20 close to November 27 close. On November 25 only one path gained, in CSI 800. On November 27, 831 paths gained, including all 168 in each of CSI 500, CSI 800 and CSI 1000. These counts describe overlapping strategies on the same market days.

In csirun300, all five of the week's leading A–F paths were Eagles. A's Eagle-11-2 led at +10.5253% and ended at NAV 0.926423. B's Eagle-5-1 took the cumulative lead at +21.1286%, 0.4199 percentage points ahead of B's Eagle-11-2. The CSI 300 index gained 2.7434% while Taotie returned -0.0483%. Taotie averaged 43.7819% cash at the five closes and held 157 names at the cutoff. The week also contained a 5.1972% peak-to-trough drawdown for F's Eagle-5-1.

G now has 35 return sessions and H has 20. For Robot, G trailed A by 0.7496 percentage points this week and led by 5.5598 from October 9. H trailed G by 2.0363 points this week and by 2.0943 from October 30. Across all five pools, H/G Sloth-4 and Snail-4 still match on their common NAV windows, while the three-week delay pairs now differ.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_eagle-11-2 | 10.5253 | -7.3577 | 0.9264 | 4.0718 | 0.464415 | 1 |
| CONTESTANT_A_eagle-5-1 | 10.2658 | -22.5037 | 0.7750 | 4.8267 | 0.948671 | 1 |
| CONTESTANT_C_eagle-5-1 | 8.0299 | 9.5382 | 1.0954 | 4.2585 | 0.0220498 | 1 |
| CONTESTANT_D_eagle-5-1 | 7.2228 | 13.4617 | 1.1346 | 3.6576 | 0.00768992 | 1 |
| CONTESTANT_B_eagle-5-1 | 7.1329 | 21.1286 | 1.2113 | 4.3072 | 0.000819992 | 0.688793 |
| CONTESTANT_A_sloth-1 | 7.0853 | 0.6448 | 1.0064 | 3.5821 | 0.0267797 | 1 |
| CONTESTANT_A_snail-1 | 7.0003 | -0.3523 | 0.9965 | 3.6284 | 0.0471995 | 1 |
| CONTESTANT_A_rabbit-2 | 6.8176 | 7.4419 | 1.0744 | 4.4095 | 6.99993e-05 | 0.0587994 |
| CONTESTANT_A_turtle | 6.6985 | -19.8107 | 0.8019 | 2.9480 | 0.99905 | 1 |
| CONTESTANT_B_rabbit-1 | 6.5978 | 20.3603 | 1.2036 | 3.3970 | 9.9999e-06 | 0.00839992 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | 7.1329 | 21.1286 | 1.2113 | 4.3072 | 0.000819992 | 0.688793 |
| CONTESTANT_B_eagle-11-2 | 6.3277 | 20.7087 | 1.2071 | 2.7703 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-1 | 6.5978 | 20.3603 | 1.2036 | 3.3970 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-11-2 | 3.7029 | 19.2601 | 1.1926 | 3.0431 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_robot | 4.5899 | 18.9073 | 1.1891 | 1.9788 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-2 | 6.5434 | 18.1849 | 1.1818 | 3.4816 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-1 | 5.4209 | 16.2633 | 1.1626 | 2.9895 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-44-6 | 2.1443 | 15.4038 | 1.1540 | 1.8171 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-44-6 | 1.8868 | 14.8887 | 1.1489 | 1.6809 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_sloth-1 | 3.1052 | 14.6590 | 1.1466 | 1.5655 | 9.9999e-06 | 0.00839992 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_D_meerkat-30 | -1.4872 | 9.2177 | 1.0922 | 1.4872 | 4.99995e-05 | 0.0419996 |
| CONTESTANT_D_meerkat-20 | -1.6113 | 14.5147 | 1.1451 | 1.8288 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_C_sloth-4 | -2.1885 | 1.9374 | 1.0194 | 2.1885 | 0.0115199 | 1 |
| CONTESTANT_C_snail-4 | -2.2089 | 3.1783 | 1.0318 | 2.2089 | 0.00486995 | 1 |
| CONTESTANT_F_eagle-5-1 | -2.3774 | 6.8148 | 1.0681 | 5.1972 | 0.0424896 | 1 |

## Six full-season contestants: A–F

Each row includes all 28 animals; no selection of winning combinations. Later entrants are reported separately below.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | 3.6107 | 3.6812 | 24 | 10.5253 | -1.3839 | 2.8310 |
| CONTESTANT_B | 1.8588 | 1.3326 | 21 | 7.1329 | -1.1099 | 2.1064 |
| CONTESTANT_C | 1.2373 | 1.1015 | 23 | 8.0299 | -2.2089 | 2.2582 |
| CONTESTANT_D | 1.4524 | 1.2835 | 23 | 7.2228 | -1.6113 | 2.1316 |
| CONTESTANT_E | 1.0387 | 0.8173 | 24 | 5.4959 | -0.2200 | 2.1424 |
| CONTESTANT_F | 0.2730 | 0.3370 | 18 | 1.5699 | -2.3774 | 2.2084 |

## All animal policies

Each row summarizes segment returns across the six full-season contestants; the range describes contestant-policy interaction.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | 4.6737 | 4.3540 | 10.5253 | 0.3436 |
| eagle-44-6 | 1.6730 | 1.7393 | 3.4715 | -0.3966 |
| eagle-5-1 | 5.9617 | 7.1778 | 10.2658 | -2.3774 |
| eagle-66-9 | 1.3537 | 1.2627 | 3.1384 | -0.0139 |
| eagle-88-12 | 0.4419 | 0.3988 | 1.0610 | -0.0692 |
| koala | 1.2705 | 1.2531 | 2.5435 | 0.0858 |
| meerkat-10 | 0.4341 | 0.0063 | 2.5263 | -0.6318 |
| meerkat-20 | 0.2610 | 0.4604 | 1.9907 | -1.6113 |
| meerkat-30 | 0.1127 | 0.1578 | 1.5699 | -1.4872 |
| meerkat-40 | 0.1767 | 0.3305 | 1.2167 | -1.3557 |
| meerkat-50 | -0.4268 | -0.6800 | 0.8449 | -1.3839 |
| meerkat-60 | 0.0299 | -0.0690 | 0.8480 | -0.5679 |
| meerkat-70 | 0.6567 | 1.1251 | 1.2592 | -1.0435 |
| meerkat-80 | 0.5369 | 0.3542 | 1.2787 | 0.0855 |
| meerkat-90 | 0.4479 | 0.1954 | 1.5319 | -0.1566 |
| rabbit-1 | 3.8007 | 4.0285 | 6.5978 | -0.2541 |
| rabbit-2 | 3.6920 | 3.8439 | 6.8176 | 0.3619 |
| robot | 2.9832 | 2.4133 | 6.3464 | 0.1498 |
| sloth-1 | 2.6670 | 2.0992 | 7.0853 | 0.3315 |
| sloth-2 | 2.1003 | 1.8859 | 5.7717 | -0.2608 |
| sloth-3 | 1.7363 | 1.2185 | 5.1700 | 0.1656 |
| sloth-4 | 0.2884 | 0.0298 | 3.8909 | -2.1885 |
| snail-1 | 2.6348 | 2.0399 | 7.0003 | 0.3424 |
| snail-2 | 2.0178 | 1.8555 | 5.6395 | -0.2319 |
| snail-3 | 1.7161 | 1.1271 | 5.2147 | 0.3411 |
| snail-4 | 0.2950 | 0.0871 | 3.9827 | -2.2089 |
| turtle | 2.4997 | 1.9806 | 6.6985 | 0.6184 |
| whale-shark | 0.1629 | 0.1602 | 0.5563 | -0.1445 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 12.6432 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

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
| CONTESTANT_G_robot | 2026-11-20 | 2026-11-27 | 5 | 5.5968 | 2.3649 | CONTESTANT_A_robot | 6.3464 | 3.2819 | -0.7496 |
| CONTESTANT_G_sloth-1 | 2026-11-20 | 2026-11-27 | 5 | 5.3572 | 2.1375 | CONTESTANT_A_sloth-1 | 7.0853 | 3.5821 | -1.7281 |
| CONTESTANT_G_sloth-2 | 2026-11-20 | 2026-11-27 | 5 | 3.7496 | 1.5031 | CONTESTANT_A_sloth-2 | 5.7717 | 2.9896 | -2.0221 |
| CONTESTANT_G_sloth-3 | 2026-11-20 | 2026-11-27 | 5 | 4.1863 | 1.7927 | CONTESTANT_A_sloth-3 | 5.1700 | 2.7815 | -0.9838 |
| CONTESTANT_G_sloth-4 | 2026-11-20 | 2026-11-27 | 5 | 0.8752 | 0.7965 | CONTESTANT_A_sloth-4 | 3.8909 | 2.5512 | -3.0157 |
| CONTESTANT_G_snail-1 | 2026-11-20 | 2026-11-27 | 5 | 5.3543 | 2.1131 | CONTESTANT_A_snail-1 | 7.0003 | 3.6284 | -1.6460 |
| CONTESTANT_G_snail-2 | 2026-11-20 | 2026-11-27 | 5 | 3.7743 | 1.4819 | CONTESTANT_A_snail-2 | 5.6395 | 2.9871 | -1.8652 |
| CONTESTANT_G_snail-3 | 2026-11-20 | 2026-11-27 | 5 | 4.0395 | 1.8055 | CONTESTANT_A_snail-3 | 5.2147 | 2.7856 | -1.1752 |
| CONTESTANT_G_snail-4 | 2026-11-20 | 2026-11-27 | 5 | 1.5101 | 1.1106 | CONTESTANT_A_snail-4 | 3.9827 | 2.5790 | -2.4726 |
| CONTESTANT_G_rabbit-1 | 2026-11-20 | 2026-11-27 | 5 | 2.5035 | 1.5316 | CONTESTANT_A_rabbit-1 | 6.3710 | 4.3350 | -3.8675 |
| CONTESTANT_G_rabbit-2 | 2026-11-20 | 2026-11-27 | 5 | 2.3171 | 1.4953 | CONTESTANT_A_rabbit-2 | 6.8176 | 4.4095 | -4.5005 |
| CONTESTANT_G_turtle | 2026-11-20 | 2026-11-27 | 5 | 6.0424 | 2.8760 | CONTESTANT_A_turtle | 6.6985 | 2.9480 | -0.6562 |
| CONTESTANT_G_koala | 2026-11-20 | 2026-11-27 | 5 | 2.1175 | 3.7469 | CONTESTANT_A_koala | 1.5922 | 3.2167 | 0.5253 |
| CONTESTANT_G_meerkat-10 | 2026-11-20 | 2026-11-27 | 5 | 1.7225 | 1.2843 | CONTESTANT_A_meerkat-10 | 2.5263 | 2.0008 | -0.8038 |
| CONTESTANT_G_meerkat-20 | 2026-11-20 | 2026-11-27 | 5 | -0.0423 | 1.3753 | CONTESTANT_A_meerkat-20 | 1.3758 | 1.0784 | -1.4181 |
| CONTESTANT_G_meerkat-30 | 2026-11-20 | 2026-11-27 | 5 | -1.3749 | 1.3749 | CONTESTANT_A_meerkat-30 | 0.1116 | 1.3166 | -1.4865 |
| CONTESTANT_G_meerkat-40 | 2026-11-20 | 2026-11-27 | 5 | -1.0800 | 2.2313 | CONTESTANT_A_meerkat-40 | -0.6531 | 1.7654 | -0.4270 |
| CONTESTANT_G_meerkat-50 | 2026-11-20 | 2026-11-27 | 5 | -0.2994 | 2.6385 | CONTESTANT_A_meerkat-50 | -1.3839 | 2.3846 | 1.0845 |
| CONTESTANT_G_meerkat-60 | 2026-11-20 | 2026-11-27 | 5 | 0.9225 | 2.3153 | CONTESTANT_A_meerkat-60 | -0.5679 | 1.6971 | 1.4904 |
| CONTESTANT_G_meerkat-70 | 2026-11-20 | 2026-11-27 | 5 | 0.2395 | 3.5408 | CONTESTANT_A_meerkat-70 | -1.0435 | 2.9427 | 1.2830 |
| CONTESTANT_G_meerkat-80 | 2026-11-20 | 2026-11-27 | 5 | 1.2494 | 2.7559 | CONTESTANT_A_meerkat-80 | 0.2322 | 3.0009 | 1.0172 |
| CONTESTANT_G_meerkat-90 | 2026-11-20 | 2026-11-27 | 5 | 1.2106 | 3.6771 | CONTESTANT_A_meerkat-90 | 0.1832 | 3.5942 | 1.0275 |
| CONTESTANT_G_eagle-5-1 | 2026-11-20 | 2026-11-27 | 5 | 12.5867 | 4.1086 | CONTESTANT_A_eagle-5-1 | 10.2658 | 4.8267 | 2.3209 |
| CONTESTANT_G_eagle-11-2 | 2026-11-20 | 2026-11-27 | 5 | 6.4906 | 2.3812 | CONTESTANT_A_eagle-11-2 | 10.5253 | 4.0718 | -4.0347 |
| CONTESTANT_G_eagle-44-6 | 2026-11-20 | 2026-11-27 | 5 | 2.2042 | 1.9928 | CONTESTANT_A_eagle-44-6 | 3.4715 | 2.5468 | -1.2673 |
| CONTESTANT_G_eagle-66-9 | 2026-11-20 | 2026-11-27 | 5 | 1.5777 | 1.8709 | CONTESTANT_A_eagle-66-9 | 3.1384 | 2.4025 | -1.5608 |
| CONTESTANT_G_eagle-88-12 | 2026-11-20 | 2026-11-27 | 5 | 0.2029 | 1.4000 | CONTESTANT_A_eagle-88-12 | 1.0610 | 1.8885 | -0.8581 |
| CONTESTANT_G_whale-shark | 2026-11-20 | 2026-11-27 | 5 | 0.0191 | 1.4533 | CONTESTANT_A_whale-shark | 0.2759 | 1.6745 | -0.2568 |
| CONTESTANT_H_robot | 2026-11-20 | 2026-11-27 | 5 | 3.5605 | 1.8010 | CONTESTANT_G_robot | 5.5968 | 2.3649 | -2.0363 |
| CONTESTANT_H_sloth-1 | 2026-11-20 | 2026-11-27 | 5 | 4.0650 | 1.8001 | CONTESTANT_G_sloth-1 | 5.3572 | 2.1375 | -1.2922 |
| CONTESTANT_H_sloth-2 | 2026-11-20 | 2026-11-27 | 5 | 4.0892 | 2.0519 | CONTESTANT_G_sloth-2 | 3.7496 | 1.5031 | 0.3395 |
| CONTESTANT_H_sloth-3 | 2026-11-20 | 2026-11-27 | 5 | 3.7676 | 1.8414 | CONTESTANT_G_sloth-3 | 4.1863 | 1.7927 | -0.4187 |
| CONTESTANT_H_sloth-4 | 2026-11-20 | 2026-11-27 | 5 | 0.8752 | 0.7965 | CONTESTANT_G_sloth-4 | 0.8752 | 0.7965 | -0.0000 |
| CONTESTANT_H_snail-1 | 2026-11-20 | 2026-11-27 | 5 | 4.0516 | 1.7669 | CONTESTANT_G_snail-1 | 5.3543 | 2.1131 | -1.3027 |
| CONTESTANT_H_snail-2 | 2026-11-20 | 2026-11-27 | 5 | 4.2551 | 2.2569 | CONTESTANT_G_snail-2 | 3.7743 | 1.4819 | 0.4808 |
| CONTESTANT_H_snail-3 | 2026-11-20 | 2026-11-27 | 5 | 3.5786 | 1.8398 | CONTESTANT_G_snail-3 | 4.0395 | 1.8055 | -0.4609 |
| CONTESTANT_H_snail-4 | 2026-11-20 | 2026-11-27 | 5 | 1.5101 | 1.1106 | CONTESTANT_G_snail-4 | 1.5101 | 1.1106 | 0.0000 |
| CONTESTANT_H_rabbit-1 | 2026-11-20 | 2026-11-27 | 5 | 3.1048 | 2.1969 | CONTESTANT_G_rabbit-1 | 2.5035 | 1.5316 | 0.6013 |
| CONTESTANT_H_rabbit-2 | 2026-11-20 | 2026-11-27 | 5 | 3.4858 | 2.2114 | CONTESTANT_G_rabbit-2 | 2.3171 | 1.4953 | 1.1688 |
| CONTESTANT_H_turtle | 2026-11-20 | 2026-11-27 | 5 | 5.1061 | 2.6286 | CONTESTANT_G_turtle | 6.0424 | 2.8760 | -0.9363 |
| CONTESTANT_H_koala | 2026-11-20 | 2026-11-27 | 5 | 2.2953 | 2.7931 | CONTESTANT_G_koala | 2.1175 | 3.7469 | 0.1779 |
| CONTESTANT_H_meerkat-10 | 2026-11-20 | 2026-11-27 | 5 | 1.1491 | 1.0760 | CONTESTANT_G_meerkat-10 | 1.7225 | 1.2843 | -0.5734 |
| CONTESTANT_H_meerkat-20 | 2026-11-20 | 2026-11-27 | 5 | 1.0301 | 0.6467 | CONTESTANT_G_meerkat-20 | -0.0423 | 1.3753 | 1.0724 |
| CONTESTANT_H_meerkat-30 | 2026-11-20 | 2026-11-27 | 5 | -0.4877 | 0.8325 | CONTESTANT_G_meerkat-30 | -1.3749 | 1.3749 | 0.8872 |
| CONTESTANT_H_meerkat-40 | 2026-11-20 | 2026-11-27 | 5 | -0.6161 | 2.0618 | CONTESTANT_G_meerkat-40 | -1.0800 | 2.2313 | 0.4639 |
| CONTESTANT_H_meerkat-50 | 2026-11-20 | 2026-11-27 | 5 | 1.3492 | 2.4245 | CONTESTANT_G_meerkat-50 | -0.2994 | 2.6385 | 1.6486 |
| CONTESTANT_H_meerkat-60 | 2026-11-20 | 2026-11-27 | 5 | -0.3745 | 3.0933 | CONTESTANT_G_meerkat-60 | 0.9225 | 2.3153 | -1.2971 |
| CONTESTANT_H_meerkat-70 | 2026-11-20 | 2026-11-27 | 5 | 0.0347 | 3.6575 | CONTESTANT_G_meerkat-70 | 0.2395 | 3.5408 | -0.2048 |
| CONTESTANT_H_meerkat-80 | 2026-11-20 | 2026-11-27 | 5 | 1.5302 | 2.1696 | CONTESTANT_G_meerkat-80 | 1.2494 | 2.7559 | 0.2807 |
| CONTESTANT_H_meerkat-90 | 2026-11-20 | 2026-11-27 | 5 | 1.5969 | 3.6161 | CONTESTANT_G_meerkat-90 | 1.2106 | 3.6771 | 0.3862 |
| CONTESTANT_H_eagle-5-1 | 2026-11-20 | 2026-11-27 | 5 | 3.3522 | 2.1696 | CONTESTANT_G_eagle-5-1 | 12.5867 | 4.1086 | -9.2345 |
| CONTESTANT_H_eagle-11-2 | 2026-11-20 | 2026-11-27 | 5 | 7.0304 | 2.7107 | CONTESTANT_G_eagle-11-2 | 6.4906 | 2.3812 | 0.5397 |
| CONTESTANT_H_eagle-44-6 | 2026-11-20 | 2026-11-27 | 5 | 2.3628 | 2.1976 | CONTESTANT_G_eagle-44-6 | 2.2042 | 1.9928 | 0.1586 |
| CONTESTANT_H_eagle-66-9 | 2026-11-20 | 2026-11-27 | 5 | 1.4242 | 1.7457 | CONTESTANT_G_eagle-66-9 | 1.5777 | 1.8709 | -0.1534 |
| CONTESTANT_H_eagle-88-12 | 2026-11-20 | 2026-11-27 | 5 | 0.7262 | 1.2268 | CONTESTANT_G_eagle-88-12 | 0.2029 | 1.4000 | 0.5232 |
| CONTESTANT_H_whale-shark | 2026-11-20 | 2026-11-27 | 5 | 0.3126 | 1.5591 | CONTESTANT_G_whale-shark | 0.0191 | 1.4533 | 0.2935 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-11-27 | 35 | 1.2886 | 7.2491 | CONTESTANT_A_robot | -4.2712 | 11.5800 | 5.5598 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-11-27 | 35 | 1.0429 | 6.3949 | CONTESTANT_A_sloth-1 | -0.4437 | 10.3958 | 1.4866 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-11-27 | 35 | -2.1065 | 6.9241 | CONTESTANT_A_sloth-2 | -3.4975 | 9.9462 | 1.3910 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-11-27 | 35 | 0.3610 | 4.3094 | CONTESTANT_A_sloth-3 | 0.5631 | 5.9268 | -0.2020 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-11-27 | 35 | -2.6620 | 5.5199 | CONTESTANT_A_sloth-4 | -2.0355 | 6.8177 | -0.6265 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-11-27 | 35 | 0.7728 | 6.4765 | CONTESTANT_A_snail-1 | -0.3421 | 10.3086 | 1.1149 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-11-27 | 35 | -1.9523 | 6.8054 | CONTESTANT_A_snail-2 | -2.5860 | 9.4807 | 0.6337 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-11-27 | 35 | 0.3400 | 4.1653 | CONTESTANT_A_snail-3 | 0.5563 | 5.9034 | -0.2163 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-11-27 | 35 | -2.0206 | 5.6050 | CONTESTANT_A_snail-4 | -1.9990 | 6.7850 | -0.0216 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-11-27 | 35 | -8.5209 | 12.4071 | CONTESTANT_A_rabbit-1 | -3.8075 | 12.6664 | -4.7134 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-11-27 | 35 | -7.8715 | 11.8700 | CONTESTANT_A_rabbit-2 | -2.9817 | 12.6980 | -4.8898 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-11-27 | 35 | -11.8378 | 17.6157 | CONTESTANT_A_turtle | -15.9547 | 21.7313 | 4.1168 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-11-27 | 35 | -9.3146 | 12.8398 | CONTESTANT_A_koala | -10.1145 | 13.6078 | 0.7999 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-11-27 | 35 | 3.0348 | 2.7463 | CONTESTANT_A_meerkat-10 | 2.0884 | 4.1756 | 0.9464 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-11-27 | 35 | 4.3009 | 3.0861 | CONTESTANT_A_meerkat-20 | 4.3425 | 2.4347 | -0.0415 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-11-27 | 35 | 0.6062 | 3.2902 | CONTESTANT_A_meerkat-30 | -0.2150 | 4.2684 | 0.8212 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-11-27 | 35 | 3.2413 | 2.2313 | CONTESTANT_A_meerkat-40 | 1.8246 | 3.0262 | 1.4167 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-11-27 | 35 | -2.0479 | 4.8999 | CONTESTANT_A_meerkat-50 | -1.5490 | 3.2327 | -0.4988 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-11-27 | 35 | -6.1530 | 9.1638 | CONTESTANT_A_meerkat-60 | -4.3125 | 5.5113 | -1.8404 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-11-27 | 35 | -12.1499 | 15.4630 | CONTESTANT_A_meerkat-70 | -7.2995 | 9.0786 | -4.8505 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-11-27 | 35 | -7.7726 | 10.8802 | CONTESTANT_A_meerkat-80 | -8.2591 | 11.0934 | 0.4865 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-11-27 | 35 | -7.9049 | 11.5427 | CONTESTANT_A_meerkat-90 | -10.3268 | 13.6381 | 2.4219 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-11-27 | 35 | -0.1711 | 15.1785 | CONTESTANT_A_eagle-5-1 | -28.5604 | 35.9263 | 28.3894 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-11-27 | 35 | -6.6068 | 14.3923 | CONTESTANT_A_eagle-11-2 | -17.0730 | 25.3248 | 10.4662 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-11-27 | 35 | 1.4043 | 4.6943 | CONTESTANT_A_eagle-44-6 | -0.8664 | 7.3507 | 2.2708 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-11-27 | 35 | 1.3123 | 4.0042 | CONTESTANT_A_eagle-66-9 | 0.9041 | 5.5510 | 0.4081 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-11-27 | 35 | 1.9686 | 2.1388 | CONTESTANT_A_eagle-88-12 | -0.1608 | 4.6005 | 2.1295 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-11-27 | 35 | 0.2428 | 2.5089 | CONTESTANT_A_whale-shark | -0.9245 | 3.5043 | 1.1673 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-11-27 | 20 | -0.1503 | 7.8425 | CONTESTANT_G_robot | 1.9441 | 7.2491 | -2.0943 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-11-27 | 20 | -0.4875 | 7.4306 | CONTESTANT_G_sloth-1 | 1.7495 | 6.3949 | -2.2370 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-11-27 | 20 | -0.4954 | 6.8985 | CONTESTANT_G_sloth-2 | -1.1321 | 6.9241 | 0.6367 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-11-27 | 20 | 1.9851 | 4.7454 | CONTESTANT_G_sloth-3 | 2.3966 | 4.3094 | -0.4115 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-11-27 | 20 | 2.6822 | 1.9713 | CONTESTANT_G_sloth-4 | 2.6822 | 1.9713 | 0.0000 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-11-27 | 20 | -0.6391 | 7.4843 | CONTESTANT_G_snail-1 | 1.5760 | 6.4765 | -2.2151 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-11-27 | 20 | -0.2856 | 7.0923 | CONTESTANT_G_snail-2 | -1.0949 | 6.8054 | 0.8093 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-11-27 | 20 | 2.0579 | 4.6219 | CONTESTANT_G_snail-3 | 2.5120 | 4.1653 | -0.4541 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-11-27 | 20 | 3.5062 | 2.0069 | CONTESTANT_G_snail-4 | 3.5062 | 2.0069 | 0.0000 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-11-27 | 20 | 1.5660 | 7.3254 | CONTESTANT_G_rabbit-1 | -2.3054 | 9.3506 | 3.8714 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-11-27 | 20 | 2.4812 | 6.7687 | CONTESTANT_G_rabbit-2 | -1.8505 | 9.1025 | 4.3317 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-11-27 | 20 | -2.3506 | 10.2404 | CONTESTANT_G_turtle | -1.0756 | 10.6537 | -1.2749 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-11-27 | 20 | -1.2553 | 11.2055 | CONTESTANT_G_koala | -1.3560 | 10.9062 | 0.1007 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-11-27 | 20 | 2.6882 | 1.2436 | CONTESTANT_G_meerkat-10 | 1.5873 | 2.7463 | 1.1009 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-11-27 | 20 | 2.0766 | 2.5219 | CONTESTANT_G_meerkat-20 | 2.8048 | 1.7412 | -0.7282 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-11-27 | 20 | 2.8067 | 1.7539 | CONTESTANT_G_meerkat-30 | 1.5908 | 1.6164 | 1.2158 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-11-27 | 20 | 3.5989 | 2.0618 | CONTESTANT_G_meerkat-40 | 2.9413 | 2.2313 | 0.6576 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-11-27 | 20 | 1.2431 | 5.9164 | CONTESTANT_G_meerkat-50 | 1.1981 | 4.8999 | 0.0450 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-11-27 | 20 | -0.7539 | 6.6243 | CONTESTANT_G_meerkat-60 | -1.9538 | 7.3568 | 1.1999 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-11-27 | 20 | -1.6546 | 10.5330 | CONTESTANT_G_meerkat-70 | -2.3943 | 11.0174 | 0.7397 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-11-27 | 20 | -0.6298 | 8.3683 | CONTESTANT_G_meerkat-80 | -1.1609 | 9.7375 | 0.5312 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-11-27 | 20 | -3.2388 | 12.5372 | CONTESTANT_G_meerkat-90 | -1.5718 | 10.6042 | -1.6670 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-11-27 | 20 | -0.3990 | 9.6787 | CONTESTANT_G_eagle-5-1 | 0.0870 | 15.1785 | -0.4860 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-11-27 | 20 | -2.1166 | 11.1665 | CONTESTANT_G_eagle-11-2 | -3.9674 | 12.6534 | 1.8508 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-11-27 | 20 | 0.0391 | 5.0002 | CONTESTANT_G_eagle-44-6 | 0.4272 | 4.6943 | -0.3881 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-11-27 | 20 | 0.5794 | 4.5768 | CONTESTANT_G_eagle-66-9 | 1.1760 | 4.0042 | -0.5966 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-11-27 | 20 | 0.8048 | 2.7661 | CONTESTANT_G_eagle-88-12 | 1.2679 | 2.1388 | -0.4631 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-11-27 | 20 | 0.5882 | 3.0536 | CONTESTANT_G_whale-shark | 0.9820 | 2.5089 | -0.3938 |

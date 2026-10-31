# Episode 17 — Weekly review through 2026-10-30

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-10-23; cutoff: 2026-10-30. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment.

## ⚡ TL;DR

- 2026-10-23 → 2026-10-30: 5 return sessions, 6 NAV observations including the reporting anchor; 1 scheduled rebalance.
- Period leader CONTESTANT_B_meerkat-10: +4.3182%; end NAV 1.112104.
- Cumulative leader CONTESTANT_B_eagle-5-1: +17.0089%; end NAV 1.170089.
- 88/168 full-season contestant paths gained during this segment; median path return +0.0716%.
- Market index segment return -2.9189%; end normalized NAV 0.823081.
- Taotie +0.0534% for the segment, end NAV 0.999946; Ghost scenario -0.6218%, NAV 0.932350.
- Cumulative leader raw p=0.00156998, Bonferroni p=1; N=100,000 per matched random spec.
- At this cutoff: 72/168 full-season paths with raw p<0.05 and 36/168 with Bonferroni p<0.05 in this pool, within the visible 840-item family.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_meerkat-10 | 4.3182 | 11.2104 | 1.1121 | 0.4146 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_C_snail-4 | 3.9976 | 3.1791 | 1.0318 | 0.2396 | 0.00357996 | 1 |
| CONTESTANT_C_sloth-4 | 3.9449 | 1.8482 | 1.0185 | 0.2966 | 0.00915991 | 1 |
| CONTESTANT_C_sloth-3 | 3.8843 | 4.8411 | 1.0484 | 0.4359 | 0.000859991 | 0.722393 |
| CONTESTANT_C_snail-3 | 3.8658 | 5.0240 | 1.0502 | 0.4194 | 0.000749993 | 0.629994 |
| CONTESTANT_C_meerkat-20 | 3.7134 | 2.6904 | 1.0269 | 0.2857 | 0.00498995 | 1 |
| CONTESTANT_C_meerkat-30 | 3.5710 | 11.6239 | 1.1162 | 0.0666 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_sloth-4 | 3.2816 | -8.7296 | 0.9127 | 0.6455 | 0.711213 | 1 |
| CONTESTANT_B_sloth-3 | 3.2799 | -1.2823 | 0.9872 | 0.5795 | 0.0676393 | 1 |
| CONTESTANT_D_meerkat-10 | 3.2478 | 5.5251 | 1.0553 | 0.5019 | 0.000399996 | 0.335997 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | -0.9438 | 17.0089 | 1.1701 | 1.0791 | 0.00156998 | 1 |
| CONTESTANT_B_rabbit-1 | 1.2230 | 15.7746 | 1.1577 | 0.1461 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-44-6 | 1.3908 | 13.8912 | 1.1389 | 0.2863 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_rabbit-2 | 1.2345 | 13.7077 | 1.1371 | 0.0650 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_rabbit-1 | 0.5190 | 13.6576 | 1.1366 | 0.4668 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_robot | 2.1742 | 13.2293 | 1.1323 | 0.2632 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_B_eagle-11-2 | 1.8178 | 12.8784 | 1.1288 | 0.3276 | 8.99991e-05 | 0.0755992 |
| CONTESTANT_D_meerkat-20 | 3.2236 | 12.2223 | 1.1222 | 0.2300 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_D_eagle-11-2 | 1.5298 | 12.2023 | 1.1220 | -0.0000 | 0.000179998 | 0.151198 |
| CONTESTANT_C_meerkat-30 | 3.5710 | 11.6239 | 1.1162 | 0.0666 | 9.9999e-06 | 0.00839992 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_rabbit-1 | -5.4027 | 9.1209 | 1.0912 | 5.4027 | 9.9999e-06 | 0.00839992 |
| CONTESTANT_A_turtle | -5.8338 | -16.0765 | 0.8392 | 5.8338 | 0.99237 | 1 |
| CONTESTANT_B_koala | -6.0097 | -31.0584 | 0.6894 | 6.6217 | 1 | 1 |
| CONTESTANT_A_eagle-11-2 | -7.2930 | -2.2573 | 0.9774 | 7.2930 | 0.158768 | 1 |
| CONTESTANT_A_eagle-5-1 | -10.8848 | -11.1841 | 0.8882 | 10.8848 | 0.647144 | 1 |

## Six full-season contestants: A–F

Each row includes all 28 animals; no selection of winning combinations. Later entrants are reported separately below.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | -1.4828 | -0.6423 | 11 | 2.5202 | -10.8848 | 2.3988 |
| CONTESTANT_B | 0.7946 | 1.4117 | 19 | 4.3182 | -6.0097 | 1.1567 |
| CONTESTANT_C | 1.1098 | 2.0627 | 19 | 3.9976 | -4.7050 | 1.2243 |
| CONTESTANT_D | 0.6186 | 1.4945 | 20 | 3.2478 | -4.8873 | 1.0978 |
| CONTESTANT_E | -0.5945 | -0.6394 | 7 | 1.3178 | -2.2920 | 1.5179 |
| CONTESTANT_F | -0.2988 | -0.2404 | 12 | 1.2728 | -2.1113 | 1.4288 |

## All animal policies

Each row summarizes segment returns across the six full-season contestants; the range describes contestant-policy interaction.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | -0.6508 | 0.5341 | 1.8178 | -7.2930 |
| eagle-44-6 | 1.0054 | 0.9230 | 2.8982 | -0.7019 |
| eagle-5-1 | -2.2877 | -0.6758 | 0.0732 | -10.8848 |
| eagle-66-9 | 0.9528 | 1.0578 | 2.4632 | -0.6514 |
| eagle-88-12 | 0.9279 | 1.0704 | 2.2636 | -0.5034 |
| koala | -3.3881 | -3.2474 | -1.4433 | -6.0097 |
| meerkat-10 | 1.9781 | 2.4631 | 4.3182 | -0.6549 |
| meerkat-20 | 2.2529 | 2.3020 | 3.7134 | 0.7038 |
| meerkat-30 | 1.0932 | 1.2771 | 3.5710 | -1.6916 |
| meerkat-40 | -0.3802 | -0.5234 | 2.5202 | -2.9218 |
| meerkat-50 | -0.5274 | -0.8184 | 1.3178 | -1.3394 |
| meerkat-60 | -1.7790 | -1.8627 | -1.1845 | -2.4559 |
| meerkat-70 | -2.2231 | -1.9530 | -1.4723 | -3.7697 |
| meerkat-80 | -2.2621 | -3.0815 | 0.0700 | -3.8221 |
| meerkat-90 | -2.1280 | -3.1269 | 1.1737 | -4.1913 |
| rabbit-1 | -0.6685 | 0.1791 | 1.2230 | -5.4027 |
| rabbit-2 | -0.7009 | 0.0146 | 1.4387 | -4.9628 |
| robot | 0.9536 | 1.1542 | 2.9612 | -2.0444 |
| sloth-1 | 0.4789 | 0.1720 | 2.8640 | -1.0786 |
| sloth-2 | 1.1080 | 1.7556 | 2.7376 | -1.7517 |
| sloth-3 | 1.5028 | 1.3064 | 3.8843 | -0.5711 |
| sloth-4 | 1.4220 | 1.6814 | 3.9449 | -1.0401 |
| snail-1 | 0.5160 | 0.1731 | 2.9910 | -1.0896 |
| snail-2 | 1.2328 | 1.6867 | 2.8458 | -1.6241 |
| snail-3 | 1.4887 | 1.3005 | 3.8658 | -0.4871 |
| snail-4 | 1.3895 | 1.6239 | 3.9976 | -1.1683 |
| turtle | -0.9606 | -0.5610 | 1.6777 | -5.8338 |
| whale-shark | 0.3391 | 0.4192 | 0.9849 | -0.3562 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 10.9580 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

Contestant averages describe consistency across animals; the best row describes realized performance in this window. Pool membership, fees, lots, cash exposure and signal cross-sections all contribute to differences across environments. The results do not identify a single macro cause or disclose contestant architecture.

## Random-control and execution contract

Matching uses TopK/DropN only: ten random specifications and one deterministic passive reference. Delay, warm/cold starts, inversion and percentile selection do not introduce extra species. The p values above test cumulative returns from inception, not segment returns. The upper tail includes ties: p=(k+1)/(N+1). At N=100,000, minimum p is 9.9999e-06, never zero. Bonferroni/Holm/BH/BY are stored separately. The 840-item raw threshold is 5.952381e-05, with strict inequality; at the formal count, up to four exceedances can pass Bonferroni. The same monkeys retain cash and positions across weeks; actual daily NAV and pointwise quantiles are saved, while weekly settlements define reporting segments. Earlier cutoffs and repeated daily or weekly reviews are descriptive monitoring. Correction does not cover all historical windows jointly or hidden prior research selection. Monte Carlo intervals measure simulation tail uncertainty and add no market history.

Execution requires finite positive same-day quotes; missing-price sells retain the position. Valuation may carry the last valid close with stale-mark counts. Pool membership is separate from affordability. Decision-close intent is frozen before Monday execution. Taotie uses a 1.0 standard-account capital ratio and the same allocation policy. Ghost is a capital-granularity scenario, not a costless equal-weight index. Turnover is gross buys plus gross sells divided by starting assets.

This remains daily-bar research: full-day volume is a retrospective tradability proxy. Complete verified corporate-action, opening direction-limit and capacity data are unavailable. Factor changes are not guessed into dividend payments, and adjusted prices are not mixed with unchanged nominal shares to claim a total-return repair. Strict execution fails its preflight without required coverage.

## Observation participants: reporting and since-entry comparisons

These paths are excluded from full-season standings and the 840-item tests. The declared source participant is used as the reference when available, with the same animal and identical close anchors. Differences are observation returns minus reference returns in percentage points. Each window uses its own NAV ratio; the segment return difference is not the change in a cumulative gap. No inherited random-control p value is assigned. All animals remain visible, and variants are not independent market samples. Inherited signal queues can leave delayed animals temporarily equal to their source; this does not identify long-term retraining benefits.

CONTESTANT_G is a retrained branch of CONTESTANT_A.

### Reporting segment

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-23 | 2026-10-30 | 5 | -0.6137 | 0.9954 | CONTESTANT_A_robot | -2.0444 | 2.1054 | 1.4308 |
| CONTESTANT_G_sloth-1 | 2026-10-23 | 2026-10-30 | 5 | 1.1848 | 0.4855 | CONTESTANT_A_sloth-1 | -0.6885 | 1.3234 | 1.8733 |
| CONTESTANT_G_sloth-2 | 2026-10-23 | 2026-10-30 | 5 | 1.4593 | 0.7167 | CONTESTANT_A_sloth-2 | -0.5385 | 0.9933 | 1.9978 |
| CONTESTANT_G_sloth-3 | 2026-10-23 | 2026-10-30 | 5 | 0.2156 | 0.9219 | CONTESTANT_A_sloth-3 | 0.2156 | 0.9219 | -0.0000 |
| CONTESTANT_G_sloth-4 | 2026-10-23 | 2026-10-30 | 5 | -1.0401 | 1.3419 | CONTESTANT_A_sloth-4 | -1.0401 | 1.3419 | 0.0000 |
| CONTESTANT_G_snail-1 | 2026-10-23 | 2026-10-30 | 5 | 1.0666 | 0.5416 | CONTESTANT_A_snail-1 | -0.5961 | 1.2373 | 1.6627 |
| CONTESTANT_G_snail-2 | 2026-10-23 | 2026-10-30 | 5 | 1.4832 | 0.7241 | CONTESTANT_A_snail-2 | 0.1674 | 0.7541 | 1.3159 |
| CONTESTANT_G_snail-3 | 2026-10-23 | 2026-10-30 | 5 | 0.1898 | 0.9068 | CONTESTANT_A_snail-3 | 0.1898 | 0.9068 | 0.0000 |
| CONTESTANT_G_snail-4 | 2026-10-23 | 2026-10-30 | 5 | -1.1683 | 1.3560 | CONTESTANT_A_snail-4 | -1.1683 | 1.3560 | 0.0000 |
| CONTESTANT_G_rabbit-1 | 2026-10-23 | 2026-10-30 | 5 | -5.6271 | 5.6271 | CONTESTANT_A_rabbit-1 | -5.4027 | 5.4027 | -0.2244 |
| CONTESTANT_G_rabbit-2 | 2026-10-23 | 2026-10-30 | 5 | -5.6957 | 5.6957 | CONTESTANT_A_rabbit-2 | -4.9628 | 4.9628 | -0.7329 |
| CONTESTANT_G_turtle | 2026-10-23 | 2026-10-30 | 5 | -5.2965 | 5.2965 | CONTESTANT_A_turtle | -5.8338 | 5.8338 | 0.5373 |
| CONTESTANT_G_koala | 2026-10-23 | 2026-10-30 | 5 | -1.1443 | 2.5972 | CONTESTANT_A_koala | -1.4433 | 3.3066 | 0.2990 |
| CONTESTANT_G_meerkat-10 | 2026-10-23 | 2026-10-30 | 5 | 1.4160 | 0.0147 | CONTESTANT_A_meerkat-10 | 1.6989 | 0.1647 | -0.2830 |
| CONTESTANT_G_meerkat-20 | 2026-10-23 | 2026-10-30 | 5 | 2.6610 | 0.5560 | CONTESTANT_A_meerkat-20 | 2.4747 | 0.6037 | 0.1864 |
| CONTESTANT_G_meerkat-30 | 2026-10-23 | 2026-10-30 | 5 | 1.5605 | 0.1960 | CONTESTANT_A_meerkat-30 | 2.2798 | 0.1146 | -0.7193 |
| CONTESTANT_G_meerkat-40 | 2026-10-23 | 2026-10-30 | 5 | 1.2902 | 0.8596 | CONTESTANT_A_meerkat-40 | 2.5202 | 0.9014 | -1.2300 |
| CONTESTANT_G_meerkat-50 | 2026-10-23 | 2026-10-30 | 5 | -0.8337 | 1.8349 | CONTESTANT_A_meerkat-50 | -0.5644 | 1.6781 | -0.2693 |
| CONTESTANT_G_meerkat-60 | 2026-10-23 | 2026-10-30 | 5 | 0.0647 | 0.8555 | CONTESTANT_A_meerkat-60 | -1.8331 | 2.5403 | 1.8978 |
| CONTESTANT_G_meerkat-70 | 2026-10-23 | 2026-10-30 | 5 | -5.1965 | 5.9106 | CONTESTANT_A_meerkat-70 | -1.7779 | 2.6868 | -3.4186 |
| CONTESTANT_G_meerkat-80 | 2026-10-23 | 2026-10-30 | 5 | -2.3057 | 2.9752 | CONTESTANT_A_meerkat-80 | -2.6561 | 3.0330 | 0.3503 |
| CONTESTANT_G_meerkat-90 | 2026-10-23 | 2026-10-30 | 5 | -1.9425 | 2.8129 | CONTESTANT_A_meerkat-90 | -3.7437 | 4.3092 | 1.8012 |
| CONTESTANT_G_eagle-5-1 | 2026-10-23 | 2026-10-30 | 5 | -0.4217 | 1.3551 | CONTESTANT_A_eagle-5-1 | -10.8848 | 10.8848 | 10.4631 |
| CONTESTANT_G_eagle-11-2 | 2026-10-23 | 2026-10-30 | 5 | -3.0063 | 3.0063 | CONTESTANT_A_eagle-11-2 | -7.2930 | 7.2930 | 4.2866 |
| CONTESTANT_G_eagle-44-6 | 2026-10-23 | 2026-10-30 | 5 | 1.2032 | 0.2817 | CONTESTANT_A_eagle-44-6 | 0.4553 | 0.6484 | 0.7480 |
| CONTESTANT_G_eagle-66-9 | 2026-10-23 | 2026-10-30 | 5 | 0.4172 | 0.3690 | CONTESTANT_A_eagle-66-9 | 0.1919 | 0.6435 | 0.2252 |
| CONTESTANT_G_eagle-88-12 | 2026-10-23 | 2026-10-30 | 5 | 1.0059 | 0.1939 | CONTESTANT_A_eagle-88-12 | 0.4723 | 0.4313 | 0.5336 |
| CONTESTANT_G_whale-shark | 2026-10-23 | 2026-10-30 | 5 | 0.6483 | 0.5503 | CONTESTANT_A_whale-shark | 0.2862 | 0.7869 | 0.3621 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-10-30 | 15 | -0.6430 | 2.8307 | CONTESTANT_A_robot | -3.1250 | 3.9261 | 2.4820 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-10-30 | 15 | -0.6945 | 2.5397 | CONTESTANT_A_sloth-1 | -2.1254 | 2.8684 | 1.4309 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-10-30 | 15 | -0.9856 | 2.9218 | CONTESTANT_A_sloth-2 | -2.9353 | 3.0624 | 1.9496 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-10-30 | 15 | -1.9879 | 2.1988 | CONTESTANT_A_sloth-3 | -1.9879 | 2.1988 | -0.0000 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-10-30 | 15 | -5.2045 | 5.2045 | CONTESTANT_A_sloth-4 | -5.2045 | 5.2045 | 0.0000 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-10-30 | 15 | -0.7908 | 2.5290 | CONTESTANT_A_snail-1 | -2.0160 | 2.7900 | 1.2253 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-10-30 | 15 | -0.8669 | 2.9098 | CONTESTANT_A_snail-2 | -2.1523 | 2.9098 | 1.2854 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-10-30 | 15 | -2.1187 | 2.3042 | CONTESTANT_A_snail-3 | -2.1187 | 2.3042 | 0.0000 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-10-30 | 15 | -5.3397 | 5.3397 | CONTESTANT_A_snail-4 | -5.3397 | 5.3397 | 0.0000 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-10-30 | 15 | -6.3621 | 7.6671 | CONTESTANT_A_rabbit-1 | -4.2731 | 5.9126 | -2.0891 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-10-30 | 15 | -6.1345 | 7.6928 | CONTESTANT_A_rabbit-2 | -2.9353 | 5.0858 | -3.1992 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-10-30 | 15 | -10.8792 | 10.8792 | CONTESTANT_A_turtle | -12.0409 | 12.0409 | 1.1617 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-10-30 | 15 | -8.0680 | 8.7628 | CONTESTANT_A_koala | -6.7833 | 7.6148 | -1.2847 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-10-30 | 15 | 1.4249 | 2.0082 | CONTESTANT_A_meerkat-10 | 1.5600 | 2.2422 | -0.1351 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-10-30 | 15 | 1.4553 | 3.0861 | CONTESTANT_A_meerkat-20 | 1.7385 | 2.4347 | -0.2832 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-10-30 | 15 | -0.9693 | 3.2902 | CONTESTANT_A_meerkat-30 | -1.2316 | 4.2684 | 0.2623 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-10-30 | 15 | 0.2915 | 2.1530 | CONTESTANT_A_meerkat-40 | 1.1678 | 3.0262 | -0.8763 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-10-30 | 15 | -3.2075 | 3.4163 | CONTESTANT_A_meerkat-50 | -2.4357 | 3.1048 | -0.7718 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-10-30 | 15 | -4.2828 | 5.5977 | CONTESTANT_A_meerkat-60 | -5.5113 | 5.5113 | 1.2285 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-10-30 | 15 | -9.9949 | 9.9949 | CONTESTANT_A_meerkat-70 | -7.5309 | 7.5309 | -2.4640 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-10-30 | 15 | -6.6893 | 7.0505 | CONTESTANT_A_meerkat-80 | -7.7183 | 7.7183 | 1.0289 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-10-30 | 15 | -6.4342 | 6.7039 | CONTESTANT_A_meerkat-90 | -8.3688 | 8.3688 | 1.9346 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-10-30 | 15 | -0.2578 | 1.7611 | CONTESTANT_A_eagle-5-1 | -18.1256 | 18.1256 | 17.8678 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-10-30 | 15 | -2.7484 | 5.0668 | CONTESTANT_A_eagle-11-2 | -12.5074 | 12.5074 | 9.7590 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-10-30 | 15 | 0.9730 | 2.3547 | CONTESTANT_A_eagle-44-6 | 0.2114 | 2.1199 | 0.7616 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-10-30 | 15 | 0.1347 | 2.2929 | CONTESTANT_A_eagle-66-9 | 0.1348 | 2.0988 | -0.0001 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-10-30 | 15 | 0.6919 | 2.0170 | CONTESTANT_A_eagle-88-12 | 0.0942 | 2.1262 | 0.5977 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-10-30 | 15 | -0.7320 | 2.3798 | CONTESTANT_A_whale-shark | -1.2064 | 2.5807 | 0.4744 |

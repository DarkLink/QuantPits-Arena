# Episode 26 — Weekly review through 2026-12-31

This dispatch uses the repaired daily-bar engine and frozen inputs. Reconstructed history uses preserved weekly raw signals; subsequent increments retain earlier NAV and trades. Reporting anchor: 2026-12-25; cutoff: 2026-12-31. Period returns are NAV ratios; differences in returns are percentage points. A historical replay or completed report does not establish a pre-market commitment. CONTESTANT_I, CONTESTANT_J, CONTESTANT_K enter the full-season standings through retrospective replay from 2026-07-03. They are fusion models trained in June 2026.

## ⚡ TL;DR

- From 2026-12-25 to 2026-12-31, 4 return sessions and 5 NAV observations including the reporting anchor. 1 scheduled rebalance (2026-12-28 at the open).
- Period leader CONTESTANT_A_eagle-5-1: +5.4929%; end NAV 0.816732.
- Cumulative leader CONTESTANT_B_eagle-5-1: +27.0564%; end NAV 1.270564.
- 252/252 full-season paths gained during this segment. The median was +2.2532%.
- Market index segment return +2.1256%; end normalized NAV 0.823143.
- Taotie +1.1949% for the segment, end NAV 1.009472; Ghost scenario +2.3096%, NAV 0.946394.
- Cumulative leader raw p=0.000589994, Bonferroni p=0.743393; N=100,000 per matched random spec.
- At this cutoff, 139/252 paths had raw p<0.05 and 63/252 had Bonferroni p<0.05 within the 1,260-item five-pool family.

## The four-session finish

A’s Eagle-5-1 opened the week down 0.30%. Its biggest gain came on Thursday (+3.92%), lifting its four-session return to +5.49%. That left it at NAV 0.816732, still below its July 3 starting level of 1.0000. B’s Eagle-5-1 closed at 1.270564 and kept the cumulative lead.

**1,202 of 1,260** full-season paths gained over the four sessions, up from 304 last week. Both 300 pools finished with 252 gainers each. E won the weekly titles in CSI 500, 800 and 1000. B kept four cumulative titles and F retained CSI 1000. The count of cumulative raw p values below 0.05 held at 583. After Bonferroni correction the count fell from 213 to 204. These tests cover the full season.

The December 25 close set the orders for the December 28 open. The week ended on Thursday, December 31, after four sessions. With Friday, January 1 closed, the December 31 close is the decision point for the next scheduled open on Monday, January 4, 2027.

## Period and cumulative standings

Top ten for the reporting segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_eagle-5-1 | 5.4929 | -18.3268 | 0.8167 | 0.3004 | 0.887711 | 1 |
| CONTESTANT_A_eagle-11-2 | 4.2647 | -4.0150 | 0.9599 | 0.3419 | 0.356276 | 1 |
| CONTESTANT_A_sloth-1 | 4.1689 | -1.0545 | 0.9895 | 0.3196 | 0.165168 | 1 |
| CONTESTANT_A_snail-1 | 4.1645 | -2.0307 | 0.9797 | 0.3417 | 0.228838 | 1 |
| CONTESTANT_A_sloth-2 | 4.1059 | -5.8792 | 0.9412 | 0.2999 | 0.565824 | 1 |
| CONTESTANT_A_snail-2 | 3.9836 | -10.3224 | 0.8968 | 0.3062 | 0.889691 | 1 |
| CONTESTANT_A_snail-4 | 3.8513 | -14.1712 | 0.8583 | 0.2592 | 0.98401 | 1 |
| CONTESTANT_E_snail-4 | 3.8052 | -8.3904 | 0.9161 | 0.1581 | 0.776112 | 1 |
| CONTESTANT_A_sloth-4 | 3.7661 | -14.9522 | 0.8505 | 0.2670 | 0.99019 | 1 |
| CONTESTANT_E_sloth-4 | 3.7329 | -8.1131 | 0.9189 | 0.1533 | 0.756022 | 1 |

Top ten cumulatively through this cutoff:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_B_eagle-5-1 | 2.5653 | 27.0564 | 1.2706 | 0.1440 | 0.000589994 | 0.743393 |
| CONTESTANT_B_rabbit-1 | 1.9202 | 25.7540 | 1.2575 | 0.6739 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_rabbit-2 | 2.0630 | 23.9401 | 1.2394 | 0.5811 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_eagle-11-2 | 1.7849 | 22.2872 | 1.2229 | 0.0680 | 1.99998e-05 | 0.0251997 |
| CONTESTANT_J_rabbit-1 | 1.5930 | 21.3767 | 1.2138 | 0.2410 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_eagle-11-2 | 0.8559 | 21.3704 | 1.2137 | 0.3925 | 1.99998e-05 | 0.0251997 |
| CONTESTANT_K_rabbit-1 | 2.0509 | 21.2573 | 1.2126 | 0.0000 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_B_robot | 1.4548 | 21.1490 | 1.2115 | 0.4161 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_rabbit-1 | 1.4194 | 20.4103 | 1.2041 | 0.1711 | 9.9999e-06 | 0.0125999 |
| CONTESTANT_D_eagle-5-1 | 0.6956 | 19.9165 | 1.1992 | 0.6645 | 0.00388996 | 1 |

Bottom five for the segment:

| path | period_pct | cumulative_pct | nav | period_mdd_pct | raw_p | bonferroni_p |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A_meerkat-60 | 0.8635 | -3.9359 | 0.9606 | 0.9449 | 0.383726 | 1 |
| CONTESTANT_D_eagle-11-2 | 0.8559 | 21.3704 | 1.2137 | 0.3925 | 1.99998e-05 | 0.0251997 |
| CONTESTANT_E_meerkat-30 | 0.8379 | -11.1963 | 0.8880 | 0.7171 | 0.924701 | 1 |
| CONTESTANT_D_eagle-5-1 | 0.6956 | 19.9165 | 1.1992 | 0.6645 | 0.00388996 | 1 |
| CONTESTANT_I_meerkat-80 | 0.0479 | -19.5291 | 0.8047 | 1.6489 | 0.9997 | 1 |

## Full-season contestants

Each row includes all 28 animals for one contestant.

| contestant | mean_pct | median_pct | positive | best_pct | worst_pct | mean_mdd_pct |
| --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_A | 3.1506 | 3.2822 | 28 | 5.4929 | 0.8635 | 0.1930 |
| CONTESTANT_B | 2.0164 | 1.9974 | 28 | 3.0022 | 1.0400 | 0.3835 |
| CONTESTANT_C | 2.7424 | 2.8252 | 28 | 3.7121 | 1.2851 | 0.1635 |
| CONTESTANT_D | 1.8558 | 1.9067 | 28 | 2.6802 | 0.6956 | 0.3363 |
| CONTESTANT_E | 2.2527 | 2.2699 | 28 | 3.8052 | 0.8379 | 0.2724 |
| CONTESTANT_F | 2.1179 | 2.0370 | 28 | 3.0129 | 1.1890 | 0.3767 |
| CONTESTANT_I | 2.1426 | 2.1569 | 28 | 3.1799 | 0.0479 | 0.2371 |
| CONTESTANT_J | 2.1102 | 2.0436 | 28 | 3.5025 | 1.0926 | 0.2516 |
| CONTESTANT_K | 2.2025 | 2.1399 | 28 | 3.4059 | 1.1062 | 0.2932 |

## All animal policies

Each row summarizes segment returns for one animal across all full-season contestants.

| animal | mean_pct | median_pct | best_pct | worst_pct |
| --- | --- | --- | --- | --- |
| eagle-11-2 | 2.2550 | 1.9909 | 4.2647 | 0.8559 |
| eagle-44-6 | 2.0440 | 1.9650 | 2.7052 | 1.6657 |
| eagle-5-1 | 2.2779 | 1.7614 | 5.4929 | 0.6956 |
| eagle-66-9 | 2.0528 | 2.0695 | 2.4532 | 1.7669 |
| eagle-88-12 | 1.9507 | 1.9850 | 2.2527 | 1.5037 |
| koala | 2.6524 | 2.5986 | 3.2881 | 1.9231 |
| meerkat-10 | 1.9964 | 1.8904 | 3.3103 | 1.2641 |
| meerkat-20 | 1.7117 | 1.6891 | 2.3935 | 1.2851 |
| meerkat-30 | 1.6394 | 1.6124 | 2.7092 | 0.8379 |
| meerkat-40 | 2.5784 | 2.5819 | 3.5025 | 1.9300 |
| meerkat-50 | 2.5909 | 2.6791 | 3.4210 | 1.5510 |
| meerkat-60 | 2.0069 | 2.1438 | 3.0053 | 0.8635 |
| meerkat-70 | 1.8392 | 1.4856 | 3.4889 | 1.0098 |
| meerkat-80 | 1.6426 | 1.7349 | 3.4145 | 0.0479 |
| meerkat-90 | 2.0727 | 1.5299 | 3.3429 | 1.0926 |
| rabbit-1 | 1.8932 | 1.8823 | 2.8053 | 1.2237 |
| rabbit-2 | 2.0470 | 1.8385 | 3.6741 | 1.4582 |
| robot | 2.0183 | 1.7079 | 3.2216 | 1.3207 |
| sloth-1 | 2.4370 | 2.3373 | 4.1689 | 1.6425 |
| sloth-2 | 2.7762 | 2.5932 | 4.1059 | 2.0200 |
| sloth-3 | 2.9689 | 2.9322 | 3.6121 | 2.4919 |
| sloth-4 | 2.9573 | 2.9002 | 3.7661 | 2.3998 |
| snail-1 | 2.4565 | 2.2888 | 4.1645 | 1.6492 |
| snail-2 | 2.7893 | 2.5742 | 3.9836 | 2.0565 |
| snail-3 | 2.9559 | 2.9314 | 3.5876 | 2.4295 |
| snail-4 | 2.9524 | 2.8278 | 3.8513 | 2.1243 |
| turtle | 2.3588 | 2.3028 | 3.1773 | 1.5134 |
| whale-shark | 2.1391 | 2.2538 | 2.3276 | 1.7813 |

## Mechanisms and interpretation

The TopK=5/DropN=1 segment spread across contestants is 4.7973 percentage points. A winning concentrated path does not establish a universal concentration advantage. Rabbit DropN changes weekly replacement capacity, not trading frequency. Sloth delay and cold-start cash, and Snail warm-start stale signals, jointly alter exposure and path dependence; these are whole-strategy comparisons, not an identified prediction half-life. Percentile Meerkats and inverted Koala should be read against the full contestant distribution above.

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
| CONTESTANT_G_robot | 2026-12-25 | 2026-12-31 | 4 | 1.6879 | 0.2242 | CONTESTANT_A_robot | 3.2216 | 0.0000 | -1.5337 |
| CONTESTANT_G_sloth-1 | 2026-12-25 | 2026-12-31 | 4 | 2.4003 | 0.0000 | CONTESTANT_A_sloth-1 | 4.1689 | 0.3196 | -1.7686 |
| CONTESTANT_G_sloth-2 | 2026-12-25 | 2026-12-31 | 4 | 2.4913 | 0.0000 | CONTESTANT_A_sloth-2 | 4.1059 | 0.2999 | -1.6146 |
| CONTESTANT_G_sloth-3 | 2026-12-25 | 2026-12-31 | 4 | 2.9790 | 0.0000 | CONTESTANT_A_sloth-3 | 3.6121 | 0.0000 | -0.6331 |
| CONTESTANT_G_sloth-4 | 2026-12-25 | 2026-12-31 | 4 | 2.7235 | 0.0000 | CONTESTANT_A_sloth-4 | 3.7661 | 0.2670 | -1.0426 |
| CONTESTANT_G_snail-1 | 2026-12-25 | 2026-12-31 | 4 | 2.4379 | 0.0000 | CONTESTANT_A_snail-1 | 4.1645 | 0.3417 | -1.7266 |
| CONTESTANT_G_snail-2 | 2026-12-25 | 2026-12-31 | 4 | 2.4687 | 0.0000 | CONTESTANT_A_snail-2 | 3.9836 | 0.3062 | -1.5148 |
| CONTESTANT_G_snail-3 | 2026-12-25 | 2026-12-31 | 4 | 2.9755 | 0.0000 | CONTESTANT_A_snail-3 | 3.5876 | 0.0000 | -0.6120 |
| CONTESTANT_G_snail-4 | 2026-12-25 | 2026-12-31 | 4 | 2.3407 | 0.0000 | CONTESTANT_A_snail-4 | 3.8513 | 0.2592 | -1.5106 |
| CONTESTANT_G_rabbit-1 | 2026-12-25 | 2026-12-31 | 4 | 1.4805 | 0.3478 | CONTESTANT_A_rabbit-1 | 2.8053 | 0.0000 | -1.3249 |
| CONTESTANT_G_rabbit-2 | 2026-12-25 | 2026-12-31 | 4 | 1.4920 | 0.3480 | CONTESTANT_A_rabbit-2 | 3.6741 | 0.0000 | -2.1820 |
| CONTESTANT_G_turtle | 2026-12-25 | 2026-12-31 | 4 | 2.6641 | 0.0000 | CONTESTANT_A_turtle | 3.1773 | 0.3718 | -0.5132 |
| CONTESTANT_G_koala | 2026-12-25 | 2026-12-31 | 4 | 1.8499 | 1.3647 | CONTESTANT_A_koala | 2.5853 | 0.5851 | -0.7354 |
| CONTESTANT_G_meerkat-10 | 2026-12-25 | 2026-12-31 | 4 | 1.5324 | 0.5154 | CONTESTANT_A_meerkat-10 | 2.2300 | 0.0031 | -0.6976 |
| CONTESTANT_G_meerkat-20 | 2026-12-25 | 2026-12-31 | 4 | 2.3315 | 0.3894 | CONTESTANT_A_meerkat-20 | 1.7609 | 0.0000 | 0.5706 |
| CONTESTANT_G_meerkat-30 | 2026-12-25 | 2026-12-31 | 4 | 2.0015 | 0.4184 | CONTESTANT_A_meerkat-30 | 2.7092 | 0.0000 | -0.7077 |
| CONTESTANT_G_meerkat-40 | 2026-12-25 | 2026-12-31 | 4 | 2.2043 | 0.4715 | CONTESTANT_A_meerkat-40 | 1.9300 | 0.1880 | 0.2742 |
| CONTESTANT_G_meerkat-50 | 2026-12-25 | 2026-12-31 | 4 | 2.0311 | 0.0967 | CONTESTANT_A_meerkat-50 | 3.4210 | 0.2666 | -1.3899 |
| CONTESTANT_G_meerkat-60 | 2026-12-25 | 2026-12-31 | 4 | 2.2082 | 0.1176 | CONTESTANT_A_meerkat-60 | 0.8635 | 0.9449 | 1.3447 |
| CONTESTANT_G_meerkat-70 | 2026-12-25 | 2026-12-31 | 4 | 3.7540 | 0.0000 | CONTESTANT_A_meerkat-70 | 2.5975 | 0.3427 | 1.1565 |
| CONTESTANT_G_meerkat-80 | 2026-12-25 | 2026-12-31 | 4 | 3.7990 | 0.0655 | CONTESTANT_A_meerkat-80 | 3.4145 | 0.0245 | 0.3845 |
| CONTESTANT_G_meerkat-90 | 2026-12-25 | 2026-12-31 | 4 | 1.5339 | 1.1577 | CONTESTANT_A_meerkat-90 | 3.3429 | 0.1868 | -1.8090 |
| CONTESTANT_G_eagle-5-1 | 2026-12-25 | 2026-12-31 | 4 | 1.5358 | 0.7477 | CONTESTANT_A_eagle-5-1 | 5.4929 | 0.3004 | -3.9571 |
| CONTESTANT_G_eagle-11-2 | 2026-12-25 | 2026-12-31 | 4 | 1.0118 | 0.8280 | CONTESTANT_A_eagle-11-2 | 4.2647 | 0.3419 | -3.2529 |
| CONTESTANT_G_eagle-44-6 | 2026-12-25 | 2026-12-31 | 4 | 1.7538 | 0.1447 | CONTESTANT_A_eagle-44-6 | 2.7052 | 0.0000 | -0.9514 |
| CONTESTANT_G_eagle-66-9 | 2026-12-25 | 2026-12-31 | 4 | 1.8525 | 0.1788 | CONTESTANT_A_eagle-66-9 | 2.4532 | 0.0000 | -0.6007 |
| CONTESTANT_G_eagle-88-12 | 2026-12-25 | 2026-12-31 | 4 | 2.0260 | 0.0426 | CONTESTANT_A_eagle-88-12 | 2.2527 | 0.0000 | -0.2267 |
| CONTESTANT_G_whale-shark | 2026-12-25 | 2026-12-31 | 4 | 2.2081 | 0.0987 | CONTESTANT_A_whale-shark | 2.0755 | 0.0556 | 0.1326 |
| CONTESTANT_H_robot | 2026-12-25 | 2026-12-31 | 4 | 1.7093 | 0.1918 | CONTESTANT_G_robot | 1.6879 | 0.2242 | 0.0214 |
| CONTESTANT_H_sloth-1 | 2026-12-25 | 2026-12-31 | 4 | 2.4934 | 0.0000 | CONTESTANT_G_sloth-1 | 2.4003 | 0.0000 | 0.0931 |
| CONTESTANT_H_sloth-2 | 2026-12-25 | 2026-12-31 | 4 | 2.6857 | 0.0000 | CONTESTANT_G_sloth-2 | 2.4913 | 0.0000 | 0.1944 |
| CONTESTANT_H_sloth-3 | 2026-12-25 | 2026-12-31 | 4 | 3.2268 | 0.0000 | CONTESTANT_G_sloth-3 | 2.9790 | 0.0000 | 0.2478 |
| CONTESTANT_H_sloth-4 | 2026-12-25 | 2026-12-31 | 4 | 3.3016 | 0.0000 | CONTESTANT_G_sloth-4 | 2.7235 | 0.0000 | 0.5781 |
| CONTESTANT_H_snail-1 | 2026-12-25 | 2026-12-31 | 4 | 2.4793 | 0.0000 | CONTESTANT_G_snail-1 | 2.4379 | 0.0000 | 0.0414 |
| CONTESTANT_H_snail-2 | 2026-12-25 | 2026-12-31 | 4 | 2.6483 | 0.0000 | CONTESTANT_G_snail-2 | 2.4687 | 0.0000 | 0.1795 |
| CONTESTANT_H_snail-3 | 2026-12-25 | 2026-12-31 | 4 | 3.2806 | 0.0000 | CONTESTANT_G_snail-3 | 2.9755 | 0.0000 | 0.3050 |
| CONTESTANT_H_snail-4 | 2026-12-25 | 2026-12-31 | 4 | 2.9857 | 0.0183 | CONTESTANT_G_snail-4 | 2.3407 | 0.0000 | 0.6450 |
| CONTESTANT_H_rabbit-1 | 2026-12-25 | 2026-12-31 | 4 | 1.7475 | 0.3210 | CONTESTANT_G_rabbit-1 | 1.4805 | 0.3478 | 0.2671 |
| CONTESTANT_H_rabbit-2 | 2026-12-25 | 2026-12-31 | 4 | 1.7341 | 0.3205 | CONTESTANT_G_rabbit-2 | 1.4920 | 0.3480 | 0.2420 |
| CONTESTANT_H_turtle | 2026-12-25 | 2026-12-31 | 4 | 3.2679 | 0.1071 | CONTESTANT_G_turtle | 2.6641 | 0.0000 | 0.6038 |
| CONTESTANT_H_koala | 2026-12-25 | 2026-12-31 | 4 | 1.7986 | 1.4144 | CONTESTANT_G_koala | 1.8499 | 1.3647 | -0.0513 |
| CONTESTANT_H_meerkat-10 | 2026-12-25 | 2026-12-31 | 4 | 1.4738 | 0.2614 | CONTESTANT_G_meerkat-10 | 1.5324 | 0.5154 | -0.0586 |
| CONTESTANT_H_meerkat-20 | 2026-12-25 | 2026-12-31 | 4 | 2.4912 | 0.1461 | CONTESTANT_G_meerkat-20 | 2.3315 | 0.3894 | 0.1597 |
| CONTESTANT_H_meerkat-30 | 2026-12-25 | 2026-12-31 | 4 | 1.0653 | 0.6251 | CONTESTANT_G_meerkat-30 | 2.0015 | 0.4184 | -0.9362 |
| CONTESTANT_H_meerkat-40 | 2026-12-25 | 2026-12-31 | 4 | 1.9223 | 0.0997 | CONTESTANT_G_meerkat-40 | 2.2043 | 0.4715 | -0.2819 |
| CONTESTANT_H_meerkat-50 | 2026-12-25 | 2026-12-31 | 4 | 1.6148 | 0.0976 | CONTESTANT_G_meerkat-50 | 2.0311 | 0.0967 | -0.4163 |
| CONTESTANT_H_meerkat-60 | 2026-12-25 | 2026-12-31 | 4 | 4.4904 | 0.1481 | CONTESTANT_G_meerkat-60 | 2.2082 | 0.1176 | 2.2823 |
| CONTESTANT_H_meerkat-70 | 2026-12-25 | 2026-12-31 | 4 | 2.7523 | 0.1103 | CONTESTANT_G_meerkat-70 | 3.7540 | 0.0000 | -1.0017 |
| CONTESTANT_H_meerkat-80 | 2026-12-25 | 2026-12-31 | 4 | 2.8517 | 0.8047 | CONTESTANT_G_meerkat-80 | 3.7990 | 0.0655 | -0.9473 |
| CONTESTANT_H_meerkat-90 | 2026-12-25 | 2026-12-31 | 4 | 3.6525 | 0.6650 | CONTESTANT_G_meerkat-90 | 1.5339 | 1.1577 | 2.1185 |
| CONTESTANT_H_eagle-5-1 | 2026-12-25 | 2026-12-31 | 4 | 1.3576 | 0.6844 | CONTESTANT_G_eagle-5-1 | 1.5358 | 0.7477 | -0.1782 |
| CONTESTANT_H_eagle-11-2 | 2026-12-25 | 2026-12-31 | 4 | 2.8591 | 0.0000 | CONTESTANT_G_eagle-11-2 | 1.0118 | 0.8280 | 1.8473 |
| CONTESTANT_H_eagle-44-6 | 2026-12-25 | 2026-12-31 | 4 | 2.0492 | 0.0000 | CONTESTANT_G_eagle-44-6 | 1.7538 | 0.1447 | 0.2955 |
| CONTESTANT_H_eagle-66-9 | 2026-12-25 | 2026-12-31 | 4 | 1.9323 | 0.0779 | CONTESTANT_G_eagle-66-9 | 1.8525 | 0.1788 | 0.0798 |
| CONTESTANT_H_eagle-88-12 | 2026-12-25 | 2026-12-31 | 4 | 2.1770 | 0.0290 | CONTESTANT_G_eagle-88-12 | 2.0260 | 0.0426 | 0.1510 |
| CONTESTANT_H_whale-shark | 2026-12-25 | 2026-12-31 | 4 | 2.0985 | 0.0882 | CONTESTANT_G_whale-shark | 2.2081 | 0.0987 | -0.1096 |

### Since entry

| path | anchor | cutoff | return_sessions | return_pct | mdd_pct | reference_path | reference_return_pct | reference_mdd_pct | difference_pp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CONTESTANT_G_robot | 2026-10-09 | 2026-12-31 | 59 | 3.1895 | 7.2491 | CONTESTANT_A_robot | -2.3388 | 11.5800 | 5.5282 |
| CONTESTANT_G_sloth-1 | 2026-10-09 | 2026-12-31 | 59 | -0.0033 | 7.9585 | CONTESTANT_A_sloth-1 | -2.1247 | 10.3958 | 2.1214 |
| CONTESTANT_G_sloth-2 | 2026-10-09 | 2026-12-31 | 59 | -4.3055 | 7.7852 | CONTESTANT_A_sloth-2 | -7.1406 | 12.0878 | 2.8351 |
| CONTESTANT_G_sloth-3 | 2026-10-09 | 2026-12-31 | 59 | -2.6278 | 9.6053 | CONTESTANT_A_sloth-3 | -3.3270 | 10.9888 | 0.6992 |
| CONTESTANT_G_sloth-4 | 2026-10-09 | 2026-12-31 | 59 | -5.4227 | 8.0456 | CONTESTANT_A_sloth-4 | -7.3539 | 12.5943 | 1.9312 |
| CONTESTANT_G_snail-1 | 2026-10-09 | 2026-12-31 | 59 | -0.3589 | 8.0501 | CONTESTANT_A_snail-1 | -2.0206 | 10.3086 | 1.6618 |
| CONTESTANT_G_snail-2 | 2026-10-09 | 2026-12-31 | 59 | -4.2896 | 7.9218 | CONTESTANT_A_snail-2 | -6.4640 | 11.9785 | 2.1744 |
| CONTESTANT_G_snail-3 | 2026-10-09 | 2026-12-31 | 59 | -2.4147 | 9.2918 | CONTESTANT_A_snail-3 | -3.5857 | 10.8364 | 1.1711 |
| CONTESTANT_G_snail-4 | 2026-10-09 | 2026-12-31 | 59 | -6.2745 | 9.5825 | CONTESTANT_A_snail-4 | -7.3912 | 12.7078 | 1.1167 |
| CONTESTANT_G_rabbit-1 | 2026-10-09 | 2026-12-31 | 59 | -7.7003 | 12.4071 | CONTESTANT_A_rabbit-1 | 2.2716 | 12.6664 | -9.9720 |
| CONTESTANT_G_rabbit-2 | 2026-10-09 | 2026-12-31 | 59 | -7.2702 | 11.8700 | CONTESTANT_A_rabbit-2 | 4.4837 | 12.6980 | -11.7538 |
| CONTESTANT_G_turtle | 2026-10-09 | 2026-12-31 | 59 | -13.3900 | 17.6157 | CONTESTANT_A_turtle | -18.0870 | 21.7313 | 4.6970 |
| CONTESTANT_G_koala | 2026-10-09 | 2026-12-31 | 59 | -8.3721 | 12.8398 | CONTESTANT_A_koala | -7.9198 | 13.6078 | -0.4523 |
| CONTESTANT_G_meerkat-10 | 2026-10-09 | 2026-12-31 | 59 | 6.3070 | 2.8789 | CONTESTANT_A_meerkat-10 | 4.4670 | 4.1756 | 1.8400 |
| CONTESTANT_G_meerkat-20 | 2026-10-09 | 2026-12-31 | 59 | 8.0018 | 3.0861 | CONTESTANT_A_meerkat-20 | 6.3863 | 2.4347 | 1.6155 |
| CONTESTANT_G_meerkat-30 | 2026-10-09 | 2026-12-31 | 59 | 4.3418 | 3.2902 | CONTESTANT_A_meerkat-30 | 2.3461 | 4.2684 | 1.9957 |
| CONTESTANT_G_meerkat-40 | 2026-10-09 | 2026-12-31 | 59 | 4.9789 | 2.7566 | CONTESTANT_A_meerkat-40 | 3.8277 | 3.0262 | 1.1512 |
| CONTESTANT_G_meerkat-50 | 2026-10-09 | 2026-12-31 | 59 | -2.3984 | 4.9122 | CONTESTANT_A_meerkat-50 | 2.1231 | 3.5049 | -4.5215 |
| CONTESTANT_G_meerkat-60 | 2026-10-09 | 2026-12-31 | 59 | -3.5500 | 9.1638 | CONTESTANT_A_meerkat-60 | -2.0006 | 5.5113 | -1.5494 |
| CONTESTANT_G_meerkat-70 | 2026-10-09 | 2026-12-31 | 59 | -8.3569 | 15.4630 | CONTESTANT_A_meerkat-70 | -1.3608 | 9.0786 | -6.9961 |
| CONTESTANT_G_meerkat-80 | 2026-10-09 | 2026-12-31 | 59 | -2.7357 | 10.8802 | CONTESTANT_A_meerkat-80 | -4.7864 | 11.0934 | 2.0507 |
| CONTESTANT_G_meerkat-90 | 2026-10-09 | 2026-12-31 | 59 | -7.9344 | 11.5427 | CONTESTANT_A_meerkat-90 | -8.4081 | 13.6381 | 0.4738 |
| CONTESTANT_G_eagle-5-1 | 2026-10-09 | 2026-12-31 | 59 | 1.7611 | 15.1785 | CONTESTANT_A_eagle-5-1 | -24.7101 | 35.9263 | 26.4711 |
| CONTESTANT_G_eagle-11-2 | 2026-10-09 | 2026-12-31 | 59 | -5.2256 | 14.3923 | CONTESTANT_A_eagle-11-2 | -14.0808 | 25.3248 | 8.8552 |
| CONTESTANT_G_eagle-44-6 | 2026-10-09 | 2026-12-31 | 59 | 3.2356 | 4.6943 | CONTESTANT_A_eagle-44-6 | 1.2055 | 7.3507 | 2.0301 |
| CONTESTANT_G_eagle-66-9 | 2026-10-09 | 2026-12-31 | 59 | 3.8106 | 4.0042 | CONTESTANT_A_eagle-66-9 | 3.4104 | 5.5510 | 0.4002 |
| CONTESTANT_G_eagle-88-12 | 2026-10-09 | 2026-12-31 | 59 | 4.1715 | 2.1388 | CONTESTANT_A_eagle-88-12 | 1.9029 | 4.6005 | 2.2687 |
| CONTESTANT_G_whale-shark | 2026-10-09 | 2026-12-31 | 59 | 2.4605 | 2.5089 | CONTESTANT_A_whale-shark | 0.6772 | 3.5043 | 1.7833 |
| CONTESTANT_H_robot | 2026-10-30 | 2026-12-31 | 44 | 1.4167 | 7.8425 | CONTESTANT_G_robot | 3.8573 | 7.2491 | -2.4405 |
| CONTESTANT_H_sloth-1 | 2026-10-30 | 2026-12-31 | 44 | -0.2607 | 7.4306 | CONTESTANT_G_sloth-1 | 0.6960 | 7.9585 | -0.9568 |
| CONTESTANT_H_sloth-2 | 2026-10-30 | 2026-12-31 | 44 | -1.1638 | 6.8985 | CONTESTANT_G_sloth-2 | -3.3529 | 7.7852 | 2.1892 |
| CONTESTANT_H_sloth-3 | 2026-10-30 | 2026-12-31 | 44 | -0.6971 | 9.6226 | CONTESTANT_G_sloth-3 | -0.6529 | 9.6053 | -0.0443 |
| CONTESTANT_H_sloth-4 | 2026-10-30 | 2026-12-31 | 44 | -1.2566 | 9.3347 | CONTESTANT_G_sloth-4 | -0.2301 | 8.0456 | -1.0265 |
| CONTESTANT_H_snail-1 | 2026-10-30 | 2026-12-31 | 44 | -0.4706 | 7.4843 | CONTESTANT_G_snail-1 | 0.4353 | 8.0501 | -0.9059 |
| CONTESTANT_H_snail-2 | 2026-10-30 | 2026-12-31 | 44 | -0.6494 | 7.0923 | CONTESTANT_G_snail-2 | -3.4527 | 7.9218 | 2.8033 |
| CONTESTANT_H_snail-3 | 2026-10-30 | 2026-12-31 | 44 | -0.3331 | 9.3147 | CONTESTANT_G_snail-3 | -0.3023 | 9.2918 | -0.0308 |
| CONTESTANT_H_snail-4 | 2026-10-30 | 2026-12-31 | 44 | -0.4704 | 9.1519 | CONTESTANT_G_snail-4 | -0.9875 | 9.5825 | 0.5171 |
| CONTESTANT_H_rabbit-1 | 2026-10-30 | 2026-12-31 | 44 | 3.5020 | 7.3254 | CONTESTANT_G_rabbit-1 | -1.4291 | 9.3506 | 4.9311 |
| CONTESTANT_H_rabbit-2 | 2026-10-30 | 2026-12-31 | 44 | 4.8879 | 6.7687 | CONTESTANT_G_rabbit-2 | -1.2099 | 9.1025 | 6.0979 |
| CONTESTANT_H_turtle | 2026-10-30 | 2026-12-31 | 44 | -3.3102 | 10.2404 | CONTESTANT_G_turtle | -2.8172 | 10.6537 | -0.4929 |
| CONTESTANT_H_koala | 2026-10-30 | 2026-12-31 | 44 | -1.6502 | 11.2055 | CONTESTANT_G_koala | -0.3308 | 10.9062 | -1.3194 |
| CONTESTANT_H_meerkat-10 | 2026-10-30 | 2026-12-31 | 44 | 3.2052 | 3.3133 | CONTESTANT_G_meerkat-10 | 4.8135 | 2.8789 | -1.6083 |
| CONTESTANT_H_meerkat-20 | 2026-10-30 | 2026-12-31 | 44 | 3.5715 | 2.5219 | CONTESTANT_G_meerkat-20 | 6.4526 | 1.7554 | -2.8810 |
| CONTESTANT_H_meerkat-30 | 2026-10-30 | 2026-12-31 | 44 | 4.3252 | 2.1042 | CONTESTANT_G_meerkat-30 | 5.3631 | 2.2079 | -1.0378 |
| CONTESTANT_H_meerkat-40 | 2026-10-30 | 2026-12-31 | 44 | 5.9084 | 2.3219 | CONTESTANT_G_meerkat-40 | 4.6738 | 2.7566 | 1.2346 |
| CONTESTANT_H_meerkat-50 | 2026-10-30 | 2026-12-31 | 44 | 2.2718 | 5.9164 | CONTESTANT_G_meerkat-50 | 0.8359 | 4.9122 | 1.4359 |
| CONTESTANT_H_meerkat-60 | 2026-10-30 | 2026-12-31 | 44 | 2.4971 | 6.6243 | CONTESTANT_G_meerkat-60 | 0.7656 | 7.3568 | 1.7315 |
| CONTESTANT_H_meerkat-70 | 2026-10-30 | 2026-12-31 | 44 | 2.1296 | 10.5330 | CONTESTANT_G_meerkat-70 | 1.8199 | 11.0174 | 0.3097 |
| CONTESTANT_H_meerkat-80 | 2026-10-30 | 2026-12-31 | 44 | 1.1319 | 8.3683 | CONTESTANT_G_meerkat-80 | 4.2371 | 9.7375 | -3.1051 |
| CONTESTANT_H_meerkat-90 | 2026-10-30 | 2026-12-31 | 44 | -0.0119 | 12.5372 | CONTESTANT_G_meerkat-90 | -1.6033 | 10.6042 | 1.5914 |
| CONTESTANT_H_eagle-5-1 | 2026-10-30 | 2026-12-31 | 44 | 2.7612 | 9.6787 | CONTESTANT_G_eagle-5-1 | 2.0241 | 15.1785 | 0.7371 |
| CONTESTANT_H_eagle-11-2 | 2026-10-30 | 2026-12-31 | 44 | -1.7381 | 11.1665 | CONTESTANT_G_eagle-11-2 | -2.5472 | 12.6534 | 0.8091 |
| CONTESTANT_H_eagle-44-6 | 2026-10-30 | 2026-12-31 | 44 | 2.3220 | 5.0002 | CONTESTANT_G_eagle-44-6 | 2.2408 | 4.6943 | 0.0812 |
| CONTESTANT_H_eagle-66-9 | 2026-10-30 | 2026-12-31 | 44 | 2.2623 | 4.5768 | CONTESTANT_G_eagle-66-9 | 3.6710 | 4.0042 | -1.4087 |
| CONTESTANT_H_eagle-88-12 | 2026-10-30 | 2026-12-31 | 44 | 2.7361 | 2.7661 | CONTESTANT_G_eagle-88-12 | 3.4557 | 2.1388 | -0.7196 |
| CONTESTANT_H_whale-shark | 2026-10-30 | 2026-12-31 | 44 | 2.8985 | 3.0536 | CONTESTANT_G_whale-shark | 3.2160 | 2.5089 | -0.3175 |

# QuantPits Arena | Empirical Strategy Testbed & Benchmark Zoo

> An empirical research testbed comparing anonymous quantitative contestants under shared execution rules, normalized NAV accounting and matched random-ranking controls.

[![Python](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](#license)
[![Live Arena](https://img.shields.io/badge/Live%20Arena-arena.quantpits.com-success.svg)](https://arena.quantpits.com/)

## Current Repository Snapshot

The bundled data cover **2026-07-03 through 2026-11-20** across five parallel testbeds: **94 return sessions plus one initial NAV anchor = 95 NAV observations**. Full-season paths start at NAV **1.0000** on July 3; G starts its own observation NAV on October 9, and H on October 30.

Each testbed contains **8 anonymous contestants × 28 animal policies = 224 participant paths**, or **1,120 across five pools**: **168 full-season A–F paths** and **56 G/H observation paths** per pool. The original cumulative test family remains **840 comparisons**. G and H have no inherited full-season rank or random-control p value. Each pool retains **10 random TopK/DropN specifications × 100,000 paths plus one deterministic passive reference**: **5,000,000 random paths plus five references** in total. Benchmark records are excluded from participant counts.

| Testbed | Cumulative A–F leader | NAV | Cumulative return | Latest dispatch |
| :--- | :--- | ---: | ---: | :--- |
| csirun300 subset (246 stocks) | CONTESTANT_D_meerkat-20 | 1.1639 | +16.39% | [November 20 review](chronicles/en/episode_20_weekly_review.md) |
| CSI 300 full universe (300 stocks) | CONTESTANT_B_meerkat-20 | 1.1851 | +18.51% | [November 20 review](chronicles/en/season_csi300_20261120.md) |
| CSI 500 | CONTESTANT_B_eagle-5-1 | 1.1109 | +11.09% | [November 20 review](chronicles/en/season_csi500_20261120.md) |
| CSI 800 | CONTESTANT_D_meerkat-10 | 1.1099 | +10.99% | [November 20 review](chronicles/en/season_csi800_20261120.md) |
| CSI 1000 | CONTESTANT_B_sloth-2 | 1.0017 | +0.17% | [November 20 review](chronicles/en/season_csi1000_20261120.md) |

These standings use the full A–F observation period. Later entrants use common-window comparisons with the same animal. The release preserves historical NAV, trades and signals under the repaired daily-bar research policy. Historical replay does not establish a pre-market commitment. See the [execution and statistical contract](docs/EVALUATION_V2.md).

### Latest Week: November 16–20

Returns divide November 20 close by **November 13 close**: **5 return sessions and 6 NAV observations**. The November 13 decision was executed on November 16.

| Testbed | Market index | Taotie | A–F paths positive / 168 | A–F weekly leader | Weekly return |
| :--- | ---: | ---: | ---: | :--- | ---: |
| csirun300 subset (246 stocks) | -1.54% | -0.10% | 47 | CONTESTANT_B_meerkat-10 | +2.53% |
| CSI 300 full universe (300 stocks) | -1.54% | +0.17% | 40 | CONTESTANT_B_meerkat-20 | +3.41% |
| CSI 500 | -7.11% | -0.97% | 3 | CONTESTANT_F_eagle-5-1 | +4.45% |
| CSI 800 | -3.00% | -0.17% | 10 | CONTESTANT_A_meerkat-40 | +0.87% |
| CSI 1000 | -11.15% | -0.77% | 0 | CONTESTANT_C_meerkat-20 | -3.57% |

All four external market indices declined, and the median full-season path return was negative in every pool. Only **3/168** CSI 500 paths gained; **all 168** CSI 1000 paths fell. CSI 1000's weekly first place at **-3.57%** is the smallest loss, not a positive return. D now leads cumulatively in csirun300 and CSI 800; B leads the other three pools. Taotie's five-session mean closing cash ratio was **88.59%** in CSI 1000, so its index return gap does not isolate selection skill. No market-factor attribution has been tested.

At this cutoff, **322/840** full-season paths have raw cumulative p < 0.05 and **124/840** have Bonferroni-adjusted p < 0.05. The corresponding November 13 counts were 321 and 118. These cumulative tests start on July 3; the weekly table covers five-session returns. Rising cumulative counts do not certify this week's winners.

### Observation participants: G and H

G has an independent observation window from October 9 close and first simulated execution on October 12. G now has **30 return sessions / 31 NAV observations**.

H inherited its five-pool portfolio states and delayed signal queues at **October 30 close**, with first execution on **November 2**. Its own record now has **15 return sessions / 16 NAV observations**. Later revisions continue H's own holdings, fees and NAV. Actual version activations follow the declared decision and execution schedule.

H/G Sloth-3/4 and Snail-3/4 remain equal over the October 30–November 20 common window: **20 paired paths across five pools**. Delay-1 and delay-2 paths have diverged. These ties follow inherited signal queues, and the variants share market history; fifteen sessions do not establish a persistent benefit. G and H receive no inherited cumulative p values.

For the fixed **Robot** handler, differences are in percentage points:

| Testbed | G−A: this week | G−A: since October 9 | H−G: this week | H−G: since October 30 | H−A: since October 30 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| csirun300 subset (246 stocks) | +1.27 | +5.90 | +0.46 | -0.12 | +3.50 |
| CSI 300 full universe (300 stocks) | +1.14 | +2.50 | +0.63 | +1.22 | +3.70 |
| CSI 500 | -3.02 | -6.77 | -0.72 | -0.01 | -6.69 |
| CSI 800 | -1.82 | -5.54 | +0.50 | +1.24 | -3.85 |
| CSI 1000 | -1.05 | +0.25 | -0.41 | -0.63 | +0.20 |

The latest articles retain all 28 animals for G and H over both the reporting week and their respective entry windows. H's two windows are November 13–20 and October 30–November 20. The existing Compare presets offer **A/G, G/H and A/H**; selecting all three aligns to October 30. Only differences computed over identical dates can be added. See [participant lifecycle rules](docs/PARTICIPANT_LIFECYCLE.md).

The flagship's [Episode 13](chronicles/en/episode_13_the_three_day_trial.md) covers September 28–30, and [Episode 14](chronicles/en/episode_14_the_two_day_return.md) covers October 8–9. **September 28 had a rebalance; October 8–9 only valued the same holdings, with zero new trades.** Separate dispatches and settlements do not imply separate rebalances.

The full CSI 300, CSI 500, CSI 800 and CSI 1000 testbeds each have an independent M3 report. Their September body uses August 28 close as the return anchor and September 30 as the cutoff; October 8–9 appears in a separate appendix. The full dispatch index is in [Chronicles](chronicles/README.md).

## Explore the Dashboard

From the repository root:

```bash
python3 -m http.server 8080 --directory web
```

Open `http://localhost:8080`. Use the season selector to switch among the five testbeds, then explore the overview, leaderboard, NAV curves, animal comparisons and dispatches.

The bundled frontend datasets require no model inference or Python analytics stack to browse. The browser loads charting, math-rendering and font assets from external CDNs; completely offline browsing requires local copies of those assets. The dashboard reads one complete evaluation bundle for consistent data generation.

The website is deployed through **Cloudflare Pages**, using `web/` as the static publication directory. Include its `_headers` and `_redirects` files in release checks; production branch and build settings belong to the Cloudflare project configuration.

The Markdown parser is pinned locally under `web/js/vendor/`, with its distribution license. Browser dependencies must be tracked or included in the pending commit: an ignored local file is absent from a clean deployment checkout. For local discussion checks use `localhost`, which is included in the existing Giscus origin configuration.

## Evaluation Scope and Evidence

- **Common starting point:** historical reputation contributes no weight to Arena rankings. Comparisons use normalized NAV and percentage returns under standardized simulation budgets.
- **Execution constraints:** the portfolio engine applies round-lot constraints, transaction costs, tradability checks, affordability skips and daily marking to market.
- **Matched controls:** random rankings use the corresponding portfolio specification. Cumulative null results must be matched to the same pool and cutoff date; they are not automatically monthly or two-day tests.
- **Statistical limits:** upper-tail empirical probabilities use finite-sample plus-one correction. Winner selection, multiple comparisons and differences in entry exposure limit interpretation; a nominal p-value below 0.05 does not certify alpha.
- **Exposure matters:** constrained Taotie can retain substantial cash. Sloth and Snail have different entry histories. Return differences alone do not isolate selection, cash shelter or signal decay.

The five active seasons appear in this order: **csirun300, CSI300, CSI500, CSI800, CSI1000**. The earlier separate preview is retired; the current execution policy, Ghost reference and daily monkey NAV apply directly to csirun300.

`season_01` uses **csirun300**, the live-aligned **246-stock subset of CSI 300**, replaying its preserved historical signals under the repaired engine. **`season_csi300`** uses **csi300**, the **full 300-stock universe**, with its own predictions, checkpoints, portfolio benchmarks and 1,000,000 random controls and one deterministic reference. Select it in the dashboard or use `?season=csi300`; `?season=csirun300` selects the live-aligned subset. Both use the CSI 300 index, while their executable and capital-scenario portfolios cover their respective pools.

The full CSI 300 history was reconstructed on **2026-10-10**, from the common July 3 anchor through October 9. Its M1–M2 and M3 reports are retrospective; filling historical data does not constitute a prospective commitment. Other testbeds' July–August baseline was also simulated retrospectively. All current dispatches have been recalculated under the repaired policy; a completed report alone does not establish a verifiable pre-market commitment.

The full CSI 300 definition has 300 constituents, but one has no supplied local market rows after September 14. The six full-season contestants therefore have 299 scored names thereafter. Missing quotes prevent trading; existing holdings use the last available price. This data limitation is recorded in the season and its M3 report.

### The 28-Animal Zoo

| Family | Handlers | Execution rule |
| :--- | :--- | :--- |
| Baseline | Robot | TopK=22, DropN=3 |
| Cold-start signal delay | Sloth 1–4 | Begin in cash, then use signals delayed by 1–4 evaluation cycles |
| Warm-start signal delay | Snail 1–4 | Enter with the initial signal, then use delayed signals after the entry phase |
| Turnover | Turtle, Rabbit 1–2 | DropN=1, 11 or 22 with TopK=22 |
| Polarity | Koala | Invert the ranking |
| Rank geometry | Meerkat 10–90 | Nine ranking bands with the canonical portfolio policy |
| Concentration and breadth | Eagle suite | TopK/DropN: 5/1, 11/2, 44/6, 66/9, 88/12 |
| Broad selection | Whale Shark | TopK=123, DropN=17 |

The independent **Taotie** and **Ghost Taotie** portfolios sit outside the 28 contestant handlers. Taotie is the executable universe reference; Ghost is a separate capital-granularity scenario retaining costs and round lots. Each testbed also has its corresponding external market index and matched monkey distributions. Monkeys keep their cash and positions across weeks, draw random rankings only at scheduled weekly rebalances, and save actual daily NAV. Daily P05, median and P95 cover every valuation date, including days without a rebalance. **The Rock** is a separate simplicity reference, not another contestant path.

## Maintainer Operations and Holiday Alignment

**Holiday updates follow the maintainer's explicit notification.** The maintainer determines when to update and supplies any holiday execution arrangement needed to stay as close as possible to live trading. New market data, a report boundary or a nominal weekly date does not by itself authorize an advance, makeup trade or change to the execution schedule.

The current implementation rebalances at Monday open and skips rebalancing when Monday is closed. This matches the recorded September 28–October 9 run. Future holiday exceptions must follow the maintainer's supplied schedule and be supported by the calendar and execution workflow before advancing; they must not be inferred from this single holiday example. Alignment concerns decision cutoffs, execution dates and accounting conventions, while public outputs remain anonymous and normalized.

After an update and target cutoff have been authorized, use the prepared execution environment:

```bash
conda activate qlib_cupy

# Replace the cutoff with the maintainer-specified date.
TARGET_DATE=YYYY-MM-DD

# Extend only missing prediction dates; preserve existing history.
for universe in csirun300 csi300 csi500 csi800 csi1000; do
    python cli.py infer-update --universe "$universe" --end-date "$TARGET_DATE" || exit 1
done

# Native roll-forward: configuration -> incremental settlement ->
# matched controls -> frontend export -> English dispatch sync -> privacy audit.
python cli.py rollforward --end-date "$TARGET_DATE"
```

`rollforward` advances all missing settlement segments through the authorized cutoff in staging. A same-week extension appends new valuation dates without repeating trades. Verify actual NAV end dates and checkpoint progress rather than relying on the configured horizon. Preserve historical NAV and prediction prefixes; routine maintenance uses the existing checkpoints.

Run one inference pool at a time, followed by one roll-forward; avoid overlapping inference, evaluation and browser checks. Full five-pool monkey evaluation can take longer than the earlier two-to-three-minute estimate. Use an explicit timeout, bound CPU and memory for the host, monitor actual progress and inspect checkpoints before resuming an interrupted command. The [SOP](docs/SEASON_ROLLFORWARD_SOP.md) describes the resource and recovery checks. The legacy `scripts/infer_all_contestants.py` has a fixed historical cutoff; `infer-update` is the current incremental entry point.

See the [Roll-Forward SOP](docs/SEASON_ROLLFORWARD_SOP.md), [Holiday Execution Review](docs/HOLIDAY_REBALANCE_REVIEW.md) and [Agent Instructions](AGENTS.md) for operational details.

## Local Execution and Repository Layout

The repository provides the execution engine, animal policies, null controls, export tooling and precompiled frontend data. Running a new tournament additionally requires local market data, private model assets and a configured execution environment. Production order routing and brokerage connectivity belong to the live system.

```text
arena/                  Calendar, execution, inference, controls and exporters
cli.py                  Native inference and roll-forward commands
seasons/                Declarative testbed configurations
manifests/public/       Anonymous public contestant descriptions
manifests/private/      Local private mappings, ignored by Git
artifacts/              Local assets and prediction caches, ignored by Git
runs/                   Local checkpoints and generated evaluation outputs
chronicles/en/          Public English dispatch sources
chronicles/zh/          Local Chinese chronicles
web/                    Dashboard, five season datasets and English dispatch copies
scripts/                Privacy audit and maintenance utilities
tests/                  Calendar, execution, controls and automation regressions
```

Public files contain anonymous contestant identities and relative repository paths. Private assets and serialized state stay outside Git tracking.

## Verification

For changes to execution or maintenance automation:

```bash
PYTHONPATH=. pytest
python3 scripts/audit_privacy.py
```

For documentation changes, verify dates, figures and links against the current repository exports, then run the privacy audit. Frontend release checks include `tests/test_web_deploy_assets.py` and `tests/test_web_release.py`; browser checks should serve a copy containing only tracked files and pending, non-ignored additions. Confirm that latest Markdown files, all five pool datasets and the complete bundle are included together. The repaired evaluation passes the full regression suite, including independent source-quote mapping, bounded-control reference equivalence, same-week recovery, complete commitment disk round trips and small-p serialization checks. Historical raw signals are checked against the archived originals; all five pool generations and date-matched significance families are verified.

## Disclaimer

For research, educational and informational purposes only. The Arena evaluates research candidates under declared simulation and execution assumptions; it does not provide investment recommendations. Historical and simulated results do not establish future performance. Interpret every result within its stated window, exposure and statistical limits.

See the [Research & Legal Disclaimer](https://arena.quantpits.com/#disclaimer) for the full disclosure.

## License

MIT License. Copyright (c) QuantPits Research.

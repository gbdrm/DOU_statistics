# DOU forum comment positivity by language

Sampling study of comment language (Ukrainian / Russian / other) and sentiment
on the [DOU forum](https://dou.ua/forums/), Dec 2026.

## Method

- Systematic sample of forum listing pages, ordered by last activity. The 2026 runs took the
  first 25 topics of each page; the 2020–2025 run used all 30 topics a page shows.
- Each topic assigned to its **publication** month/year; up to 10 comments
  **dated in that same month/year** classified per topic (the newest visible ones in
  the 2026 runs; "best comments" duplicates ignored, collapsed threads not expanded).
- Language: Ukrainian / Russian / other-or-mixed (symbol/English/code/link-only
  = other; surzhyk = dominant language).
- Sentiment: positive (praise/thanks/support/humor/constructive help) /
  neutral (factual) / negative (complaint/mockery/hostility/criticism),
  scored +1 / 0 / −1; reported average is the mean.
- Deleted-comment placeholders counted as Ukrainian neutral.
- Read-only sampling; no sign-in, posting, or liking. No comment text stored —
  aggregates only.

Caveats: comments were labelled by an LLM agent and not checked against human labels. Two separate runs over
roughly the same late-2026 weeks differ (Ukrainian +0.18 vs +0.23, Russian −0.18 vs −0.34), so read averages
as approximate. Judgment-based coding (sarcasm/surzhyk), 10-comment cap underweights
mega-threads, listing order by last activity means bumped old topics are
excluded by the publication-date assignment.

## Results so far

### 2026 monthly (1,781 topics, 7,787 comments; December partial to Dec 18)

Year: Ukrainian 88.0% of sampled comments, avg positivity **+0.13**;
Russian 8.3%, avg **−0.30**. Ukrainian positivity ended the year higher than it
started (Jan +0.02 → Nov +0.23), but not steadily: it dipped in May (+0.05) and
September (+0.09). Russian share rose to 12% in Sep–Oct. Russian monthly averages
rest on ~20–100 comments each, so treat them as noisy. With 95% sampling intervals (bootstrap over page
batches): Ukrainian +0.10 to +0.16, Russian −0.38 to −0.22. Single months overlap; October–December
(+0.21) is above January–September (+0.10).
See `data/dou-2026-monthly.csv` and the chart below.

![2026 monthly positivity](dou-2026-positivity.png)

### First 1,000 topics (late Oct – 18 Dec 2026, 4,830 comments)

Ukrainian 86.8%, avg +0.18; Russian 9.9%, avg −0.18.

### 2020–2025 yearly (~500 topics/year target)

In progress — see `data/batch-log-2020-2025-yearly.md`. Note: DOU
rate-blocked the sampling browser partway (plain "Forbidden"), so some
batches are partial; missing pages are named in the batch log. Of 25 planned 4-page batches, 10 are complete, 8 partial,
5 got no data and 2 (pages 548–569 and 660–681) were never logged. Most gaps fall in 2020–2022, so those
years are not yet comparable. Any resumption
runs later at a normal, slow pace; the block is not routed around.

## Files

- `data/dou-2026-monthly.csv` — 2026 monthly table
- `data/batch-log-*.md` — per-batch aggregates and sampling design
- `dou-2026-positivity.png` — 2026 chart
- `tools/check_stats.py` — recomputes every number from the batch logs
- `tools/chart.py` — redraws the chart

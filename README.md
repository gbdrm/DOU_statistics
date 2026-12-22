# DOU forum comment positivity by language

Sampling study of comment language (Ukrainian / Russian / other) and sentiment
on the [DOU forum](https://dou.ua/forums/), Dec 2026.

## Method

- Systematic sample of forum listing pages (30 topics/page, ordered by last activity).
- Each topic assigned to its **publication** month/year; up to 10 comments
  **dated in that same month/year** classified per topic (display order,
  "best comments" duplicates ignored, collapsed threads not expanded).
- Language: Ukrainian / Russian / other-or-mixed (symbol/English/code/link-only
  = other; surzhyk = dominant language).
- Sentiment: positive (praise/thanks/support/humor/constructive help) /
  neutral (factual) / negative (complaint/mockery/hostility/criticism),
  scored +1 / 0 / −1; reported average is the mean.
- Deleted-comment placeholders counted as Ukrainian neutral.
- Read-only sampling; no sign-in, posting, or liking. No comment text stored —
  aggregates only.

Caveats: judgment-based coding (sarcasm/surzhyk), 10-comment cap underweights
mega-threads, listing order by last activity means bumped old topics are
excluded by the publication-date assignment.

## Results so far

### 2026 monthly (1,781 topics, 7,787 comments; December partial to Dec 18)

Year: Ukrainian 88.0% of sampled comments, avg positivity **+0.13**;
Russian 8.3%, avg **−0.30**. Ukrainian positivity rose through the year
(Jan +0.02 → Nov +0.23); Russian share spiked to 12% in Sep–Oct.
See `data/dou-2026-monthly.csv` and `dou-2026-positivity.png`.

### First 1,000 topics (late Oct – 18 Dec 2026, 4,830 comments)

Ukrainian 86.8%, avg +0.18; Russian 9.9%, avg −0.18.

### 2020–2025 yearly (~500 topics/year target)

In progress — see `data/batch-log-2020-2025-yearly.md`. Note: DOU
rate-blocked the sampling browser partway (plain "Forbidden"), so some
batches are partial; missing pages are named in the batch log.

## Files

- `data/dou-2026-monthly.csv` — 2026 monthly table
- `data/batch-log-*.md` — per-batch aggregates and sampling design
- `dou-2026-positivity.png` — 2026 chart

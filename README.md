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
See `data/dou-2026-monthly.csv`. (Chart PNGs are not in this repo yet.)

### First 1,000 topics (late Oct – 18 Dec 2026, 4,830 comments)

Ukrainian 86.8%, avg +0.18; Russian 9.9%, avg −0.18.

### 2020–2025 yearly (~500 topics/year target)

| Year | Topics | Comments | UA share | UA avg | RU share | RU avg |
|---|---|---|---|---|---|---|
| 2020 | 151 | 1,254 | 30.1% | +0.29 ±0.07 | 58.4% | +0.17 ±0.06 |
| 2021 | 182 | 1,450 | 35.4% | +0.06 ±0.07 | 57.4% | +0.01 ±0.06 |
| 2022 | 393 | 2,402 | 67.5% | +0.26 ±0.04 | 23.3% | +0.05 ±0.07 |
| 2023 | 531 | 2,959 | 81.3% | +0.19 ±0.03 | 11.2% | −0.09 ±0.09 |
| 2024 | 442 | 2,467 | 86.3% | +0.16 ±0.04 | 8.0% | −0.11 ±0.12 |
| 2025 | 518 | 2,429 | 87.2% | +0.10 ±0.04 | 8.5% | −0.29 ±0.11 |

Russian was the majority language in 2020–2021, dropped to 23% in 2022 and
~8% by 2024–2025, while its average positivity slid from mildly positive to
−0.29. Ukrainian share rose 30% → 87%; its positivity peaked in 2022 (+0.26).

Caveat: 2020/2021 fell short of the ~500-topic target (151/182 topics)
because DOU rate-blocked the sampling browser partway (plain "Forbidden"):
16 of 25 batches complete, 5 partial, 4 no-data; missing pages are named in
`data/batch-log-2020-2025-yearly.md`. See `data/dou-yearly-2020-2025.csv`.

## Files

- `data/dou-2026-monthly.csv` — 2026 monthly table
- `data/dou-yearly-2020-2025.csv` — 2020–2025 yearly table
- `data/batch-log-*.md` — per-batch aggregates and sampling design

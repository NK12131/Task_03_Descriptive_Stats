# Task 03 — Generalized Descriptive Statistics System (Milestone B)

A data summarization system that accepts any CSV dataset and produces
descriptive statistics without dataset-specific hardcoding.
Tested against three 2024 U.S. election datasets: Facebook Ads,
Facebook Posts, and Twitter/X Posts.

---

## Datasets

**Source:** [2024 Election Social Media Data — Google Drive]

| File | Rows | Columns | Description |
|---|---|---|---|
| `2024_fb_ads_president_scored_anon.csv` | 246,745 | 41 | Facebook ads referencing presidential candidates |
| `2024_fb_posts_president_scored_anon.csv` | 19,009 | 56 | Facebook posts from political pages |
| `2024_tw_posts_president_scored_anon.csv` | 27,304 | 47 | Twitter/X posts from political accounts |

> **Do not commit data files.** Download CSVs, place them in the project folder,
> and pass the path as a command-line argument.

---

## Setup

```bash
pip install -r requirements.txt   # pandas, polars
# pure_python_stats.py has zero external dependencies
```

---

## Running the Scripts

All three analysis scripts accept **any CSV** as a positional argument:

```bash
# Facebook Ads
python pure_python_stats.py  2024_fb_ads_president_scored_anon.csv
python pandas_stats.py       2024_fb_ads_president_scored_anon.csv
python polars_stats.py       2024_fb_ads_president_scored_anon.csv

# Facebook Posts
python pure_python_stats.py  2024_fb_posts_president_scored_anon.csv
python pandas_stats.py       2024_fb_posts_president_scored_anon.csv
python polars_stats.py       2024_fb_posts_president_scored_anon.csv

# Twitter/X Posts
python pure_python_stats.py  2024_tw_posts_president_scored_anon.csv
python pandas_stats.py       2024_tw_posts_president_scored_anon.csv
python polars_stats.py       2024_tw_posts_president_scored_anon.csv
```

### Cross-dataset comparison

```bash
python cross_dataset_compare.py \
    2024_fb_ads_president_scored_anon.csv \
    2024_fb_posts_president_scored_anon.csv \
    2024_tw_posts_president_scored_anon.csv

# Save comparison as markdown
python cross_dataset_compare.py \
    2024_fb_ads_president_scored_anon.csv \
    2024_fb_posts_president_scored_anon.csv \
    2024_tw_posts_president_scored_anon.csv \
    --save-md
```

---

## Project Structure

```
Task_03_Descriptive_Stats/
├── pure_python_stats.py      # Standard library only — works on any CSV
├── pandas_stats.py           # Pandas — works on any CSV
├── polars_stats.py           # Polars — works on any CSV
├── cross_dataset_compare.py  # Compares shared columns across datasets
├── requirements.txt
├── CROSS_DATASET.md          # Cross-platform findings (auto-generated)
└── README.md
```

---

## How Generalization Works

The key design challenge in Milestone B is making the same script work on
three different schemas without any hardcoded column names or dataset-specific
conditionals. Every piece of dataset-specific logic was replaced with a heuristic:

| Challenge | Solution |
|---|---|
| Hardcoded filename | Command-line argument |
| Hardcoded column names | `detect_group_keys()` — priority-ordered candidate list |
| Hardcoded numeric columns | `infer_type()` — 80% float threshold |
| Hardcoded dict-string columns | `_looks_like_dict_string()` — detects `{` prefix heuristic |
| Hardcoded encoding | Tries utf-8-sig → utf-8 → latin-1 in order |

### `detect_group_keys()` logic

Checks column names against priority-ordered candidate lists:
- **Primary group:** `page_id` → `account_id` → `user_id` → `Facebook_Id` → ...
- **Secondary group:** `ad_id` → `post_id` → `tweet_id` → `id`
- **Date group:** `ad_creation_time` → `Post Created Date` → `createdAt` → `month_year`

This produces different but appropriate groupings for each dataset:
- FB Ads → grouped by `page_id`, `page_id + ad_id`, and `ad_creation_time`
- FB Posts → grouped by `Facebook_Id` (21 unique pages)
- Twitter → grouped by `id` (tweet-level, all unique)

No `if dataset == "ads"` conditionals anywhere.

---

## What Each Script Computes

| Statistic | Pure Python | Pandas | Polars |
|---|:---:|:---:|:---:|
| Dynamic type inference | ✓ | ✓ | ✓ |
| Missing values per column | ✓ | ✓ | ✓ |
| Numeric: count, mean, min, max, std, median | ✓ | ✓ | ✓ |
| Categorical: count, unique, mode, top-5 | ✓ | ✓ | ✓ |
| Auto-detected grouped analysis | ✓ | ✓ | ✓ |
| Auto dict-string expansion | ✓ | ✓ | ✓ |

---

## Cross-Dataset Findings (Summary)

All three datasets share 27 columns — the Illuminating Project binary classification
flags. Key patterns observed across platforms:

- **Call-to-action messaging** is concentrated in ads (57%) vs posts (13%) and tweets (11%). Fundraising CTAs are almost entirely an ad strategy (ads: 23%, posts: 2%, tweets: 1%).
- **Issue-based messaging** increases from paid to organic: ads (38%) → FB posts (46%) → tweets (51%). Twitter is the most policy-focused format.
- **Attack messaging** is highest on Twitter (31%) vs ads (27%) vs FB posts (22%).
- **Scam flags** are concentrated in ads (7.2%) vs posts (2%) vs tweets (1.2%) — nearly 6x higher in ads.
- **Null patterns** differ by platform: Twitter has a consistent 4.7% null rate across all illuminating columns, indicating ~1,270 tweets were not scored. FB Ads has zero nulls across all illuminating columns.

See [CROSS_DATASET.md](CROSS_DATASET.md) for the full per-column comparison tables.

---

## Reproducibility

Running any script against the same input file produces identical results.
All three scripts normalize to population std (ddof=0) for cross-script
comparability; both population and sample std values are printed side by side.
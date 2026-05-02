"""
pandas_stats.py  —  Task 03 / Milestone B
Generalized descriptive statistics using Pandas.
Works on any well-formed CSV: Facebook Ads, Facebook Posts, Twitter/X Posts,
or any other dataset.

Usage:
    python pandas_stats.py <path_to_csv>

Design principle:
  Zero dataset-specific conditionals. Column names, grouping keys, and
  dict-string columns are all detected dynamically at runtime.
"""

import sys
import os
import ast
import argparse
import warnings

import pandas as pd
import numpy as np

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=pd.errors.PerformanceWarning)


# ═══════════════════════════════════════════════════════════
# LOADING
# ═══════════════════════════════════════════════════════════

def load_dataframe(filepath: str) -> pd.DataFrame:
    for enc in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            df = pd.read_csv(filepath, encoding=enc, low_memory=False)
            print(f"  Loaded {df.shape[0]:,} rows x {df.shape[1]} columns  [{enc}]")
            return df
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Could not decode: {filepath}")


# ═══════════════════════════════════════════════════════════
# DICT-STRING DETECTION & EXPANSION
# ═══════════════════════════════════════════════════════════

def _looks_like_dict_string(series: pd.Series, sample_size: int = 100) -> bool:
    sample = series.dropna().astype(str).head(sample_size)
    if len(sample) == 0:
        return False
    hits = sample.str.strip().str.startswith("{").sum()
    return hits / len(sample) >= 0.5


def _parse_bound(s, bound="lower_bound"):
    if pd.isna(s) or not str(s).strip().startswith("{"):
        return np.nan
    try:
        d = ast.literal_eval(str(s).strip())
        val = d.get(bound) or d.get("lower_bound")
        return float(val) if val else np.nan
    except Exception:
        return np.nan


def expand_dict_cols(df: pd.DataFrame) -> pd.DataFrame:
    """Auto-detect and expand any Meta-style dict-string columns."""
    for col in list(df.columns):
        if df[col].dtype == object and _looks_like_dict_string(df[col]):
            df[f"{col}_lower"] = df[col].apply(lambda v: _parse_bound(v, "lower_bound"))
            print(f"  Detected dict-string column: '{col}' → added '{col}_lower'")
    return df


# ═══════════════════════════════════════════════════════════
# GROUPING KEY DETECTION
# ═══════════════════════════════════════════════════════════

_PRIMARY_KEY_CANDIDATES = [
    "page_id", "account_id", "user_id", "author_id",
    "page_name", "account_name", "screen_name",
]
_SECONDARY_KEY_CANDIDATES = [
    "ad_id", "post_id", "tweet_id", "id",
]
_DATE_KEY_CANDIDATES = [
    "date", "post_date", "created_at", "tweet_date",
    "ad_creation_time", "ad_delivery_start_time",
]


def detect_group_keys(df: pd.DataFrame) -> dict:
    h_lower = {c.lower(): c for c in df.columns}
    configs = {}

    primary = next((h_lower[c] for c in _PRIMARY_KEY_CANDIDATES if c in h_lower), None)
    if primary:
        configs[f"by_{primary}"] = [primary]
        secondary = next((h_lower[c] for c in _SECONDARY_KEY_CANDIDATES if c in h_lower), None)
        if secondary:
            configs[f"by_{primary}_and_{secondary}"] = [primary, secondary]

    date_col = next((h_lower[c] for c in _DATE_KEY_CANDIDATES if c in h_lower), None)
    if date_col:
        configs[f"by_{date_col}"] = [date_col]

    if not configs:
        configs[f"by_{df.columns[0]}"] = [df.columns[0]]

    return configs


# ═══════════════════════════════════════════════════════════
# SECTIONS
# ═══════════════════════════════════════════════════════════

SEP  = "─" * 72
SEP2 = "═" * 72


def section_overview(df: pd.DataFrame, dataset_name: str):
    print(f"\n{SEP2}")
    print("  DATASET OVERVIEW")
    print(f"{SEP2}")
    print(f"  Dataset : {dataset_name}")
    print(f"  Rows    : {df.shape[0]:,}")
    print(f"  Columns : {df.shape[1]}")
    print(f"  Memory  : {df.memory_usage(deep=True).sum() / 1024**2:.1f} MB")
    print()

    null_sum = df.isnull().sum()
    null_pct = (df.isnull().mean() * 100).round(2)

    print(f"  {'Column':<45} {'Dtype':<12} {'Missing':>9}  {'%':>5}")
    print(f"  {'─'*45} {'─'*12} {'─'*9}  {'─'*5}")
    for col in df.columns:
        disp = (col[:43] + "…") if len(col) > 44 else col
        print(f"  {disp:<45} {str(df[col].dtype):<12} "
              f"{null_sum[col]:>9,}  {null_pct[col]:>4.1f}%")


def section_numeric(df: pd.DataFrame):
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    if not numeric_cols:
        return numeric_cols

    print(f"\n{SEP2}")
    print(f"  NUMERIC COLUMNS  ({len(numeric_cols)})")
    print(f"{SEP2}")

    for col in numeric_cols:
        s = df[col].dropna()
        n = len(s)
        miss = df[col].isna().sum()
        miss_pct = miss / len(df) * 100

        def f(v): return f"{v:,.4f}" if pd.notna(v) else "N/A"

        print(f"\n  ┌ {col}  [numeric]")
        print(f"  │  non-null : {n:>10,}   missing  : {miss:>8,}  ({miss_pct:.1f}%)")
        print(f"  │  mean     : {f(s.mean()):>14}   std (pop): {f(s.std(ddof=0)):>12}")
        print(f"  │  std(smp) : {f(s.std(ddof=1)):>14}   (Pandas default = ddof=1)")
        print(f"  │  min      : {f(s.min()):>14}   max      : {f(s.max()):>12}")
        print(f"  │  median   : {f(s.median()):>14}   skew     : {f(s.skew()):>12}")
        print(f"  └{'─'*60}")

    return numeric_cols


def section_categorical(df: pd.DataFrame):
    categorical_cols = df.select_dtypes(exclude="number").columns.tolist()
    if not categorical_cols:
        return categorical_cols

    print(f"\n{SEP2}")
    print(f"  CATEGORICAL COLUMNS  ({len(categorical_cols)})")
    print(f"{SEP2}")

    for col in categorical_cols:
        series = df[col].dropna().astype(str).str.strip()
        n_valid  = len(series)
        n_miss   = df[col].isna().sum()
        n_unique = series.nunique()
        miss_pct = n_miss / len(df) * 100
        vc = series.value_counts()

        print(f"\n  ┌ {col}  [categorical]")
        print(f"  │  non-null : {n_valid:>10,}   missing : {n_miss:>8,}  ({miss_pct:.1f}%)")
        print(f"  │  unique   : {n_unique:>10,}   mode    : "
              f"{str(vc.index[0])[:42] if len(vc) else 'N/A'}")
        print(f"  │  top 5 values:")
        for val, cnt in vc.head(5).items():
            pct = cnt / n_valid * 100 if n_valid else 0
            disp = (str(val)[:52] + "…") if len(str(val)) > 53 else str(val)
            print(f"  │      {cnt:>8,}  ({pct:5.1f}%)  {disp}")
        print(f"  └{'─'*60}")

    return categorical_cols


def section_grouped(df: pd.DataFrame, key_cols: list, numeric_cols: list, label: str):
    print(f"\n{SEP}")
    print(f"  GROUPED ANALYSIS — {label}")
    print(f"  Key columns : {key_cols}")
    print(SEP)

    if not numeric_cols:
        print("  No numeric columns to aggregate.\n")
        return

    agg_dict = {col: ["count", "mean", "min", "max", "std", "median"]
                for col in numeric_cols}

    grouped = df.groupby(key_cols, dropna=False).agg(agg_dict)
    sizes   = df.groupby(key_cols, dropna=False).size()

    n_groups = len(grouped)
    print(f"\n  Groups found: {n_groups:,}")
    print(f"  Group size  —  min={sizes.min()}  max={sizes.max()}  "
          f"mean={sizes.mean():.1f}  median={sizes.median()}")

    # Top 10 groups by size
    top_keys = sizes.sort_values(ascending=False).head(10).index
    preview  = grouped.loc[top_keys]
    print(f"\n  Top 10 groups by size:")
    print(preview.to_string())
    print()


# ═══════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="Pandas generalized descriptive stats — Milestone B"
    )
    parser.add_argument("file", help="Path to any CSV dataset")
    args = parser.parse_args()

    filepath = args.file
    if not os.path.isfile(filepath):
        print(f"[ERROR] File not found: {filepath}")
        sys.exit(1)

    dataset_name = os.path.basename(filepath)

    print(f"\n{SEP2}")
    print("  PANDAS DESCRIPTIVE STATISTICS  —  Milestone B")
    print(f"  Dataset : {dataset_name}")
    print(f"{SEP2}\n")

    print("  Loading...")
    df = load_dataframe(filepath)
    df = expand_dict_cols(df)

    section_overview(df, dataset_name)
    numeric_cols = section_numeric(df)
    section_categorical(df)

    # ── Grouped analysis ─────────────────────────────────────
    print(f"\n{SEP2}")
    print("  GROUPED ANALYSIS")
    print(f"{SEP2}")

    group_configs = detect_group_keys(df)
    print(f"  Detected grouping columns: {group_configs}")

    for label, key_cols in group_configs.items():
        key_cols = [c for c in key_cols if c in df.columns]
        if key_cols and numeric_cols:
            section_grouped(df, key_cols, numeric_cols, label)

    print(f"\n{SEP2}")
    print(f"  PANDAS COMPLETE  —  {dataset_name}")
    print(f"{SEP2}\n")


if __name__ == "__main__":
    main()

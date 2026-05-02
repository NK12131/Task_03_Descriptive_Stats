"""
pure_python_stats.py  —  Task 03 / Milestone B
Generalized descriptive statistics using ONLY the Python standard library.
Works on any well-formed CSV: Facebook Ads, Facebook Posts, Twitter/X Posts,
or any other dataset.

Usage:
    python pure_python_stats.py <path_to_csv>

What it does:
  - Accepts any CSV via command-line argument (no hardcoded filenames)
  - Detects column types dynamically (no hardcoded column lists)
  - Handles missing values, mixed types, and encoding issues gracefully
  - Performs grouped analysis using heuristically detected grouping columns
  - Outputs results clearly labeled with the source dataset name

Design principle:
  Zero dataset-specific conditionals. The same code path runs for all three
  datasets. If it breaks on a new file, the fix goes into the generic helpers,
  not into a dataset-specific branch.
"""

import csv
import math
import sys
import os
import ast
import argparse
from collections import defaultdict, Counter


# ═══════════════════════════════════════════════════════════
# LOADING
# ═══════════════════════════════════════════════════════════

def load_csv(filepath: str):
    """
    Return (headers, col_data, n_rows).
    col_data: dict  col_name -> list[str]
    Tries utf-8-sig, utf-8, latin-1 in order.
    """
    for enc in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            col_data = {}
            with open(filepath, newline="", encoding=enc) as fh:
                reader = csv.DictReader(fh)
                headers = list(reader.fieldnames or [])
                for h in headers:
                    col_data[h] = []
                n_rows = 0
                for row in reader:
                    n_rows += 1
                    for h in headers:
                        col_data[h].append(row.get(h, ""))
                    if n_rows % 50_000 == 0:
                        print(f"    ... {n_rows:,} rows loaded")
            print(f"  Loaded {n_rows:,} rows x {len(headers)} columns  [{enc}]")
            return headers, col_data, n_rows
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Could not decode file: {filepath}")


# ═══════════════════════════════════════════════════════════
# TYPE HELPERS
# ═══════════════════════════════════════════════════════════

_MISSING_SENTINELS = {"", "nan", "none", "n/a", "na", "null", "undefined", "nil"}

def is_missing(v) -> bool:
    return v is None or str(v).strip().lower() in _MISSING_SENTINELS


def try_float(v):
    """Return (float, True) or (None, False)."""
    if is_missing(v):
        return None, False
    cleaned = str(v).strip().replace(",", "").replace("$", "").replace("%", "")
    try:
        return float(cleaned), True
    except ValueError:
        return None, False


def infer_type(values: list) -> str:
    """'numeric' if >=80% of non-missing values parse as float, else 'categorical'."""
    non_missing = [v for v in values if not is_missing(v)]
    if not non_missing:
        return "categorical"
    numeric_count = sum(1 for v in non_missing if try_float(v)[1])
    return "numeric" if numeric_count / len(non_missing) >= 0.80 else "categorical"


# ═══════════════════════════════════════════════════════════
# DICT-STRING DETECTION & EXPANSION
# (Meta Ad Library stores spend/impressions as dict-strings)
# ═══════════════════════════════════════════════════════════

def _looks_like_dict_string(values: list, sample_size: int = 100) -> bool:
    """Heuristic: does this column contain Meta-style dict-strings?"""
    sample = [v for v in values[:sample_size] if not is_missing(v)]
    if not sample:
        return False
    hits = sum(1 for v in sample if str(v).strip().startswith("{"))
    return hits / len(sample) >= 0.5


def parse_dict_bound(s, bound="lower_bound"):
    if is_missing(s):
        return None
    try:
        d = ast.literal_eval(str(s).strip())
        val = d.get(bound) or d.get("lower_bound")
        f, ok = try_float(val)
        return f if ok else None
    except Exception:
        return None


def expand_dict_cols(headers: list, col_data: dict) -> tuple:
    """
    Detect and expand any dict-string columns.
    Adds a <col>_lower column for each one found.
    Returns updated (headers, col_data).
    """
    new_cols = []
    for col in list(headers):
        if _looks_like_dict_string(col_data[col]):
            new_col = f"{col}_lower"
            col_data[new_col] = [
                str(parse_dict_bound(v)) if parse_dict_bound(v) is not None else ""
                for v in col_data[col]
            ]
            new_cols.append(new_col)
            print(f"  Detected dict-string column: '{col}' → added '{new_col}'")
    headers = headers + new_cols
    return headers, col_data


# ═══════════════════════════════════════════════════════════
# STATISTICS
# ═══════════════════════════════════════════════════════════

def compute_numeric_stats(raw_values: list) -> dict:
    nums = []
    missing = 0
    for v in raw_values:
        f, ok = try_float(v)
        if ok:
            nums.append(f)
        else:
            missing += 1
    if not nums:
        return dict(count=0, missing=missing,
                    mean=None, min=None, max=None, std=None, median=None)
    n = len(nums)
    mean_val = sum(nums) / n
    std_val  = math.sqrt(sum((x - mean_val) ** 2 for x in nums) / n)
    s = sorted(nums)
    mid = n // 2
    median_val = s[mid] if n % 2 == 1 else (s[mid - 1] + s[mid]) / 2.0
    return dict(count=n, missing=missing,
                mean=round(mean_val, 4), min=min(nums), max=max(nums),
                std=round(std_val, 4), median=median_val)


def compute_categorical_stats(raw_values: list, top_n: int = 5) -> dict:
    non_missing = [str(v).strip() for v in raw_values if not is_missing(v)]
    missing = len(raw_values) - len(non_missing)
    if not non_missing:
        return dict(count=0, missing=missing, unique=0,
                    mode=None, mode_freq=0, top5=[])
    freq = Counter(non_missing)
    most_common = freq.most_common()
    return dict(count=len(non_missing), missing=missing,
                unique=len(freq),
                mode=most_common[0][0], mode_freq=most_common[0][1],
                top5=most_common[:top_n])


# ═══════════════════════════════════════════════════════════
# GROUPING KEY DETECTION
# ═══════════════════════════════════════════════════════════

# Ordered priority lists — first match wins per "slot"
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


def detect_group_keys(headers: list) -> dict:
    """
    Heuristically determine sensible grouping columns.
    Returns dict: label -> [col_name, ...]
    Works for all three dataset schemas without any hardcoding.
    """
    h_lower = {h.lower(): h for h in headers}
    configs = {}

    # Primary group (account / page level)
    primary = next((h_lower[c] for c in _PRIMARY_KEY_CANDIDATES if c in h_lower), None)
    if primary:
        configs[f"by_{primary}"] = [primary]

        # Secondary group (ad / post / tweet level)
        secondary = next((h_lower[c] for c in _SECONDARY_KEY_CANDIDATES if c in h_lower), None)
        if secondary:
            configs[f"by_{primary}_and_{secondary}"] = [primary, secondary]

    # Date-level group
    date_col = next((h_lower[c] for c in _DATE_KEY_CANDIDATES if c in h_lower), None)
    if date_col:
        configs[f"by_{date_col}"] = [date_col]

    # Fallback: use first column
    if not configs:
        configs[f"by_{headers[0]}"] = [headers[0]]

    return configs


# ═══════════════════════════════════════════════════════════
# GROUPED ANALYSIS
# ═══════════════════════════════════════════════════════════

def build_groups(col_data: dict, n_rows: int, key_cols: list) -> dict:
    groups = defaultdict(lambda: defaultdict(list))
    all_cols = list(col_data.keys())
    for i in range(n_rows):
        key = tuple(str(col_data[c][i]).strip() for c in key_cols)
        for col in all_cols:
            groups[key][col].append(col_data[col][i])
    return dict(groups)


def summarise_groups(groups: dict, numeric_cols: list, key_cols: list) -> list:
    rows = []
    for key, grp in groups.items():
        entry = {key_cols[i]: key[i] for i in range(len(key_cols))}
        entry["group_size"] = len(next(iter(grp.values())))
        for col in numeric_cols:
            s = compute_numeric_stats(grp.get(col, []))
            for stat_name, stat_val in s.items():
                entry[f"{col}__{stat_name}"] = stat_val
        rows.append(entry)
    return rows


# ═══════════════════════════════════════════════════════════
# DISPLAY
# ═══════════════════════════════════════════════════════════

SEP  = "─" * 72
SEP2 = "═" * 72

def _fmt(v, dec=2):
    if v is None: return "N/A"
    if isinstance(v, float): return f"{v:,.{dec}f}"
    return str(v)


def print_numeric_col(col, s, n_rows):
    miss_pct = s["missing"] / n_rows * 100 if n_rows else 0
    print(f"\n  ┌ {col}  [numeric]")
    print(f"  │  non-null : {s['count']:>10,}   missing : {s['missing']:>8,}  ({miss_pct:.1f}%)")
    print(f"  │  mean     : {_fmt(s['mean']):>14}   std (pop) : {_fmt(s['std']):>12}")
    print(f"  │  min      : {_fmt(s['min']):>14}   max       : {_fmt(s['max']):>12}")
    print(f"  │  median   : {_fmt(s['median']):>14}")
    print(f"  └{'─'*60}")


def print_categorical_col(col, s, n_rows):
    miss_pct = s["missing"] / n_rows * 100 if n_rows else 0
    print(f"\n  ┌ {col}  [categorical]")
    print(f"  │  non-null : {s['count']:>10,}   missing : {s['missing']:>8,}  ({miss_pct:.1f}%)")
    print(f"  │  unique   : {s['unique']:>10,}   mode    : {str(s['mode'])[:42]}")
    print(f"  │  top 5 values:")
    for val, cnt in s["top5"]:
        pct = cnt / s["count"] * 100 if s["count"] else 0
        disp = (str(val)[:52] + "…") if len(str(val)) > 53 else str(val)
        print(f"  │      {cnt:>8,}  ({pct:5.1f}%)  {disp}")
    print(f"  └{'─'*60}")


def print_group_results(group_results, key_cols, label, numeric_cols, top_n=10):
    print(f"\n{SEP}")
    print(f"  GROUPED ANALYSIS — {label}")
    print(f"  Key columns : {key_cols}")
    print(f"  Groups found: {len(group_results):,}")
    print(SEP)
    sorted_results = sorted(group_results,
                            key=lambda r: r.get("group_size", 0), reverse=True)
    print(f"\n  Top {min(top_n, len(sorted_results))} groups by size:")
    for row in sorted_results[:top_n]:
        key_str = "  |  ".join(f"{c}={str(row.get(c,''))[:25]}" for c in key_cols)
        size = row.get("group_size", "?")
        sample = []
        for col in numeric_cols[:2]:
            mv = row.get(f"{col}__mean")
            if mv is not None:
                sample.append(f"{col}_mean={_fmt(mv)}")
        extra = "   ".join(sample)
        print(f"    [{key_str}]   n={size:,}   {extra}")

    sizes = [r.get("group_size", 0) for r in group_results]
    if sizes:
        n = len(sizes)
        s = sorted(sizes)
        mid = n // 2
        med = s[mid] if n % 2 == 1 else (s[mid-1] + s[mid]) / 2
        print(f"\n  Group size  min={min(sizes):,}  max={max(sizes):,}  "
              f"mean={sum(sizes)/n:.1f}  median={med}")
    print()


# ═══════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="Pure Python generalized descriptive stats — Milestone B"
    )
    parser.add_argument("file", help="Path to any CSV dataset")
    args = parser.parse_args()

    filepath = args.file
    if not os.path.isfile(filepath):
        print(f"[ERROR] File not found: {filepath}")
        sys.exit(1)

    dataset_name = os.path.basename(filepath)

    print(f"\n{SEP2}")
    print("  PURE PYTHON DESCRIPTIVE STATISTICS  —  Milestone B")
    print(f"  Dataset : {dataset_name}")
    print(f"{SEP2}\n")

    print("  Loading...")
    headers, col_data, n_rows = load_csv(filepath)

    # Auto-detect and expand dict-string columns
    headers, col_data = expand_dict_cols(headers, col_data)

    # Infer column types
    col_types = {col: infer_type(col_data[col]) for col in headers}
    numeric_cols     = [c for c in headers if col_types[c] == "numeric"]
    categorical_cols = [c for c in headers if col_types[c] == "categorical"]

    # ── Dataset overview ─────────────────────────────────────
    print(f"\n{SEP2}")
    print("  DATASET OVERVIEW")
    print(f"{SEP2}")
    print(f"  Dataset : {dataset_name}")
    print(f"  Rows    : {n_rows:,}")
    print(f"  Columns : {len(headers)}")
    print()
    print(f"  {'Column':<45} {'Type':<12} {'Missing':>9}  {'%':>5}")
    print(f"  {'─'*45} {'─'*12} {'─'*9}  {'─'*5}")
    for col in headers:
        miss = sum(1 for v in col_data[col] if is_missing(v))
        miss_pct = miss / n_rows * 100 if n_rows else 0
        disp = (col[:43] + "…") if len(col) > 44 else col
        print(f"  {disp:<45} {col_types[col]:<12} {miss:>9,}  {miss_pct:>4.1f}%")

    # ── Per-column statistics ────────────────────────────────
    print(f"\n{SEP2}")
    print(f"  NUMERIC COLUMNS  ({len(numeric_cols)})")
    print(f"{SEP2}")
    for col in numeric_cols:
        s = compute_numeric_stats(col_data[col])
        print_numeric_col(col, s, n_rows)

    print(f"\n{SEP2}")
    print(f"  CATEGORICAL COLUMNS  ({len(categorical_cols)})")
    print(f"{SEP2}")
    for col in categorical_cols:
        s = compute_categorical_stats(col_data[col])
        print_categorical_col(col, s, n_rows)

    # ── Grouped analysis ─────────────────────────────────────
    print(f"\n{SEP2}")
    print("  GROUPED ANALYSIS")
    print(f"{SEP2}")

    group_configs = detect_group_keys(headers)
    print(f"  Detected grouping columns: {group_configs}")

    for label, key_cols in group_configs.items():
        key_cols = [c for c in key_cols if c in headers]
        if not key_cols:
            continue
        print(f"\n  Building groups [{label}] ...")
        groups = build_groups(col_data, n_rows, key_cols)
        group_results = summarise_groups(groups, numeric_cols, key_cols)
        print_group_results(group_results, key_cols, label, numeric_cols)

    print(f"\n{SEP2}")
    print(f"  PURE PYTHON COMPLETE  —  {dataset_name}")
    print(f"{SEP2}\n")


if __name__ == "__main__":
    main()

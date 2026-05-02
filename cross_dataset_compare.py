"""
cross_dataset_compare.py  —  Task 03 / Milestone B
Compares shared columns across all three datasets using Pandas.

Usage:
    python cross_dataset_compare.py <ads_csv> <posts_csv> <tweets_csv>

What it does:
  1. Loads all three datasets
  2. Identifies columns present in ALL three files
  3. Compares summary statistics for those shared columns
  4. Highlights similarities and differences across platforms
  5. Prints a summary report (and optionally saves as CROSS_DATASET.md)
"""

import sys
import os
import ast
import argparse

import pandas as pd
import numpy as np


# ═══════════════════════════════════════════════════════════
# LOADING
# ═══════════════════════════════════════════════════════════

def load_df(filepath: str, label: str) -> pd.DataFrame:
    for enc in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            df = pd.read_csv(filepath, encoding=enc, low_memory=False)
            print(f"  [{label}] {df.shape[0]:,} rows x {df.shape[1]} cols  [{enc}]  "
                  f"({os.path.basename(filepath)})")
            return df
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Could not decode: {filepath}")


# ═══════════════════════════════════════════════════════════
# DICT-STRING EXPANSION
# ═══════════════════════════════════════════════════════════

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
    for col in list(df.columns):
        if df[col].dtype == object:
            sample = df[col].dropna().astype(str).head(50)
            if len(sample) and sample.str.strip().str.startswith("{").mean() >= 0.5:
                df[f"{col}_lower"] = df[col].apply(lambda v: _parse_bound(v))
    return df


# ═══════════════════════════════════════════════════════════
# SHARED COLUMN DETECTION
# ═══════════════════════════════════════════════════════════

def find_shared_columns(datasets: dict) -> list:
    """Return columns present in ALL datasets (case-insensitive match)."""
    sets = []
    for label, df in datasets.items():
        sets.append({c.lower() for c in df.columns})
    shared_lower = sets[0].intersection(*sets[1:])

    # Map back to actual column names using first dataset's casing
    first_df = list(datasets.values())[0]
    col_map  = {c.lower(): c for c in first_df.columns}
    return sorted(col_map[c] for c in shared_lower if c in col_map)


# ═══════════════════════════════════════════════════════════
# COMPARISON
# ═══════════════════════════════════════════════════════════

SEP  = "─" * 72
SEP2 = "═" * 72


def compare_numeric_col(col: str, datasets: dict):
    """Print side-by-side numeric stats for one column across all datasets."""
    print(f"\n  Column: {col}  [numeric]")
    print(f"  {'Stat':<12}", end="")
    for label in datasets:
        print(f"  {label:>18}", end="")
    print()
    print(f"  {'─'*12}", end="")
    for _ in datasets:
        print(f"  {'─'*18}", end="")
    print()

    stats_rows = {}
    for label, df in datasets.items():
        # Try original column name or _lower variant
        actual_col = col
        if col not in df.columns:
            actual_col = f"{col}_lower"
        if actual_col not in df.columns:
            stats_rows[label] = {}
            continue
        s = pd.to_numeric(df[actual_col], errors="coerce").dropna()
        stats_rows[label] = {
            "count":  len(s),
            "mean":   s.mean(),
            "median": s.median(),
            "std":    s.std(ddof=0),
            "min":    s.min(),
            "max":    s.max(),
            "null%":  df[actual_col].isna().mean() * 100,
        }

    for stat in ["count", "mean", "median", "std", "min", "max", "null%"]:
        print(f"  {stat:<12}", end="")
        for label in datasets:
            val = stats_rows[label].get(stat)
            if val is None:
                print(f"  {'N/A':>18}", end="")
            elif stat == "count":
                print(f"  {int(val):>18,}", end="")
            elif stat == "null%":
                print(f"  {val:>17.1f}%", end="")
            else:
                print(f"  {val:>18,.4f}", end="")
        print()


def compare_categorical_col(col: str, datasets: dict):
    """Print side-by-side categorical stats for one column across all datasets."""
    print(f"\n  Column: {col}  [categorical]")
    print(f"  {'Stat':<12}", end="")
    for label in datasets:
        print(f"  {label:>18}", end="")
    print()
    print(f"  {'─'*12}", end="")
    for _ in datasets:
        print(f"  {'─'*18}", end="")
    print()

    stats_rows = {}
    for label, df in datasets.items():
        if col not in df.columns:
            stats_rows[label] = {}
            continue
        s = df[col].dropna().astype(str).str.strip()
        vc = s.value_counts()
        stats_rows[label] = {
            "count":  len(s),
            "unique": s.nunique(),
            "mode":   str(vc.index[0])[:16] if len(vc) else "N/A",
            "null%":  df[col].isna().mean() * 100,
        }

    for stat in ["count", "unique", "mode", "null%"]:
        print(f"  {stat:<12}", end="")
        for label in datasets:
            val = stats_rows[label].get(stat)
            if val is None:
                print(f"  {'N/A':>18}", end="")
            elif stat in ("count", "unique"):
                print(f"  {int(val):>18,}", end="")
            elif stat == "null%":
                print(f"  {val:>17.1f}%", end="")
            else:
                print(f"  {str(val):>18}", end="")
        print()


def generate_markdown_report(datasets: dict, shared_cols: list,
                              numeric_shared: list, cat_shared: list) -> str:
    """Generate a CROSS_DATASET.md report string."""
    lines = []
    lines.append("# CROSS_DATASET.md — Task 03 / Milestone B\n")
    lines.append("## Cross-Platform Comparison: Facebook Ads, Facebook Posts, Twitter/X Posts\n")

    lines.append("## Dataset Shapes\n")
    lines.append("| Dataset | Rows | Columns |")
    lines.append("|---|---|---|")
    for label, df in datasets.items():
        lines.append(f"| {label} | {df.shape[0]:,} | {df.shape[1]} |")
    lines.append("")

    lines.append(f"## Shared Columns ({len(shared_cols)} total)\n")
    lines.append("Columns present in all three datasets:\n")
    for c in shared_cols:
        lines.append(f"- `{c}`")
    lines.append("")

    lines.append(f"## Numeric Shared Columns ({len(numeric_shared)})\n")
    for col in numeric_shared:
        lines.append(f"### `{col}`\n")
        lines.append("| Stat | " + " | ".join(datasets.keys()) + " |")
        lines.append("|---|" + "|".join(["---|"] * len(datasets)))
        for stat in ["count", "mean", "median", "std", "min", "max", "null%"]:
            row = [f"`{stat}`"]
            for label, df in datasets.items():
                actual_col = col if col in df.columns else f"{col}_lower"
                if actual_col not in df.columns:
                    row.append("N/A")
                    continue
                s = pd.to_numeric(df[actual_col], errors="coerce").dropna()
                if stat == "count":    row.append(f"{len(s):,}")
                elif stat == "mean":   row.append(f"{s.mean():,.4f}")
                elif stat == "median": row.append(f"{s.median():,.4f}")
                elif stat == "std":    row.append(f"{s.std(ddof=0):,.4f}")
                elif stat == "min":    row.append(f"{s.min():,.4f}")
                elif stat == "max":    row.append(f"{s.max():,.4f}")
                elif stat == "null%":  row.append(f"{df[actual_col].isna().mean()*100:.1f}%")
            lines.append("| " + " | ".join(row) + " |")
        lines.append("")

    lines.append(f"## Categorical Shared Columns ({len(cat_shared)})\n")
    for col in cat_shared:
        lines.append(f"### `{col}`\n")
        lines.append("| Stat | " + " | ".join(datasets.keys()) + " |")
        lines.append("|---|" + "|".join(["---|"] * len(datasets)))
        for stat in ["count", "unique", "mode", "null%"]:
            row = [f"`{stat}`"]
            for label, df in datasets.items():
                if col not in df.columns:
                    row.append("N/A")
                    continue
                s = df[col].dropna().astype(str).str.strip()
                vc = s.value_counts()
                if stat == "count":   row.append(f"{len(s):,}")
                elif stat == "unique": row.append(f"{s.nunique():,}")
                elif stat == "mode":  row.append(str(vc.index[0])[:20] if len(vc) else "N/A")
                elif stat == "null%": row.append(f"{df[col].isna().mean()*100:.1f}%")
            lines.append("| " + " | ".join(row) + " |")
        lines.append("")

    lines.append("## Key Observations\n")
    lines.append("*(Fill in after reviewing the numbers above)*\n")
    lines.append("- Which platform had the highest engagement metrics?\n")
    lines.append("- Were any shared columns distributed very differently across platforms?\n")
    lines.append("- What do the null rates tell you about data collection differences?\n")

    return "\n".join(lines)


# ═══════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="Cross-dataset comparison across all three election datasets"
    )
    parser.add_argument("ads",    help="Path to Facebook Ads CSV")
    parser.add_argument("posts",  help="Path to Facebook Posts CSV")
    parser.add_argument("tweets", help="Path to Twitter/X Posts CSV")
    parser.add_argument("--save-md", action="store_true",
                        help="Save report as CROSS_DATASET.md")
    args = parser.parse_args()

    for f in [args.ads, args.posts, args.tweets]:
        if not os.path.isfile(f):
            print(f"[ERROR] File not found: {f}")
            sys.exit(1)

    print(f"\n{SEP2}")
    print("  CROSS-DATASET COMPARISON  —  Milestone B")
    print(f"{SEP2}\n")

    print("  Loading datasets...")
    datasets = {
        "FB Ads":   load_df(args.ads,    "FB Ads"),
        "FB Posts": load_df(args.posts,  "FB Posts"),
        "Tweets":   load_df(args.tweets, "Tweets"),
    }

    print("\n  Expanding dict-string columns...")
    datasets = {label: expand_dict_cols(df) for label, df in datasets.items()}

    # ── Schema comparison ─────────────────────────────────
    print(f"\n{SEP2}")
    print("  SCHEMA COMPARISON")
    print(f"{SEP2}")

    all_cols = {}
    for label, df in datasets.items():
        for col in df.columns:
            all_cols.setdefault(col, []).append(label)

    print(f"\n  {'Column':<45} {'Present in'}")
    print(f"  {'─'*45} {'─'*30}")

    in_all     = [c for c, labels in all_cols.items() if len(labels) == 3]
    in_two     = [c for c, labels in all_cols.items() if len(labels) == 2]
    in_one     = [c for c, labels in all_cols.items() if len(labels) == 1]

    print(f"\n  Columns in ALL three datasets ({len(in_all)}):")
    for c in sorted(in_all):
        print(f"    {c}")

    print(f"\n  Columns in exactly two datasets ({len(in_two)}):")
    for c in sorted(in_two):
        labels = ", ".join(all_cols[c])
        print(f"    {c:<45} {labels}")

    print(f"\n  Columns unique to one dataset ({len(in_one)}):")
    for c in sorted(in_one):
        labels = all_cols[c][0]
        print(f"    {c:<45} {labels}")

    # ── Shared column stats ───────────────────────────────
    shared_cols = find_shared_columns(datasets)

    # Classify shared columns by type (using first dataset)
    first_df = list(datasets.values())[0]
    numeric_shared = [c for c in shared_cols
                      if pd.to_numeric(first_df[c], errors="coerce").notna().mean() >= 0.5]
    cat_shared     = [c for c in shared_cols if c not in numeric_shared]

    print(f"\n{SEP2}")
    print(f"  SHARED COLUMN STATISTICS  ({len(shared_cols)} shared columns)")
    print(f"{SEP2}")

    if numeric_shared:
        print(f"\n  ── Numeric shared columns ({len(numeric_shared)}) ──")
        for col in numeric_shared:
            compare_numeric_col(col, datasets)

    if cat_shared:
        print(f"\n  ── Categorical shared columns ({len(cat_shared)}) ──")
        for col in cat_shared:
            compare_categorical_col(col, datasets)

    # ── Markdown report ───────────────────────────────────
    if args.save_md:
        md = generate_markdown_report(datasets, shared_cols, numeric_shared, cat_shared)
        with open("CROSS_DATASET.md", "w", encoding="utf-8") as fh:
            fh.write(md)
        print(f"\n  Saved: CROSS_DATASET.md")

    print(f"\n{SEP2}")
    print("  CROSS-DATASET COMPARISON COMPLETE")
    print(f"{SEP2}\n")


if __name__ == "__main__":
    main()

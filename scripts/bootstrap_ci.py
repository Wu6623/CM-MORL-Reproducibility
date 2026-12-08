"""Compute seed-level percentile bootstrap intervals for CM-MORL metrics."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


BOOTSTRAP_REPETITIONS = 10_000
BOOTSTRAP_SEED = 42
CONFIDENCE = 0.95
REFERENCE = "CM-MORL"
CONTROLLED_ADDITIVE = "Additive"
METRICS = ("joint_success", "dev_pass", "opt_gap")
DEFAULT_CSV = Path(__file__).resolve().parents[1] / "results" / "seed_metrics.csv"


def read_runs(source, metric):
    """Return one sorted, seed-indexed series per method."""
    frame = pd.read_csv(source, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    required = {"seed", "method", metric}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"Missing CSV columns: {', '.join(missing)}")
    if frame.empty:
        raise ValueError("The CSV contains only a header. Add original per-seed measurements.")
    if not isinstance(frame.index, pd.RangeIndex):
        raise ValueError("A CSV row has more fields than the header.")

    for column in ("seed", "method"):
        frame[column] = frame[column].str.strip()
        if frame[column].eq("").any():
            raise ValueError(f"Every row needs a nonempty {column}.")
    duplicates = frame.duplicated(["method", "seed"], keep=False)
    if duplicates.any():
        row = frame.loc[duplicates].iloc[0]
        raise ValueError(f"Duplicate run for method {row['method']!r}, seed {row['seed']!r}.")

    values = pd.to_numeric(frame[metric], errors="coerce")
    if not np.isfinite(values.to_numpy(dtype=float)).all():
        raise ValueError(f"Every row needs a finite numeric value for {metric}.")
    if metric in ("joint_success", "dev_pass") and not values.between(0, 100).all():
        raise ValueError(f"{metric} must be a percentage between 0 and 100.")
    frame[metric] = values

    runs = {}
    for method, group in frame.groupby("method", sort=True):
        if len(group) < 2:
            raise ValueError(f"{method!r} needs at least two independent seeds.")
        runs[method] = group.set_index("seed")[metric].sort_index()
    return runs


def bootstrap_mean_ci(values, rng):
    """Return the observed mean, sample SD, and percentile CI for the mean."""
    values = np.asarray(values, dtype=float)
    samples = rng.choice(values, size=(BOOTSTRAP_REPETITIONS, len(values)), replace=True)
    tail = (1.0 - CONFIDENCE) / 2.0
    lower, upper = np.quantile(samples.mean(axis=1), [tail, 1.0 - tail])
    return values.mean(), values.std(ddof=1), lower, upper


def paired_differences(runs, baseline):
    if REFERENCE not in runs or baseline not in runs:
        raise ValueError(f"A paired comparison requires both {REFERENCE!r} and {baseline!r}.")
    if baseline == REFERENCE:
        raise ValueError("Choose a baseline different from CM-MORL.")
    reference = runs[REFERENCE]
    other = runs[baseline]
    if not reference.index.equals(other.index):
        raise ValueError(
            f"Unmatched seed IDs for {REFERENCE!r} and {baseline!r}. "
            "Paired analysis requires identical seed sets. Use --unpaired for summaries only."
        )
    return reference - other


def report(source, metric, paired_with, unpaired):
    runs = read_runs(source, metric)
    # The controlled additive experiment is the design with documented matching.
    if paired_with is None:
        paired_with = []
        if not unpaired and REFERENCE in runs and CONTROLLED_ADDITIVE in runs:
            paired_with = [CONTROLLED_ADDITIVE]
    differences = {name: paired_differences(runs, name) for name in paired_with}
    rng = np.random.default_rng(BOOTSTRAP_SEED)

    print(f"Per-method {metric} (95% percentile bootstrap CI)")
    print("method\tn_seeds\tmean\tsample_sd\tci_lower\tci_upper")
    for method, values in runs.items():
        mean, sd, lower, upper = bootstrap_mean_ci(values, rng)
        print(f"{method}\t{len(values)}\t{mean:.4f}\t{sd:.4f}\t{lower:.4f}\t{upper:.4f}")

    if differences:
        units = "gap units" if metric == "opt_gap" else "percentage points"
        print(f"\nPaired differences, {REFERENCE} minus baseline ({units}, 95% CI)")
        print("baseline\tn_pairs\tmean_difference\tci_lower\tci_upper")
        for method, values in differences.items():
            mean, _, lower, upper = bootstrap_mean_ci(values, rng)
            print(f"{method}\t{len(values)}\t{mean:.4f}\t{lower:.4f}\t{upper:.4f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=DEFAULT_CSV,
                        help="Input CSV (default: results/seed_metrics.csv).")
    parser.add_argument("--metric", choices=METRICS, default="joint_success")
    comparison = parser.add_mutually_exclusive_group()
    comparison.add_argument("--paired-with", action="append", metavar="METHOD",
                            help="A confirmed matched baseline. Repeat for additional methods.")
    comparison.add_argument("--unpaired", action="store_true",
                            help="Compute per-method summaries only.")
    args = parser.parse_args()
    try:
        report(args.csv, args.metric, args.paired_with, args.unpaired)
    except (OSError, ValueError) as error:
        parser.exit(2, f"bootstrap_ci: {error}\n")


if __name__ == "__main__":
    main()

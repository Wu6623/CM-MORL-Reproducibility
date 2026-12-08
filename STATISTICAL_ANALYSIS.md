# Statistical analysis

## Experimental unit and input

The experimental unit is an independently trained policy run identified by its random seed. The top 100 candidates from one run contribute to that run's success rate. Ten independent runs per method are reported in the benchmark.

[Seed metrics](results/seed_metrics.csv) is distributed as an input schema with the following header.

```csv
seed,method,joint_success,dev_pass,opt_gap
```

Enter one row per method and original seed ID. Use percentages on a 0–100 scale for `joint_success` and `dev_pass` and the reported gap scale for `opt_gap`. Use distinct method labels for the main fixed-weight baseline, tuned weighted-sum baseline, and controlled additive reward. Reserve the label `Additive` for the controlled additive reward ablation with confirmed matching. Preserve original seed IDs, including any leading zeros.

## Per-method percentile bootstrap

For each method with $n$ independent seeds, resample $n$ seed-level values with replacement and take their mean. Repeat 10,000 times. The 2.5th and 97.5th percentiles of those means form the 95% percentile interval. Report the observed mean and sample standard deviation (denominator $n-1$) alongside the interval.

Run from the repository root with Python 3, NumPy, and pandas. To install the analysis dependencies in your environment, use `python -m pip install numpy pandas`. The bootstrap random generator uses seed 42. The measurements CSV supplies the training seed IDs.

```sh
python scripts/bootstrap_ci.py
```

The default metric is `joint_success`. Select `--metric dev_pass` or `--metric opt_gap` to analyze another column. An optional CSV path overrides the repository default.

## Paired comparisons

When the experimental design matches runs across methods, calculate one difference per seed, $d_s=y_{\text{CM-MORL},s}-y_{\text{baseline},s}$. Resample the $n$ differences with replacement and take the percentiles of the bootstrap means. For a rate, the difference and interval are in percentage points.

Once the run logs confirm that the additive comparison used matched seeds, the following command prints both the per-method summaries and the paired interval.

```sh
python scripts/bootstrap_ci.py results/seed_metrics.csv --paired-with Additive
```

With both `CM-MORL` and `Additive` present, the default command also analyzes that protocol-defined pair. To select a different set of comparisons, repeat `--paired-with METHOD` for each confirmed pairing. The script aligns rows by seed ID and requires identical ID sets for each requested comparison. Equal seed counts alone cannot establish pairing. For independently designed comparisons, pass `--unpaired` to request only per-method summaries.

## Interpreting the published summaries

An interval computed as $\bar y \pm 1.96\,s/\sqrt{10}$ uses a normal approximation. The seed-level percentile interval requires the original run values. Means and standard deviations alone cannot recover it.

The ablation table transcribes the reported *p*-values. Reproducing a multiplicity-adjusted significance test requires its test statistic, comparison family, and adjustment procedure. The bootstrap script estimates intervals for method means and paired differences. [Ablation study](EXPERIMENTS.md#ablation-study)

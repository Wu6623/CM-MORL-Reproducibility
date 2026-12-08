# Release checklist

## Method and configuration

- [x] Algorithm 1 fits the binding ensemble and evaluation oracle before the independent policy runs. [Algorithm](ALGORITHM.md)
- [x] The Equation (7) schedule covers rounds 1–80. Its weight is 0 at round 16, 0.3 at round 28, and 0.6 at round 40. [Curriculum](CURRICULUM.md)
- [x] The reward document gives the multiplicative and additive objectives with the same feasibility multiplier. [Reward ablation](REWARD_ABLATION.md)
- [x] The training configuration records the reported hyperparameters and identifies the two manuscript baseline descriptions by location. [Configuration](TRAINING_CONFIG.yaml)

## Results and sources

- [x] The original weighted-sum baseline, tuned weighted-sum baseline, and controlled additive reward have distinct labels. [Experimental results](EXPERIMENTS.md)
- [x] HER2 and PD-1 values are labeled as study-reported aggregates. The PD-1 reference panel identifies its antibodies, structure accessions, mutant and control counts, assay, and normalization. [Tables and sources](EXPERIMENTS.md#her2-and-pd-1-study-results)
- [x] Binding-data sources and the three related methods link to the underlying publications. [Benchmark](README.md#benchmark-and-training-budget) · [Related work](RELATED_WORK.md)

## Statistical files and data scope

- [x] The input CSV defines one row per method and independent seed, with separate fields for joint success, developability pass rate, and optimization gap. [CSV schema](results/seed_metrics.csv)
- [x] The analysis uses 10,000 percentile bootstrap draws and aligns confirmed pairs by seed ID. Duplicate runs and mismatched paired IDs produce an input error. [Analysis procedure](STATISTICAL_ANALYSIS.md) · [Script](scripts/bootstrap_ci.py)
- [x] External assay data are referenced at their original access points. The distributed result tables contain the study summaries and the seed CSV contains the schema. [Public PD-1 data access](https://www.naturalantibody.com/ab-design/)

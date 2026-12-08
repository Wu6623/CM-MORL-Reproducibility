# CM-MORL: Reproducibility and Supplementary Materials

**CM-MORL: Curriculum-Based Multi-Objective Reinforcement Learning for Antibody Sequence Optimization**

Y. Wu, M. Winkel, and F. Tan · ICASSP 2027 submission

CM-MORL optimizes the CDR-H3 sequence of trastuzumab for HER2 binding and sequence-level developability. A factorized stochastic policy first learns from a binding surrogate trained on experimental measurements. As training progresses, the reward assigns increasing weight to developability and adds a bonus for passing the feasibility criteria.

## Materials

| File | Contents |
| --- | --- |
| [Algorithm 1](ALGORITHM.md) | Training pseudocode, candidate ranking, and independent evaluation |
| [Reward ablation](REWARD_ABLATION.md) | Multiplicative and additive rewards under matched training conditions |
| [Curriculum](CURRICULUM.md) | Corrected Equation (7), stage boundaries, and sensitivity results |
| [Experiments](EXPERIMENTS.md) | HER2 and PD-1 results, ablations, baseline tuning, and public assay references |
| [Training configuration](TRAINING_CONFIG.yaml) | Dataset split, policy settings, reward, curriculum, and evaluation budget |
| [Statistical analysis](STATISTICAL_ANALYSIS.md) | Seed-level intervals and paired comparisons |
| [Bootstrap script](scripts/bootstrap_ci.py) | Command-line analysis of original per-seed measurements |
| [Seed metrics](results/seed_metrics.csv) | CSV schema for the ten independent runs per method |
| [Related work](RELATED_WORK.md) | DualGPT-AB, AbNovo, and AB-Gen |
| [Release checklist](RELEASE_CHECKLIST.md) | Checks on formulas, result labels, source attribution, and statistical input |

## Benchmark and training budget

The reported deep-mutational-scanning benchmark contains 34,049 unique CDR-H3 sequences of length 10, with a 20-amino-acid alphabet and a positive rate of 26.2%. Stable sequence hashing assigns 30% of the sequences to binding-surrogate training, 55% to independent oracle training, and 15% to the test partition. The gradient-boosted oracle evaluates candidates after selection. Mason et al. describe the original trastuzumab screen. Removing sequences with conflicting binding labels gives the 34,049-sequence benchmark reported here. [Original study](https://doi.org/10.1038/s41551-021-00699-9) · [Filtering and counts, §3.3.1.1](https://ora.ox.ac.uk/objects/uuid%3A463acf7a-feee-4f26-8684-47901764334c/files/d8049g594w#page=75)

Each of the ten policy runs uses 80 rounds of 256 sampled sequences, or 20,480 training samples per run. Each round uses four PPO update epochs with clipping parameter 0.2. The entropy coefficient decreases from 0.03 to 0.012, and the feasibility bonus coefficient is 0.6. Each run returns 100 ranked candidates.

## Reported findings

| HER2 metric | CM-MORL |
| --- | ---: |
| Joint success | 95.2 ± 5.5% |
| Developability pass rate | 96.6 ± 4.9% |
| Optimization gap | 0.110 |
| Diversity | 3.27 |

The authors report **82.0 ± 9.0% joint success on PD-1**, the second target, with binding-surrogate AUROC 0.860 and oracle AUROC 0.880. The experiments page gives the study figures and identifies independent PD-1 reference assays. [PD-1 results and sources](EXPERIMENTS.md#her2-and-pd-1-study-results)

The ± values are standard deviations across training seeds. Mean joint success was 68.9% when the curriculum was removed and 90.0% with the controlled additive reward. Removing uncertainty gating gave 97.0% success, compared with 95.2% for the full model (reported *p* = 0.207). [Experimental tables](EXPERIMENTS.md)

## Reproducing the statistics

The distributed CSV defines the input schema. Enter one measured row per method and seed, then run the script from the repository root with NumPy and pandas installed.

```sh
python scripts/bootstrap_ci.py
```

The script reports the sample size, mean, sample standard deviation, and 95% percentile bootstrap interval for each method. With measured, matched runs labeled `CM-MORL` and `Additive`, the same command also estimates their paired difference. [CSV format and paired command](STATISTICAL_ANALYSIS.md)

The released code performs the statistical analysis. Algorithm 1 and the configuration document the training method.

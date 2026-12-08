# Experimental results

## Main HER2 benchmark

The benchmark comprises trastuzumab CDR-H3 variants targeting HER2. Success is the joint binding and developability pass rate among each run's top 100 candidates. DevPass is the developability pass rate. Where shown, ± gives the standard deviation across independent training seeds. All tables present reported aggregate values.

| Method | Success (%) | DevPass (%) | OptGap | Diversity |
|---|---:|---:|---:|---:|
| CM-MORL | 95.2 ± 5.5 | 96.6 ± 4.9 | 0.110 | 3.27 |
| RL-WeightedSum | 85.9 ± 14.0 | 88.8 ± 15.4 | 0.165 | 4.37 |
| CBAS | 85.8 ± 18.7 | 87.0 ± 19.2 | 0.181 | 4.24 |
| Genetic Algorithm | 75.5 ± 6.4 | 78.2 ± 6.9 | 0.256 | 4.28 |
| Simulated Annealing | 24.4 ± 11.0 | 40.6 ± 9.9 | 0.449 | 8.01 |
| RL-BindingOnly | 22.9 ± 5.0 | 22.9 ± 5.0 | 0.096 | 4.32 |

## Ablation study

| Variant | Success (%) | SD | p-value |
|---|---:|---:|---:|
| Full CM-MORL | 95.2 | 5.5 | — |
| Without developability | 25.8 | 4.2 | <0.001 |
| Without curriculum | 68.9 | 15.8 | <0.001 |
| Without entropy regularization | 89.4 | 12.5 | 0.147 |
| Without uncertainty gating | 97.0 | 2.8 | 0.207 |

Mean success was 26.3 percentage points lower without the curriculum than with the full model. The ungated variant had 1.8 percentage points higher mean success (*p* = 0.207). The reported comparison provides insufficient evidence of a gating benefit on this benchmark. The table reproduces the ablation study’s reported *p*-values. [Statistical analysis](STATISTICAL_ANALYSIS.md)

## Tuned weighted-sum comparison

| Method | Success (%) | SD | OptGap |
|---|---:|---:|---:|
| RL-WS, alpha=0.5 | 85.9 | 14.0 | 0.165 |
| Tuned RL-WS | 90.5 | 10.0 | 0.135 |
| CM-MORL | 95.2 | 5.5 | 0.110 |

The fixed-weight baseline with $\alpha=0.5$ is the RL-WeightedSum entry in the main benchmark. The tuned baseline is a supplementary experiment. Its reported mean joint success exceeds the fixed-weight baseline by 4.6 percentage points.

## Reward and curriculum comparisons

| Supplementary comparison | Reported mean joint success |
| --- | --- |
| Multiplicative vs. controlled additive reward | 95.2% vs. 90.0% |
| Maximum developability weight 0.4, 0.6, 0.8 | 88.7%, 95.2%, 96.3% |
| Schedule variants labeled “Stage 2 = 30” and “Stage 2 = 50” | 96.2%, 94.2% |

The reward comparison includes binding pass rate, prediction gap, and diversity. The schedule comparison includes developability pass rate and optimization gap. [Reward ablation](REWARD_ABLATION.md) · [Curriculum sensitivity](CURRICULUM.md#sensitivity-analysis)

## HER2 and PD-1 study results

The authors identify PD-1 as the second antigen. The values below come from the CM-MORL supplementary experiment summary.

| Study metric | HER2 | PD-1 |
| --- | ---: | ---: |
| Binding-surrogate AUROC | 0.900 | 0.860 |
| Independent-oracle AUROC | 0.914 | 0.880 |
| Joint success, mean (%) | 95.2 | 82.0 |
| Joint success, SD (percentage points) | 5.5 | 9.0 |
| Cross-target transfer, as reported (%) | Not tested | 68.0 |

The study summary gives the transfer result as a single percentage. Its direction, event count, and denominator cannot be recovered from that aggregate.

## Public PD-1 reference measurements

Janusz et al. published AbDesign, an independent reference for human PD-1 binding. Table 1 identifies two parental complexes and the number of CDR-H3 point mutants for each. [AbDesign paper, Table 1 and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12520099/) · [Dataset and field descriptions](https://www.naturalantibody.com/ab-design/)

| Antibody in AbDesign | CDR-H3 length | Point mutants | Parental controls | Structure |
| --- | ---: | ---: | ---: | --- |
| Sasanlimab | 10 | 43 | 1 | [PDB 6XKR](https://www.rcsb.org/structure/6XKR) |
| Pembrolizumab | 13 | 51 | 1 | [PDB 5GGS](https://www.rcsb.org/structure/5GGS) |

The panel comprises 94 mutants and two parental controls. The measured label is the mutant’s ELISA absorbance divided by the parental antibody’s absorbance on the same plate. A ratio below 1 indicates weaker binding. A ratio of at least 1 indicates a signal at or above the parental level. These 96 entries describe the published assay panel. The CM-MORL percentages above have the authors’ run summary as their source. [Assay and label definition, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12520099/)

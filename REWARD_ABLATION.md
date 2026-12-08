# Reward formulation and controlled ablation

## Multiplicative reward

Let $\hat f_{\mathrm{bind}}(x)$ be the binding surrogate, $f_{\mathrm{dev}}(x)$ the developability score, and $w_t$ the developability weight in round $t$. With feasibility bonus coefficient $b=0.6$, both reward variants use the same multiplier.

$$
F_t(x)=1+w_t b\,\mathbf{1}[\mathrm{pass}(x)]
$$

The reported multiplicative reward, before any uncertainty gating, is

$$
R_{\mathrm{mul},t}(x)=\hat f_{\mathrm{bind}}(x)\big[(1-w_t)+w_t f_{\mathrm{dev}}(x)\big]F_t(x).
$$

At $w_t=0$ the reward equals the binding score. At $w_t=0.6$, the bracket approaches 0.4 as the developability score approaches zero. Low developability therefore reduces the binding reward while leaving a positive multiplier.

## Additive reward

$$
R_{\mathrm{add},t}(x)=\big[(1-w_t)\hat f_{\mathrm{bind}}(x)+w_t f_{\mathrm{dev}}(x)\big]F_t(x).
$$

The controlled comparison changes how the two scores are combined. Its protocol calls for the same ten seed IDs, matched policy initialization, and the same curriculum, bonus, surrogate, and sampling budget.

| Parameter | Multiplicative | Additive |
|---|---|---|
| Curriculum | Same | Same |
| Final weight | 0.6 | 0.6 |
| Feasibility bonus | 0.6 | 0.6 |
| Policy initialization | Matched | Matched |
| Random seeds | Same 10 seeds | Same 10 seeds |
| Training rounds | 80 | 80 |
| Batch size | 256 | 256 |
| PPO epochs | 4 | 4 |
| PPO clipping | 0.2 | 0.2 |
| Entropy coefficient | 0.03 to 0.012 | 0.03 to 0.012 |
| Surrogate | Same ensemble | Same ensemble |
| Sampling budget | 20,480 | 20,480 |

## Reported HER2 results

| Metric | Multiplicative | Additive |
|---|---:|---:|
| Joint success (%) | 95.2 ± 5.5 | 90.0 ± 9.0 |
| Binding pass (%) | 98.6 | 98.5 |
| DevPass (%) | 96.6 ± 4.9 | 92.0 ± 8.0 |
| Prediction gap | 0.110 | 0.140 |
| Diversity | 3.27 | 3.60 |

Across seeds, reported mean joint success was 5.2 percentage points higher with the multiplicative reward. Binding pass rates differed by 0.1 percentage points. The additive variant had higher reported diversity. These are descriptive comparisons on the HER2 benchmark. A paired interval for the joint-success difference requires both sets of original measurements and confirmation of the seed pairing. [Statistical analysis](STATISTICAL_ANALYSIS.md)

The controlled additive variant and the tuned weighted-sum policy are separate experiments. [Weighted-sum results](EXPERIMENTS.md#tuned-weighted-sum-comparison)

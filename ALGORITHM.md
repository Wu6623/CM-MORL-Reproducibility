# Algorithm 1. CM-MORL training procedure

**Inputs.** A deep-mutational-scanning dataset, a binding-surrogate ensemble specification, a sequence-level developability function, and a set of ten training seeds.

**Outputs.** One trained policy, its top 100 candidates, and independent evaluation metrics for each seed.

```text
 1. Split the sequences once by stable hashing into D_surr (30%),
    D_oracle (55%), and D_test (15%).
 2. Fit the binding ensemble f_hat_bind on D_surr.
 3. Fit a gradient-boosted oracle on D_oracle and reserve it for evaluation.
 4. Define the factorized stochastic policy and its initialization procedure.

 5. For each training seed s:
      Start an independent policy run from its initial state for s.
 6.   For each round t from 1 through 80:
 7.     Set the developability weight w_t:
           0                         for  1 <= t <= 15
           0.6 * (t - 16) / 24       for 16 <= t <= 40
           0.6                       for 41 <= t <= 80
 8.     Sample 256 sequences from the current policy.
 9.     For each sampled sequence x:
10.       Predict binding with f_hat_bind(x).
11.       Compute its developability score f_dev(x).
12.       Estimate the ensemble uncertainty sigma(x).
13.       Set F_t(x) = 1 + w_t * 0.6 * I[pass(x)].
14.       Set R_t(x) = f_hat_bind(x) * ((1 - w_t) + w_t * f_dev(x)) * F_t(x).
15.       For the gated variant, compute g_t(x) = exp(-beta_t * sigma(x)).
16.       Use the training reward for the selected gating condition.
          For the ungated ablation, the training reward is R_t(x).
17.     End loop over sequences.
18.     Compute advantages from training rewards using the policy baseline.
19.     Normalize the advantages within the sampled batch.
20.     For each of four PPO update epochs:
21.       Update the policy with the clipped PPO objective (epsilon = 0.2)
22.       and entropy regularization (coefficient annealed from 0.03 to 0.012).
23.     End loop over PPO epochs.
24.   End loop over training rounds.
25.   Generate candidates from the trained policy.
26.   Rank them by f_hat_bind(x) * f_dev(x), highest score first.
27.   Select the top 100.
28.   Evaluate the selected candidates using the independent oracle.
29. End loop over seeds.
30. Summarize the seed-level metrics.
```

The ensemble and oracle are fitted once before the policy runs. The reported ranking score uses the binding surrogate and developability score. The oracle first enters candidate evaluation at step 28.

## Reading the manuscript notation

- **Step 16, uncertainty gating.** The score $R_t$ denotes the reward before gating. The manuscript specifies the exponential form of $g_t$. Its reported formula alone does not determine how $g_t$ enters the scalar reward used for PPO.
- **Step 18, advantage baseline.** Equation (8) describes a moving average. Table 1 describes a batch mean. The pseudocode denotes their common role by the term “policy baseline.”

[Training configuration](TRAINING_CONFIG.yaml) · [Reward equations](REWARD_ABLATION.md) · [Curriculum schedule](CURRICULUM.md)

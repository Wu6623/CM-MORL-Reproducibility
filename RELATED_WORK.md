# Related work and methodological positioning

## DualGPT-AB

Xie et al., “DualGPT-AB: a dual-stage generative optimization framework for therapeutic antibody design,” *Nature Computational Science* 6, 704–717 (2026). DualGPT-AB conditions a generative transformer on desired properties and uses reinforcement learning to explore antibody sequences. [Article](https://doi.org/10.1038/s43588-026-00976-0)

## AbNovo

Ren, He, and Zhang, “Multi-objective antibody design with constrained preference optimization,” *ICLR* (2025). AbNovo trains an antigen-conditioned design model, optimizes binding, and imposes explicit constraints on other biophysical properties. [Conference paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/101074481b94b857085a38994117511f-Abstract-Conference.html)

## AB-Gen

Xu et al., “AB-Gen: Antibody Library Design with Generative Pre-Trained Transformer and Deep Reinforcement Learning,” *Genomics, Proteomics & Bioinformatics* 21(5), 1043–1053 (2023). AB-Gen uses a pretrained generative transformer as a reinforcement-learning policy for multi-property antibody library design. [Article](https://doi.org/10.1016/j.gpb.2023.03.004)

## CM-MORL

These studies establish prior work on multi-objective antibody design and reinforcement learning. CM-MORL investigates when to introduce the objectives during training. The policy first receives a binding reward derived from experimental measurements, then incorporates sequence-level developability proxies through a scheduled reward weight. The controlled reward ablation evaluates a separate choice, how to combine the two scores at a given weight. [Curriculum](CURRICULUM.md) · [Reward ablation](REWARD_ABLATION.md)

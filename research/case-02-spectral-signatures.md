# Case 2 — Spectral Signatures Optimization

[← README](../README.md) · [Overview](overview.md) · [Methodology](methodology.md)

## Question

Do dimensionality reduction, robust covariance estimation, or a combined robust configuration improve Spectral Signatures detection quality or cost?

## Setup

- Saved activations from run `task4_20261223T143748Z` (seed 42); split: calibration 1000 clean, test 4000 clean + 525 poisoned.
- Five repeated computational runs per configuration on the SAME activation set; no retraining. F1/confusion counts deterministic (std = 0); runtime/memory vary (2 vCPU, OMP threads 2).
- Configurations: Original SS; SS + PCA(64); SS + MinCovDet (support_fraction 0.75, random_state 42); combined RLD-SD pilot.
- Run `benchmark_20261224T051920Z`.

## Results (mean over 5 runs)

| Configuration | Mean F1 | F1 std | Mean runtime | Runtime std |
|---|---|---|---|---|
| Original SS | 0.2316 | 0.0000 | 0.4244 s | 0.0654 s |
| SS + PCA(64) | 0.2316 | 0.0000 | 0.7568 s | 0.4528 s |
| SS + MinCovDet | 0.2237 | 0.0000 | 527.2248 s | 28.3330 s |
| Combined (RLD-SD) | 0.1809 | 0.0027 | 212.8063 s | 46.7324 s |

<p align="center">
  <img src="../assets/plots/case02-optimization-comparison.png" alt="Case 2 optimization comparison" width="850">
</p>

Confusion counts (identical across runs): Original SS / PCA — TP 93, FP 185, TN 3815, FN 432; MinCovDet — TP 85, FP 150, TN 3850, FN 440; RLD-SD last run — TP 78, FP 239, TN 3761, FN 447.

## Observations

- No tested modification improved mean F1 over Original SS; MinCovDet slightly reduced it, RLD-SD reduced it further.
- Robust covariance (MinCovDet) costs ~1240× the runtime of Original SS; the combined configuration ~500×.
- PCA(64) preserves F1 exactly (same top singular direction) while adding overhead in this implementation.
- The five repetitions measure computational variability, NOT training variability: they must not be presented as five independent trainings.

## Limitations

- Ablation on one saved activation set of one model/attack configuration; conclusions are configuration-specific.
- RLD-SD is an experimental combined configuration; its effectiveness is not confirmed and it is not recommended by this study.
- Runtime measured on 2 vCPU CPU-only VM; absolute values are environment-specific.

## Status and artifacts

Experimentally evaluated (negative result: no quality gain, substantial cost). Artifacts: [`benchmark_results.json`](../results/case-02/benchmark_results.json), [`benchmark_table.csv`](../results/case-02/benchmark_table.csv) — see [PROVENANCE](../results/case-02/PROVENANCE.md).

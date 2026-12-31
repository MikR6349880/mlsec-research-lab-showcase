# Case 1 — ML Backdoor Detection

[← README](../README.md) · [Overview](overview.md) · [Methodology](methodology.md)

## Question

Can internal model representations separate poisoned from clean training samples, and how strong is the embedded backdoor under a controlled BadNets scenario?

## Setup

- CIFAR-10, adapted ResNet-18 (512-d activations of the penultimate layer), PyTorch CPU.
- BadNets: 4×4 white square trigger, 10% of class *cat* relabeled to *dog* (525 samples), seed 42, 10 epochs, Adam lr=0.001.
- Confirmation run `task4_case1_confirm_20261228T165551Z` (Kali Linux, 2 vCPU).
- Three-way split: direction 2000 clean + 262 poisoned; calibration 1000 clean; test 2000 clean + 263 poisoned (seed 42). SS/CCSP/KDE share the same test set.

<p align="center">
  <img src="../assets/plots/case01-per-class-accuracy.png" alt="Case 1 per-class clean accuracy" width="850">
</p>

## Backdoor efficacy

| Metric | Value |
|---|---|
| CACC (clean test, 10 000) | 0.8336 |
| ASR (cat + trigger → dog, 1 000) | 0.9500 |
| Clean cat→dog fraction (no trigger) | 0.133 |
| ASR on correctly-clean cat subset (672) | 0.9405 |
| Clean cat accuracy (corrected) | 0.672 |

The paired check confirms the trigger, not class confusion, drives the misclassification. The original 0.04 clean-cat value was an in-place mutation bug; the correction note is preserved in the artifact.

## Detection results (test set)

| Method | TP | FP | TN | FN | Precision | Recall | F1 | FPR | AUC |
|---|---|---|---|---|---|---|---|---|---|
| Spectral Signatures | 45 | 110 | 1890 | 218 | 0.2903 | 0.1711 | 0.2153 | 0.055 | 0.6230 |
| CCSP | 39 | 96 | 1904 | 224 | 0.2889 | 0.1483 | 0.1960 | 0.048 | 0.6206 |
| KDE baseline | 263 | 2000 | 0 | 0 | 0.1162 | 1.0000 | 0.2082 | 1.000 | 0.6016 |

<p align="center">
  <img src="../assets/plots/case01-detection-comparison.png" alt="Case 1 detection comparison" width="850">
</p>

## Observations

- Separation is limited: SS recall 0.1711 at FPR 5.5%; most poisoned samples are missed.
- KDE reaches full recall only by flagging every clean sample (FPR 100%) — not a practical detector in this configuration.
- AUC ≈ 0.60–0.62 for all three methods: weak but non-random ranking signal.
- Thresholds: SS 90.7939 (95th percentile of calibration scores), CCSP 9.7941, KDE −122.5129.

## Limitations

- Single architecture (ResNet-18), single attack family (BadNets), single dataset (CIFAR-10); no generalization claim.
- Direction/calibration sets drawn from the same training pool (in-sample calibration); independent deployment evaluation not performed.
- CCSP and KDE are baselines for comparison, not tuned production detectors.

## Status and artifacts

Experimentally evaluated. Artifacts: [`round8_split.json`](../results/case-01/round8_split.json), [`backdoor_efficacy.json`](../results/case-01/backdoor_efficacy.json) — see [PROVENANCE](../results/case-01/PROVENANCE.md).

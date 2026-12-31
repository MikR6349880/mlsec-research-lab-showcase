# Research Overview

## Problem

Machine learning models inherit trust from their training pipeline. Data poisoning and supply-chain manipulation can embed a backdoor: the model behaves normally on clean inputs but produces attacker-chosen predictions when a trigger is present. Algorithmic detectors alone are insufficient — their quality varies with architecture, trigger type and calibration, and a clean detection result is not proof of absence.

This project studies the problem along five complementary dimensions and integrates them into a conceptual MLSecOps architecture.

## Research areas and status

| # | Area | Core question | Status |
|---|---|---|---|
| 1 | [ML Backdoor Detection](case-01-backdoor-detection.md) | Can internal representations separate poisoned from clean training samples? | Experimentally evaluated (limited separation) |
| 2 | [Spectral Signatures Optimization](case-02-spectral-signatures.md) | Do PCA / robust covariance / combined configurations improve SS? | Experimentally evaluated (no F1 gain; large cost) |
| 3 | [ML Infrastructure Security](case-03-infrastructure-security.md) | Do TLS 1.3 / JWT / replay controls behave as specified in a lab service? | Implemented & tested (laboratory) |
| 4 | [Digital Forensics & Incident Response](case-04-digital-forensics.md) | How to investigate a model-integrity incident with preservable evidence? | Methodology + laboratory reconstruction |
| 5 | [MLSecOps Architecture](case-05-mlsecops-architecture.md) | How to combine offline/online detection, integrity, audit and response? | Conceptual design + local pilot |

## Workflow

1. Controlled poisoning experiment (BadNets on CIFAR-10 / ResNet-18) with recorded efficacy (CACC/ASR).
2. Offline detection on training activations (Spectral Signatures, CCSP, KDE, Activation Clustering) with explicit splits and calibration.
3. Ablation of detector configurations on saved activations (repeated computational runs, not retrainings).
4. Laboratory security service (TLS 1.3 + JWT + replay store) and integrity mechanisms (SHA-256 + RSA-PSS manifests).
5. Forensic methodology: evidence register, Chain of Custody, backdoor/drift/fault differentiation, incident response.
6. Architectural synthesis: three logical planes, physical placement contours, correlation statuses, quarantine that preserves evidence.

## Reading order

- New to the project: [README](../README.md) → this overview → [methodology](methodology.md).
- Detection background: cases 1–2.
- Infrastructure / forensics: cases 3–4.
- Architecture: case 5 → [architecture/system-overview.md](../architecture/system-overview.md).

## Honesty contract

Every numeric claim in this repository is traceable to a bundled artifact in `results/` with a `PROVENANCE.md`. Conceptual components are labelled as such; laboratory limitations are stated next to the results they constrain. See [Implementation Status](../README.md#implementation-status).

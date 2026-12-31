# MLSEC Research Lab

**Backdoor Detection · ML Infrastructure Security · Digital Forensics · MLSecOps**

<p align="center">
  <strong>An experimental research project focused on securing machine learning systems against backdoor attacks.</strong>
</p>

<p align="center">
  <img src="assets/images/project-banner.png" alt="MLSEC Research Lab" width="850">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Domain-ML%20Security-1F6FEB" alt="Domain: ML Security">
  <img src="https://img.shields.io/badge/Research-Backdoor%20Detection-8957E5" alt="Research: Backdoor Detection">
  <img src="https://img.shields.io/badge/Focus-MLSecOps-238636" alt="Focus: MLSecOps">
  <img src="https://img.shields.io/badge/Platform-Linux-FCC624" alt="Platform: Linux">
  <img src="https://img.shields.io/badge/Language-Python-3776AB" alt="Language: Python">
</p>

MLSEC Research Lab is an experimental research project exploring methods for detecting backdoor attacks in machine learning models and designing security mechanisms for ML infrastructure.
The project combines algorithmic detection, model integrity verification, infrastructure security, digital forensics, and MLSecOps architecture into a unified research workflow.

This repository presents selected research results, experimental evidence, architecture diagrams, and technical documentation.
**This is a research portfolio, not a production-ready security platform.** Every result is presented with its experimental configuration and limitations.

Русская версия: [README.ru.md](README.ru.md)

**Project site (GitHub Pages):** https://mikr6349880.github.io/mlsec-research-lab-showcase/

## Contents

- [Research Overview](#research-overview)
- [Research Areas](#research-areas)
- [Architecture](#architecture)
- [Experimental Results](#experimental-results)
- [Implementation Status](#implementation-status)
- [Technology Stack](#technology-stack)
- [Security Mechanisms](#security-mechanisms)
- [Limitations](#limitations)
- [Reproducibility](#reproducibility)
- [Repository Structure](#repository-structure)
- [References](#references)
- [Publications](#publications)
- [Author](#author)

## Research Overview

Machine learning models can be compromised during training through data poisoning and other backdoor attacks.
A backdoored model may behave normally on clean inputs while producing attacker-controlled predictions when a specific trigger is present.

The research investigates several complementary security dimensions:

1. Detection of suspicious training samples using internal model representations.
2. Evaluation and optimization of anomaly detection methods.
3. Protection of ML services through authentication and secure communication.
4. Digital forensic investigation of model integrity incidents.
5. Integration of detection and security controls into an MLSecOps architecture.

The experimental work primarily uses CIFAR-10, ResNet-18, PyTorch, and controlled BadNets poisoning scenarios.
See [research/overview.md](research/overview.md) and [research/methodology.md](research/methodology.md).

## Research Areas

### 01 — ML Backdoor Detection

Investigation of backdoor attacks and anomaly detection methods based on internal neural network representations: BadNets data poisoning, Spectral Signatures, CCSP, KDE-based density scoring, CACC/ASR evaluation.
[Explore the research →](research/case-01-backdoor-detection.md)

### 02 — Spectral Signatures Optimization

Experimental comparison of alternative configurations intended to improve Spectral Signatures: Original SS, SS + PCA(64), SS + MinCovDet, combined experimental configuration (RLD-SD).
[Explore the research →](research/case-02-spectral-signatures.md)

### 03 — ML Infrastructure Security

Laboratory verification of security mechanisms used in ML service infrastructure: TLS 1.3, JWT authentication, signature and claims validation, process-local jti replay prevention, cryptographic integrity concepts.
[Explore the research →](research/case-03-infrastructure-security.md)

### 04 — Digital Forensics & Incident Response

Investigation methodology for ML model integrity incidents: evidence collection and preservation, SHA-256 integrity verification, Git/CI-CD audit trails, Chain of Custody, Incident Response, backdoor vs data drift vs operational faults.
[Explore the research →](research/case-04-digital-forensics.md)

### 05 — MLSecOps Architecture

Design of a layered architecture combining offline model analysis, online monitoring, artifact integrity verification, audit logging, and security event correlation across Data Plane, Online Security Plane, and Control & Analytics Plane.
[Explore the research →](research/case-05-mlsecops-architecture.md)

## Architecture

The proposed architecture separates offline analysis of training data and model representations from online assessment of inference requests, and integrates model artifact verification, security auditing, and incident response.

<p align="center">
  <img src="assets/diagrams/mlsecops-architecture.png" alt="MLSecOps Architecture" width="900">
</p>

**The architecture is conceptual and partially evaluated through a local experimental pilot. It is not a fully deployed production system.**
Editable source: [architecture/architecture.mmd](architecture/architecture.mmd). Details: [architecture/system-overview.md](architecture/system-overview.md).

Auxiliary visuals: [Artifact integrity](assets/diagrams/artifact-integrity.png) · [Confusion matrices, Case 5](assets/plots/case05-confusion-heatmaps.png) · [Per-class accuracy, Case 1](assets/plots/case01-per-class-accuracy.png)

## Experimental Results

The experiments evaluate different detection and security mechanisms under controlled laboratory conditions.
**Case 1 and Case 5 are different experimental configurations (10-epoch vs 5-epoch training, different splits) and must not be interpreted as a before-and-after comparison.**

### Backdoor Detection — Case 1

Configuration: CIFAR-10, ResNet-18, BadNets (4×4 white trigger, 10% of class *cat* relabeled to *dog*), 10 epochs, seed 42; three-way split (direction 2000 clean + 262 poisoned, calibration 1000 clean, test 2000 clean + 263 poisoned).
Backdoor efficacy: **CACC = 0.8336, ASR = 0.9500**.

| Method | Precision | Recall | F1-score | FPR | AUC |
|---|---|---|---|---|---|
| Spectral Signatures | 0.2903 | 0.1711 | 0.2153 | 5.5% | 0.6230 |
| CCSP | 0.2889 | 0.1483 | 0.1960 | 4.8% | 0.6206 |
| KDE baseline | 0.1162 | 1.0000 | 0.2082 | 100% | 0.6016 |

<p align="center">
  <img src="assets/plots/case01-detection-comparison.png" alt="Case 1 detection comparison" width="850">
</p>

**Observation:** the tested detectors demonstrated limited separation between clean and poisoned samples. The KDE baseline achieved full recall at the cost of a 100% false positive rate — it is not a practical detector in this configuration.
Data: [results/case-01/](results/case-01/PROVENANCE.md).

### Spectral Signatures Optimization — Case 2

Five repeated computational runs on **one saved activation set** (no retraining between runs; F1 deterministic, std = 0; runtime varies).

| Configuration | Mean F1 | Mean Runtime |
|---|---|---|
| Original SS | 0.2316 | 0.4244 s |
| SS + PCA(64) | 0.2316 | 0.7568 s |
| SS + MinCovDet | 0.2237 | 527.2248 s |
| Combined pilot (RLD-SD) | 0.1809 | 212.8063 s |

<p align="center">
  <img src="assets/plots/case02-optimization-comparison.png" alt="Case 2 optimization comparison" width="850">
</p>

**Observation:** none of the tested modifications improved mean F1 over Original SS; robust covariance configurations introduced substantial computational overhead. The five repetitions are not five independent model trainings.
Data: [results/case-02/](results/case-02/PROVENANCE.md).

### ML Infrastructure Security — Case 3

| Check | Result |
|---|---|
| JWT validation suite (S1) | 6/6 PASS (valid 200; alg-none / wrong signature / expired / wrong aud / wrong iss → 401) |
| Replay prevention (S3) | first request 200, repeated jti 409 |
| TLS negotiation | TLS 1.3 / TLS_AES_256_GCM_SHA384 |
| Latency | 28.31 ms handshake; 29.08 ± 3.70 ms keep-alive (n=10) |
| S2 / S4 (MitM scenarios) | N/A — require MitM proxy; discussed at specification level |

<p align="center">
  <img src="assets/plots/case03-latency.png" alt="Case 3 latency" width="700">
</p>

Laboratory limitations: self-signed certificate, process-local replay store, no mTLS, mock ML component, Flask/Werkzeug development server, no load testing.
Data: [results/case-03/](results/case-03/PROVENANCE.md).

### MLSecOps Pilot — Case 5

Configuration: 5-epoch BadNets pilot on CIFAR-10/ResNet-18, seed 42; offline SS/AC on training activations of the target class (5000 clean + 525 poisoned).

| Metric | Result |
|---|---|
| Clean Accuracy (CACC) | 80.79% |
| Attack Success Rate (ASR) | 91.90% |
| SS F1-score | 0.3904 |
| SS False Positive Rate | 5.00% |
| AC F1-score (oracle-assisted) | 0.3294 |
| AC False Positive Rate | 31.90% |
| Audit field completeness | 100% |

<p align="center">
  <img src="assets/plots/case05-detection-results.png" alt="Case 5 detection results" width="850">
</p>

Integrity verification: RSA-PSS manifest signature verification **PASSED**; modified model artifact **TAMPER_DETECTED** (SHA-256 mismatch against the signed manifest).

**Observation:** the pilot demonstrated artifact integrity verification and several architecture workflows. Detection quality remained limited. The multi-factor correlation rule assigned CLEAN despite ASR 91.9% because both detectors' F1 fell below 0.5 — a documented rule weakness motivating a preliminary-quarantine rule on known-trigger control sets.
Data: [results/case-05/](results/case-05/PROVENANCE.md).

## Implementation Status

<p align="center">
  <img src="assets/images/status-infographic.png" alt="Implementation status by component" width="900">
</p>

- **Implemented & tested:** TLS 1.3 lab service, JWT validation, process-local jti replay store, RSA-PSS manifest signing/verification, SHA-256 artifact integrity, pilot audit log writer.
- **Experimentally evaluated:** BadNets CACC/ASR, SS/CCSP/KDE detection, SS ablation (PCA/MCD/RLD-SD), oracle-assisted AC, correlation-rule failure analysis, lab latency.
- **Conceptually designed:** 3-plane MLSecOps architecture, Offline Feature Extraction Agent, flow-based Trustworthiness Assessment, Correlation Core status model, WORM audit + RBAC, quarantine/IR workflow.
- **Not implemented / future work:** FastAPI/Celery/MLflow/PostgreSQL deployment, full TA, mTLS, distributed replay store, industrial load testing, additional attack families.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python 3.14 |
| ML Framework | PyTorch 2.16 (CPU) |
| Data Analysis | NumPy 2.5, scikit-learn 1.10 |
| Model / Dataset | ResNet-18 / CIFAR-10 |
| Detection | Spectral Signatures, CCSP, KDE, Activation Clustering |
| Infrastructure Security | TLS 1.3, JWT (HS256) |
| Cryptography | SHA-256, RSA-PSS |
| Environment | Kali Linux (VirtualBox, 2 vCPU, CPU-only) |
| Documentation | Markdown, Mermaid |
| Version Control | Git |

## Security Mechanisms

| Security Layer | Mechanism | Purpose |
|---|---|---|
| Training Data | SS / AC | Identify suspicious training samples |
| Inference | Online monitoring concepts | Assess suspicious model behavior |
| Model Artifacts | SHA-256 | Verify artifact integrity against a trusted reference |
| Artifact Provenance | RSA-PSS | Verify signed manifest authenticity and integrity |
| API Security | TLS 1.3 | Protect communication channels |
| Authentication | JWT | Authenticate and validate service requests |
| Incident Response | Audit and evidence preservation | Support forensic investigation |

Cryptographic integrity verification does not prove that a model is free from backdoors. Similarly, the absence of detected anomalies does not guarantee the absence of compromise.

## Limitations

- CIFAR-10 and a single ResNet-18-based experimental setup were used; the primary poisoning scenario was BadNets.
- Detection quality was limited in several configurations; results do not generalize automatically to other architectures or attack types.
- Activation Clustering in Case 5 used oracle-assisted cluster selection (optimistic upper bound).
- The online monitoring component in the Case 5 pilot was a demonstration proxy (0.139 ms median / 6.758 ms p95 over 200 inputs), not a full Trustworthiness Assessment.
- FastAPI, Celery, MLflow, and PostgreSQL were not deployed in the pilot.
- No production deployment or industrial-scale load testing was performed; parallel Offline/Online impact on a live ML service was not measured.
- The Case 3 replay store is process-local; the certificate is self-signed; mTLS was not tested.
- The Case 4 laboratory reconstruction demonstrates an investigation methodology; it does not prove a real infrastructure compromise or attribute intent to any person.
- The proposed MLSecOps architecture remains conceptual and partially evaluated.

## Reproducibility

- Plots and illustrations in `assets/` are regenerated from the bundled JSON artifacts by [`scripts/make_plots.py`](scripts/make_plots.py) (matplotlib + numpy, no network, no training).
- Each `results/case-*/` directory contains a `PROVENANCE.md` describing the source run, environment, and exclusions.
- Key environments: Kali Linux VM (2 vCPU, CPU-only), Python 3.14.10, PyTorch 2.16.0+cpu, scikit-learn 1.10.0, NumPy 2.5.5, cryptography 51.0.1; seeds fixed (42).
- The original research repository contains the full experimental scripts and technical records. It remains **private**; its URL is intentionally omitted here (access on request).
- Before running any experiment, review its requirements, resource constraints, and configuration.

## Repository Structure

```
mlsec-research-lab-showcase/
├── README.md / README.ru.md
├── assets/
│   ├── images/          banner, BadNets schematic, status infographic
│   ├── diagrams/        rendered Mermaid diagrams
│   └── plots/           experimental plots (regenerable)
├── research/            overview, methodology, five case pages
├── results/             selected JSON/CSV artifacts + PROVENANCE.md per case
├── architecture/        system-overview.md + editable .mmd sources
├── publications/        publication status (honest, nothing published yet)
├── references/          bibliography.md
└── scripts/             make_plots.py
```

## References

The research is informed by academic publications and security frameworks, including:

- Tran et al. — Spectral Signatures in Backdoor Attacks (NeurIPS 2018).
- Chen et al. — Detecting Backdoor Attacks on Deep Neural Networks by Activation Clustering (SafeAI 2019).
- Gao et al. — STRIP: A Defence Against Trojan Attacks on Deep Neural Networks (ACSAC 2019).
- Zhong et al. — Backdoor Attack Detection via Prediction Trustworthiness Assessment (Information Sciences 2024).
- Zhang et al. — Backdoor Attacks and Defenses Targeting Multi-Domain AI Models (ACM Computing Surveys 2024).
- NIST AI RMF 1.0; NIST SP 800-207 (Zero Trust); NIST SP 800-86; NIST SP 800-61 Rev. 3; NIST CSF 2.0.
- MITRE ATLAS v2026.11.

Full list with identifiers: [references/bibliography.md](references/bibliography.md).

## Publications

Research articles and technical publications will be listed here when available. Nothing is published yet.

- Scientific publications: **Planned** (article in preparation stage, not submitted).
- Technical articles: **Planned**.
- Conference presentations: **Planned**.

See [publications/README.md](publications/README.md).

## Author

ML Security Research Project — machine learning security, backdoor detection, model integrity, digital forensics, MLSecOps.

Contact: *[add professional contact or LinkedIn URL]*

---

This repository is an independent research portfolio. Experimental results are presented with their configurations and limitations. No production security guarantees are claimed.

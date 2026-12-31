# Case 4 — Digital Forensics & Incident Response

[← README](../README.md) · [Overview](overview.md) · [Methodology](methodology.md)

## Question

How should a model-integrity incident be investigated so that evidence is preservable, attributable to artifacts (not persons), and sufficient to differentiate a backdoor from data drift or an operational fault?

## Scope and honest framing

Case 4 is a **methodology study with a laboratory reconstruction**. It demonstrates the investigation workflow on controlled artifacts; it does **not** prove a real infrastructure compromise and does **not** attribute intent to any person. Threat modelling references MITRE ATLAS (v2026.11: AML.T0020 Training Data Poisoning, AML.T0018 Manipulate AI Model Artifact) and NIST SP 800-86 / SP 800-61 Rev. 3.

## Evidence register (confirmation run)

SHA-256 of the preserved artifacts (full values in [`evidence_hashes.json`](../results/case-04/evidence_hashes.json)):

| Artifact | SHA-256 (prefix) | Role |
|---|---|---|
| model_poisoned.pth | 24b8d279… | subject model weights |
| activations.npz | ae70bcae… | internal representations used by detectors |
| metrics.json | 9e51912c… | efficacy and detection metrics |
| round8_split.json | ccd29195… | three-way split detection results |

Hashes bind conclusions to exact artifact versions; a hash mismatch proves modification, not maliciousness, and a hash match does not prove the absence of a backdoor.

## Chain of Custody (procedure)

1. Identify and isolate artifacts (weights, activations, manifests, logs, CI/CD records).
2. Compute and register SHA-256 at collection time; record collector, time, source path.
3. Store read-only copies; every access logged; analysis performed on copies.
4. Bind each analytical conclusion to artifact hashes and run IDs.
5. Preserve quarantine artifacts (model, manifests, journals, hashes) for investigation — quarantine never auto-deletes.

## Differentiation: backdoor vs drift vs fault

| Signal | Backdoor | Data drift | Operational fault |
|---|---|---|---|
| Trigger-conditional misclassification | yes (controlled trigger set) | no | no |
| Clean accuracy drop | often small | gradual, class-wide | abrupt, input-independent |
| Activation outliers on poisoned samples | elevated (SS/AC signal) | mild shift | unrelated |
| Artifact hash change vs signed manifest | possible (weight manipulation) | no | no |
| Reproducibility on saved artifacts | yes | yes | yes |

No single signal is decisive; confirmation requires corroborating independent evidence (the `Compromised` status semantics).

## Incident response workflow

Detection signals (offline SS/AC, online anomalies, CI/CD/Registry events) → Correlation Core → preliminary quarantine on known-trigger control evidence → investigation with preserved evidence → WORM audit entry → status decision (`No Indicators Detected` / `Suspicious` / `Quarantined` / `Compromised`).
Workflow visual: [mlsecops-architecture.png](../assets/diagrams/mlsecops-architecture.png) (Incident Response node and evidence-preserving quarantine).

## Laboratory reconstruction

The reconstruction replays the investigation over the confirmation-run artifacts: evidence registration, hash verification, detector re-analysis on saved activations, timeline assembly, and a documented correlation-rule failure (CLEAN despite ASR 91.9% in the Case 5 pilot). It validates the *procedure*, not a real-world incident.

## Status and artifacts

Methodology + laboratory reconstruction. Artifact: [`evidence_hashes.json`](../results/case-04/evidence_hashes.json) — see [PROVENANCE](../results/case-04/PROVENANCE.md). Full narrative tables (timeline, custody log) reside in the source practice report.

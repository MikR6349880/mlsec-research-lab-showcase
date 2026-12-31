# Case 5 — MLSecOps Architecture

[← README](../README.md) · [Overview](overview.md) · [Architecture details](../architecture/system-overview.md)

## Question

How can offline detection, online monitoring, artifact integrity verification, audit and incident response be combined into a coherent MLSecOps architecture — and what does a local pilot actually validate?

## Design (conceptual)

Three logical planes: **Data Plane** (Inference Service, Model Runtime), **Online Security Plane** (Instrumentation Agent, TA/STRIP, PEP), **Control & Analytics Plane** (Dataset Storage & ETL, Training/CI-CD, Model Registry, Offline Feature Extraction Agent, Deep Analysis Engine, Correlation Core, Incident Response, WORM audit).
Physical placement: operational inference contour (local) for planes 1–2; Control & Analytics distributed between local infrastructure (not automatically trusted) and an isolated compute zone. Full description: [system-overview.md](../architecture/system-overview.md).

## Pilot configuration

Run `task4_case5_20261224T151947Z`: 5-epoch BadNets pilot (CIFAR-10/ResNet-18, seed 42, 2 vCPU CPU-only); offline SS/AC on target-class training activations (5000 clean + 525 poisoned); RSA-PSS manifest signing/verification; SHA-256 file-hash comparison; demonstration online proxy; audit journal.

## Pilot results

| Metric | Value |
|---|---|
| CACC | 0.8079 |
| ASR | 0.9190 |
| SS F1 / FPR | 0.3904 / 0.0500 |
| AC F1 / FPR (oracle-assisted) | 0.3294 / 0.3190 |
| RSA-PSS manifest verification | PASSED |
| Tampered artifact (+2 bytes) | TAMPER_DETECTED → Quarantined |
| Audit completeness (Caudit) | 100% |
| Online proxy latency | 0.139 ms median / 6.758 ms p95 (200 inputs) |

<p align="center">
  <img src="../assets/plots/case05-detection-results.png" alt="Case 5 detection results" width="850">
</p>

Integrity mechanisms are two linked but distinct checks: manifest signature with a trusted public key (including key status/authority), and recomputed SHA-256 of the model file compared with the hash inside the signed manifest. Diagram: [artifact-integrity.png](../assets/diagrams/artifact-integrity.png).

## Key finding: correlation-rule weakness

The multi-factor rule `ASR > 0.8 AND (SS_F1 > 0.5 OR AC_F1 > 0.5)` assigned **CLEAN** despite ASR 91.9%, because both detectors' F1 were below 0.5. Within a controlled pilot, exceeding the ASR threshold on a test set with a known trigger is a reasonable independent basis for **preliminary** quarantine (investigation required, not proven compromise). Industrial thresholds must be calibrated on control sets with acceptable false-positive levels and multiple independent checks.

## Audit completeness — exact field set

Caudit = 100% is measured over the pilot journal's mandatory fields: timestamp, model SHA-256, CACC/ASR, offline detector metrics, integrity scenario results, online proxy parameters/latency, correlation status, stage timings (plus model ID, run ID, tampered hash). **Dataset ID lives in the signed manifest, not the journal; an initiator field is not part of the pilot format** and is not claimed.

## Limitations

- AC used oracle-assisted cluster selection (optimistic upper bound).
- Online component was a demonstration proxy, NOT a full Trustworthiness Assessment.
- FastAPI, Celery, MLflow, PostgreSQL were not deployed; transfer of activation packages to an isolated zone was not tested; parallel Offline/Online impact on a live service was not measured.
- 5-epoch configuration: metrics are not comparable with the 10-epoch Case 1 run.

## Status and artifacts

Conceptual architecture partially evaluated by a local pilot. Artifacts: [`results.json`](../results/case-05/results.json), [`pilot_audit_log.json`](../results/case-05/pilot_audit_log.json) — see [PROVENANCE](../results/case-05/PROVENANCE.md).

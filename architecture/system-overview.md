# System Overview — MLSecOps Architecture (conceptual)

Status: **conceptually designed, partially evaluated by a local pilot** (Case 5). Not a deployed production system.
Editable sources: [architecture.mmd](architecture.mmd), [offline-vs-online.mmd](offline-vs-online.mmd), [artifact-integrity.mmd](artifact-integrity.mmd), [incident-response.mmd](incident-response.mmd).
Rendered: [mlsecops-architecture.png](../assets/diagrams/mlsecops-architecture.png).

## Logical planes vs physical placement

Logical planes group components by function; physical contours group them by deployment and trust boundary. They do not coincide.

| Plane | Components | Physical placement |
|---|---|---|
| Data Plane | Inference Service; Model Runtime (loads admitted version) | operational inference contour, local |
| Online Security Plane | Instrumentation Agent (no weight-write rights); TA (feature aggregation + flow-based density estimation); STRIP (additional check of suspicious requests); PEP | operational inference contour, local |
| Control & Analytics Plane | Dataset Storage & ETL; Training Environment & CI/CD; Model Registry & Artifact Storage; Offline Feature Extraction Agent (OFEA); Deep Analysis Engine (SS/AC); Correlation Core; Incident Response; Audit Log & Reporting (WORM, RBAC, retention) | split: local infrastructure (lifecycle, OFEA) + isolated compute zone (DAE, CC, IR, audit) |

Local infrastructure is a **placement contour, not an automatically trusted zone**: Zero Trust (mTLS, RBAC/ABAC) applies inside it as well.

## Data flows

- **A — Offline audit:** OFEA receives a controlled copy of the training set and a verifiable model version locally, extracts activations, binds labels/provenance/hashes into a package; the package goes to the Deep Analysis Engine only if policy allows (for highly sensitive data the DAE stays local). SS/AC results → Correlation Core. Raw training examples never leave the local environment in the base scenario; activations are not anonymous and carry reconstruction risk.
- **B — Online monitoring:** request → Inference Service → prediction + metadata to Instrumentation Agent and prediction-candidate to PEP; Agent forwards features per monitoring policy to TA and suspicious-request inputs to STRIP; STRIP may issue additional model calls; PEP decides before releasing the response in synchronous mode (asynchronous mode supports later reaction only).
- **C — Correlation & response:** CC combines offline/online signals with CI/CD and Registry events; control actions on Registry (status/quarantine/admission) and PEP (block/mark) go through protected, authenticated and authorized APIs; quarantine preserves model, manifests, journals and hashes; Incident Response is a separate investigation procedure feeding the WORM audit.

## Status semantics (Correlation Core)

| Status | Meaning |
|---|---|
| No Indicators Detected | no significant indicators within performed checks; NOT proof of backdoor absence |
| Suspicious | anomalies found; additional analysis required |
| Quarantined | isolated from production pending investigation; artifacts preserved |
| Compromised | confirmed by corroborating independent evidence, never by a single detector |

## Integrity and provenance

Signed manifest carries model SHA-256, Dataset ID, ETL version, training parameters and Training Run ID. Registration verifies signature with a trusted key (key status/authority included; key compromise is a separate threat scenario) and recomputes the file hash against the manifest. Signature/hash match ≠ backdoor-free model.

## What the pilot validated vs what remains conceptual

Validated locally: integrity checks (RSA-PSS + SHA-256), offline SS/AC execution on training activations, audit journal completeness, correlation-rule behaviour (including its documented weakness), proxy latency.
Conceptual: package transfer to an isolated zone, full TA, WORM storage implementation, protected control APIs, production deployment and load behaviour.

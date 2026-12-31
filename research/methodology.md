# Methodology

## Environment

| Item | Value |
|---|---|
| Host | Kali Linux VM (VirtualBox), 2 vCPU, CPU-only, 7.8 GB RAM |
| Python | 3.14.10 |
| PyTorch / torchvision | 2.16.0+cpu / 0.29.2+cpu |
| scikit-learn / NumPy | 1.10.0 / 2.5.5 |
| cryptography | 51.0.1 |
| Web lab (Case 3) | Flask 3.1.3 / Werkzeug dev server, PyJWT 2.15.1, OpenSSL 3.6.5 |
| Seeds | 42 (training, splits, MCD, ablation) |

All experiments ran locally on the VM. No cloud deployment, no GPU, no production traffic.

## Experimental configurations

- **Case 1 (confirmation run, 2026-12-28):** ResNet-18 on CIFAR-10, BadNets 4×4 white trigger, 10% of class *cat* relabeled to *dog* (525 samples), 10 epochs, Adam lr=0.001. Detection uses a three-way split: direction set (2000 clean + 262 poisoned), calibration (1000 clean), test (2000 clean + 263 poisoned), all disjoint; SS/CCSP/KDE evaluated on the same test set.
- **Case 2 (ablation, 2026-12-24):** five repeated computational runs on ONE saved activation set from the 2026-12-23 run (seed 42). No retraining between runs. F1/TP/FP/TN/FN are deterministic (std = 0); only runtime and memory vary. Configurations: Original SS, SS+PCA(64), SS+MinCovDet (support_fraction 0.75), combined RLD-SD.
- **Case 3 (rerun, 2026-12-29):** local TLS 1.3 service with JWT HS256; six validation checks (S1), replay check (S3), latency sampling (1 handshake + 10 keep-alive requests). S2/S4 (MitM scenarios) not executed — require a MitM proxy; discussed at specification level (RFC 9846, which obsoletes RFC 8446).
- **Case 5 (pilot, 2026-12-24):** 5-epoch BadNets pilot; offline SS/AC on target-class training activations (5000 clean + 525 poisoned); AC cluster selected with oracle labels (optimistic upper bound); online component is a statistical-deviation proxy, not a full TA; RSA-PSS manifest signing/verification and SHA-256 file-hash comparison; audit completeness computed over the pilot journal's mandatory field set.

## Measurement rules

- Detection thresholds calibrated on clean calibration samples (95th percentile for SS); FPR reported on the disjoint test set.
- CACC on the full clean test set (10 000); ASR on 1 000 triggered target-class samples; paired trigger check reported separately (clean cat→dog fraction 0.133 vs triggered 0.950; ASR on the correctly-clean subset 0.9405).
- Latency values characterize the laboratory proxy/service only; they are NOT overhead estimates of a full TA or of a production inference path (no with/without comparison was performed).
- Audit completeness (Caudit) is measured against the mandatory fields actually defined by the pilot journal format; fields absent from the format (e.g. initiator) are not claimed.

## Known corrections and exclusions

- An early `cat_clean_accuracy = 0.04` value was an in-place mutation bug (trigger applied to images used for the clean measurement); the corrected value is 0.672, with the note preserved in `results/case-01/backdoor_efficacy.json`.
- A sample `benchmark_results.json` attached to the original assignment contained fabricated values and was NOT used; all published ablation numbers come from the executed run `benchmark_20261224T051920Z`.
- Model weights, activation arrays and raw logs are excluded from this showcase (size and relevance); hashes of the excluded artifacts are preserved in `results/case-04/evidence_hashes.json`.

## Interpretation rules

- Implemented ≠ experimentally evaluated ≠ conceptually designed ≠ not implemented; see the [status infographic](../assets/images/status-infographic.png).
- Absence of detected indicators is not proof of backdoor absence; a signature/hash match is not proof of a backdoor-free model.
- Laboratory forensic reconstruction demonstrates methodology; it does not prove a real compromise or attribute intent.
- Results from different configurations (Case 1 vs Case 5) are never presented as a before/after comparison.

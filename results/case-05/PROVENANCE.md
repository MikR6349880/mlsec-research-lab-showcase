# Provenance — Case 5 artifacts

- `results.json`, `pilot_audit_log.json` — source: `practice-calculations/results/task4_case5_20261224T151947Z/` (pilot 2026-12-24, Kali Linux, 2 vCPU, CPU-only, 5 epochs, seed 42).
- CACC 0.8079 / ASR 0.9190; SS F1 0.3904 / FPR 0.0500; AC (oracle-assisted) F1 0.3294 / FPR 0.3190; RSA-PSS PASSED / TAMPER_DETECTED; Caudit 100%.
- Online component was a demonstration proxy (0.139 ms median / 6.758 ms p95 over 200 inputs), NOT a full Trustworthiness Assessment. FastAPI/Celery/MLflow/PostgreSQL were not deployed.
- `pilot_audit_log.json` mandatory-field set does not include Dataset ID (it lives in the signed manifest) nor an initiator field; see research page for the exact field list.
- Status: conceptual architecture partially evaluated by a local pilot.

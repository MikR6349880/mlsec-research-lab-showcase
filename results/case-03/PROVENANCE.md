# Provenance — Case 3 artifacts

- `results.json` — source: `practice-calculations/results/task4_case3_20261229T071928Z/results.json` (rerun 2026-12-29, Kali Linux; Flask/Werkzeug development server, self-signed certificate, process-local replay store).
- S1: 6/6 JWT checks PASS; S3: replay 200 then 409; TLS 1.3 / TLS_AES_256_GCM_SHA384; latency handshake 28.31 ms, keep-alive mean 29.08 ms (n=10).
- S2/S4: N/A (require MitM proxy); discussed at specification level only.
- Status: implemented and experimentally evaluated in a laboratory setting; not a production deployment.

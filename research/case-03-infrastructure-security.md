# Case 3 — ML Infrastructure Security

[← README](../README.md) · [Overview](overview.md) · [Methodology](methodology.md)

## Question

Do standard transport and authentication controls (TLS 1.3, JWT validation, replay prevention) behave as specified when protecting an ML inference endpoint, in a controlled laboratory service?

## Setup

- Local Flask/Werkzeug development server with a self-signed certificate; PyJWT HS256; process-local jti replay store; mock ML component returning a fixed prediction.
- Rerun `task4_case3_20261229T071928Z` (Kali Linux; OpenSSL 3.6.5).
- Scenarios: S1 JWT validation suite; S3 replay; latency sampling. S2/S4 (MitM-dependent) not executed.

## Results

| Check | Expected | Got | Status |
|---|---|---|---|
| Valid token | 200 | 200 | PASS |
| alg: none | 401 | 401 | PASS |
| Wrong signature | 401 | 401 | PASS |
| Expired token | 401 | 401 | PASS |
| Wrong audience | 401 | 401 | PASS |
| Wrong issuer | 401 | 401 | PASS |
| Replay (same jti twice) | 200 then 409 | 200 then 409 | PASS |

- TLS negotiated: **TLS 1.3 / TLS_AES_256_GCM_SHA384**.
- Latency: first request with handshake **28.31 ms**; keep-alive mean **29.08 ms** (std ≈ 3.70, n=10).
- S2/S4: **N/A (requires MitM proxy)**; AEAD tamper-detection and HTTP plaintext risks discussed at specification level (RFC 9846, obsoleting RFC 8446).

<p align="center">
  <img src="../assets/plots/case03-latency.png" alt="Case 3 latency" width="700">
</p>

## Observations

- All six validation checks and the replay check behave as specified; claim validation (exp/iss/aud) and algorithm pinning reject malformed tokens.
- Latency values characterize this laboratory service only; they are not production overhead estimates.

## Limitations

- Self-signed certificate; no mTLS; process-local replay store (lost on restart, not shared across workers).
- Mock ML component; Flask/Werkzeug development server (not a production WSGI deployment).
- No load testing; no MitM scenarios executed.

## Status and artifacts

Implemented and experimentally evaluated in a laboratory setting. Artifact: [`results.json`](../results/case-03/results.json) — see [PROVENANCE](../results/case-03/PROVENANCE.md).

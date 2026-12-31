# Provenance — Case 1 artifacts

- `round8_split.json` — detection metrics on the three-way split (direction 2000 clean + 262 poisoned; calibration 1000 clean; test 2000 clean + 263 poisoned; seed 42). Source: `practice-calculations/results/task4_case1_confirm_20261228T165551Z/round8_split.json` (run 2026-12-28, Kali Linux, CPU-only).
- `backdoor_efficacy.json` — excerpt of `metrics.json` from the same run: CACC/ASR, per-class accuracy, paired trigger check. The `cat_clean_accuracy` field carries the correction note (original 0.04 was an in-place mutation bug; correct value 0.672).
- Excluded: model weights, activation arrays, raw logs (size / not needed for verification).
- Status: experimentally evaluated. Headline detection numbers in the README come from `round8_split.json`, not from the older 4000-clean split stored inside `metrics.json`.

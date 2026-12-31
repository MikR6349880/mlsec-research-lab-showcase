# Provenance — Case 2 artifacts

- `benchmark_results.json`, `benchmark_table.csv` — source: `practice-calculations/results/benchmark_20261224T051920Z/` (run 2026-12-24, Kali Linux, 2 vCPU).
- Five repeated computational runs on ONE saved activation set (`task4_20261223T143748Z`, seed 42). No retraining between runs. F1/TP/FP/TN/FN are deterministic (std = 0); only runtime/memory vary.
- `RLD_SD` is the combined experimental configuration reported as "Combined pilot" in the README.
- Status: experimentally evaluated (ablation on saved activations, not five independent trainings).

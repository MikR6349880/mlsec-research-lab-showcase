"""Regenerate all showcase plots and illustrations from the bundled experimental JSON files.

Run:  python scripts/make_plots.py
Requires: matplotlib, numpy. No network access, no training, no external data.
Every numeric value is read from results/ (see PROVENANCE.md in each case directory).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PLOTS = ROOT / "assets" / "plots"
IMAGES = ROOT / "assets" / "images"
PLOTS.mkdir(parents=True, exist_ok=True)
IMAGES.mkdir(parents=True, exist_ok=True)

NAVY = "#1B263B"
BLUE = "#1F6FEB"
PURPLE = "#8957E5"
GREEN = "#238636"
RED = "#E5534B"
GREY = "#8B949E"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": NAVY,
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
    "axes.titleweight": "bold",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def bar_panel(ax, labels, values, color, ylabel, title, fmt="{:.4f}", ylim=None):
    bars = ax.bar(labels, values, color=color, width=0.55, zorder=3)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(axis="y", color="#D0D7DE", zorder=0)
    ax.set_axisbelow(True)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height(), fmt.format(v),
                ha="center", va="bottom", fontsize=9, fontweight="bold")
    if ylim:
        ax.set_ylim(*ylim)


# ---------------------------------------------------------------- Case 1
split = load("results/case-01/round8_split.json")
eff = load("results/case-01/backdoor_efficacy.json")
methods = ["classic_SS", "CCSP", "KDE"]
names = [f"{n}\nAUC {split[m]['auc_roc']:.4f}" for n, m in
         zip(["Spectral Signatures", "CCSP", "KDE baseline"], methods)]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
bar_panel(axes[0], names, [split[m]["f1"] for m in methods], BLUE, "F1-score",
          "Detection F1 (test: 2000 clean + 263 poisoned)")
bar_panel(axes[1], names, [100 * split[m]["fpr"] for m in methods], RED, "FPR, %",
          "False positive rate", fmt="{:.1f}%", ylim=(0, 115))
fig.suptitle(f"Case 1 — backdoor detection comparison (CACC {eff['backdoor_efficacy']['CACC']:.4f}, "
             f"ASR {eff['backdoor_efficacy']['ASR']:.4f}; three-way split, seed 42)",
             fontweight="bold", y=1.02)
fig.tight_layout()
fig.savefig(PLOTS / "case01-detection-comparison.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Case 2
bench = load("results/case-02/benchmark_results.json")
agg = bench["aggregate"]
cfgs = ["Original_SS", "SS_PCA", "SS_MCD", "RLD_SD"]
labels = ["Original SS", "SS + PCA(64)", "SS + MinCovDet", "Combined (RLD-SD)"]
f1 = [float(agg[c]["F1_Score"].split(" ± ")[0]) for c in cfgs]
f1std = [float(agg[c]["F1_Score"].split(" ± ")[1]) for c in cfgs]
rt = [float(agg[c]["Time_sec"].split(" ± ")[0]) for c in cfgs]
rtstd = [float(agg[c]["Time_sec"].split(" ± ")[1]) for c in cfgs]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
axes[0].bar(labels, f1, yerr=f1std, color=BLUE, width=0.55, capsize=4, zorder=3)
axes[0].set_ylabel("Mean F1 (5 runs)")
axes[0].set_title("Detection quality")
axes[0].grid(axis="y", color="#D0D7DE", zorder=0)
axes[0].set_axisbelow(True)
axes[0].tick_params(axis="x", rotation=15)
for i, v in enumerate(f1):
    axes[0].text(i, v + 0.004, f"{v:.4f}", ha="center", fontsize=9, fontweight="bold")
axes[1].bar(labels, rt, yerr=rtstd, color=PURPLE, width=0.55, capsize=4, zorder=3)
axes[1].set_yscale("log")
axes[1].set_ylabel("Mean runtime, s (log scale)")
axes[1].set_title("Computational cost")
axes[1].grid(axis="y", color="#D0D7DE", zorder=0)
axes[1].set_axisbelow(True)
axes[1].tick_params(axis="x", rotation=15)
for i, v in enumerate(rt):
    axes[1].text(i, v * 1.15, f"{v:.2f}", ha="center", fontsize=9, fontweight="bold")
fig.suptitle("Case 2 — SS optimization ablation: 5 repeated runs on ONE saved activation set "
             "(F1 deterministic, std 0; runtime varies)", fontweight="bold", y=1.02)
fig.tight_layout()
fig.savefig(PLOTS / "case02-optimization-comparison.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Case 3
c3 = load("results/case-03/results.json")
lat = c3["latency_ms"]
hand = float(lat["handshake"][0])
keep = np.array(lat["keepalive"])
fig, ax = plt.subplots(figsize=(7.5, 4.2))
bars = ax.bar(["First request\n(TLS handshake)", "Keep-alive requests\n(mean, n=10)"],
              [hand, keep.mean()], yerr=[0, keep.std(ddof=1)], color=[BLUE, GREEN],
              width=0.5, capsize=5, zorder=3)
for b, v in zip(bars, [hand, keep.mean()]):
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.2, f"{v:.2f} ms",
            ha="center", fontsize=10, fontweight="bold")
ax.set_ylabel("Latency, ms")
ax.set_title("Case 3 — laboratory latency (Flask/Werkzeug dev server, self-signed cert)")
ax.grid(axis="y", color="#D0D7DE", zorder=0)
ax.set_axisbelow(True)
ax.set_ylim(0, 45)
ax.text(0.02, 0.97,
        f"TLS: {c3['tls_negotiated']['version']} / {c3['tls_negotiated']['cipher']}\n"
        f"JWT checks S1: 6/6 PASS   |   replay S3: 200 → 409\n"
        f"S2/S4: N/A (require MitM proxy)",
        transform=ax.transAxes, fontsize=8.5, va="top", color=NAVY,
        bbox=dict(boxstyle="round", fc="#F6F8FA", ec="#D0D7DE"))
fig.tight_layout()
fig.savefig(PLOTS / "case03-latency.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Case 5
c5 = load("results/case-05/results.json")
ss, ac = c5["metrics"]["SS"], c5["metrics"]["AC"]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
bar_panel(axes[0], ["CACC", "ASR"], [100 * c5["cacc"], 100 * c5["asr"]], [GREEN, RED],
          "Percent, %", "Backdoor efficacy (5-epoch pilot)", fmt="{:.2f}%", ylim=(0, 110))
x = np.arange(2)
w = 0.35
axes[1].bar(x - w / 2, [ss["F1"], ac["F1"]], w, label="F1", color=BLUE, zorder=3)
axes[1].bar(x + w / 2, [ss["FPR"], ac["FPR"]], w, label="FPR", color=RED, zorder=3)
axes[1].set_xticks(x, ["Spectral Signatures", "Activation Clustering\n(oracle-assisted)"])
axes[1].set_ylabel("Score")
axes[1].set_title("Offline detection quality")
axes[1].legend()
axes[1].grid(axis="y", color="#D0D7DE", zorder=0)
axes[1].set_axisbelow(True)
for xi, m in zip(x, [ss, ac]):
    axes[1].text(xi - w / 2, m["F1"] + 0.01, f"{m['F1']:.4f}", ha="center", fontsize=9, fontweight="bold")
    axes[1].text(xi + w / 2, m["FPR"] + 0.01, f"{m['FPR']:.4f}", ha="center", fontsize=9, fontweight="bold")
fig.suptitle("Case 5 — MLSecOps pilot (different configuration from Case 1; not a before/after comparison)",
             fontweight="bold", y=1.02)
fig.tight_layout()
fig.savefig(PLOTS / "case05-detection-results.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Banner (dark density plot from real scores)
from scipy.stats import gaussian_kde

sc = load("results/case-05/ss_scores.json")
scores = np.array(sc["scores"])
labels = np.array(sc["labels"])
thr = sc["threshold"]
clean_s, pois_s = scores[labels == 0], scores[labels == 1]
xs = np.linspace(0, float(scores.max()) * 1.02, 500)
kde_c, kde_p = gaussian_kde(clean_s), gaussian_kde(pois_s)
fig = plt.figure(figsize=(16, 4.2), dpi=100, facecolor="#0D1117")
fig.text(0.045, 0.93, "MLSEC Research Lab", fontsize=17, fontweight="bold", color="#F0F6FC")
fig.text(0.045, 0.845, "Spectral Signatures score separation — Case 5 pilot (training activations, 5000 clean + 525 poisoned)",
         fontsize=10.5, color="#9BB4D0")
ax = fig.add_axes([0.045, 0.10, 0.91, 0.66])
ax.set_facecolor("#0D1117")
for s in ax.spines.values():
    s.set_color("#30363D")
ax.tick_params(colors="#9DA7B3")
ax.grid(color="#30363D", alpha=0.5, zorder=0)
ax.set_axisbelow(True)
ax.plot(xs, kde_c(xs), color="#58A6FF", lw=2, label="clean (n=5000)", zorder=3)
ax.fill_between(xs, kde_c(xs), color="#58A6FF", alpha=0.18, zorder=2)
ax.plot(xs, kde_p(xs), color="#F85149", lw=2, label="poisoned (n=525)", zorder=3)
ax.fill_between(xs, kde_p(xs), color="#F85149", alpha=0.18, zorder=2)
ax.axvline(thr, color="#D29922", ls="--", lw=1.6, zorder=4,
           label=f"threshold {thr:.3f} (95th pct of clean)")
ax.set_xlabel("SS outlier score", color="#9DA7B3")
ax.set_ylabel("density", color="#9DA7B3")
ax.set_xlim(0, float(scores.max()) * 1.02)
leg = ax.legend(loc="upper right", facecolor="#161B22", edgecolor="#30363D", labelcolor="#E6EDF3", fontsize=9)
fig.savefig(IMAGES / "project-banner.png", dpi=100, facecolor="#0D1117")
plt.close(fig)

# ---------------------------------------------------------------- Case 1 per-class clean accuracy
classes = ["airplane", "automobile", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck"]
pca = eff["per_class_accuracy"]
colors = [RED if c == "cat" else BLUE for c in classes]
fig, ax = plt.subplots(figsize=(11, 4.2))
bars = ax.bar(classes, pca, color=colors, width=0.6, zorder=3)
ax.set_ylabel("Clean accuracy")
ax.set_ylim(0, 1.05)
ax.set_title("Case 1 — clean per-class accuracy after BadNets poisoning (source class: cat)")
ax.grid(axis="y", color="#D0D7DE", zorder=0)
ax.set_axisbelow(True)
ax.tick_params(axis="x", rotation=20)
for b, v in zip(bars, pca):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.02, f"{v:.3f}", ha="center", fontsize=8.5, fontweight="bold")
ax.text(0.99, 0.97, "triggered cats → dog: ASR 0.9500\nclean cat→dog fraction: 0.133",
        transform=ax.transAxes, ha="right", va="top", fontsize=9, color=NAVY,
        bbox=dict(boxstyle="round", fc="#F6F8FA", ec="#D0D7DE"))
fig.tight_layout()
fig.savefig(PLOTS / "case01-per-class-accuracy.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Case 5 confusion heatmaps
fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
for ax, m, name in zip(axes, [ss, ac], ["Spectral Signatures", "Activation Clustering (oracle-assisted)"]):
    mat = np.array([[m["TN"], m["FP"]], [m["FN"], m["TP"]]])
    ax.imshow(mat, cmap="Blues", vmin=0, vmax=mat.max())
    ax.set_xticks([0, 1], ["clean", "poisoned"])
    ax.set_yticks([0, 1], ["clean", "poisoned"])
    ax.set_xlabel("True label")
    ax.set_ylabel("Predicted")
    ax.set_title(f"{name}\nF1 {m['F1']:.4f} · FPR {m['FPR']:.4f}")
    for i in range(2):
        for j in range(2):
            ax.text(j, i, str(mat[i, j]), ha="center", va="center", fontsize=12, fontweight="bold",
                    color="white" if mat[i, j] > mat.max() * 0.55 else NAVY)
fig.suptitle("Case 5 — confusion matrices on training activations (5000 clean + 525 poisoned)",
             fontweight="bold", y=1.02)
fig.tight_layout()
fig.savefig(PLOTS / "case05-confusion-heatmaps.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Status infographic
cols = [
    ("Implemented & tested", GREEN, [
        "TLS 1.3 lab service",
        "JWT validation (6/6 checks)",
        "jti replay store (process-local)",
        "RSA-PSS manifest signing/verify",
        "SHA-256 artifact integrity",
        "Audit log writer (pilot)",
    ]),
    ("Experimentally evaluated", BLUE, [
        "BadNets CACC / ASR",
        "SS / CCSP / KDE detection",
        "SS ablation: PCA, MCD, RLD-SD",
        "AC (oracle-assisted)",
        "Correlation-rule failure analysis",
        "Lab latency measurements",
    ]),
    ("Conceptually designed", PURPLE, [
        "3-plane MLSecOps architecture",
        "Offline Feature Extraction Agent",
        "Flow-based Trustworthiness Assessment",
        "Correlation Core status model",
        "WORM audit + RBAC design",
        "Quarantine / IR workflow",
    ]),
    ("Not implemented / future work", GREY, [
        "FastAPI / Celery / MLflow / PostgreSQL",
        "Full TA implementation",
        "mTLS, distributed replay store",
        "Industrial load testing",
        "Additional attack families",
        "Production deployment",
    ]),
]
import textwrap
fig, ax = plt.subplots(figsize=(16, 5.6))
ax.set_xlim(0, 16)
ax.set_ylim(0, 5.6)
ax.axis("off")
for i, (title, color, items) in enumerate(cols):
    x0 = 0.25 + i * 3.95
    ax.add_patch(plt.Rectangle((x0, 0.3), 3.7, 4.8, fc="#F6F8FA", ec=color, lw=1.6))
    ax.add_patch(plt.Rectangle((x0, 4.55), 3.7, 0.55, fc=color, ec="none"))
    ax.text(x0 + 1.85, 4.82, title, ha="center", va="center", fontsize=10,
            fontweight="bold", color="white")
    y = 4.2
    for item in items:
        for line in textwrap.wrap(item, 36):
            ax.text(x0 + 0.15, y, "• " + line, fontsize=8.6, va="center", color=NAVY)
            y -= 0.30
        y -= 0.22
ax.text(8, 5.35, "What this project actually claims — implementation status by component",
        ha="center", fontsize=13, fontweight="bold", color=NAVY)
fig.savefig(IMAGES / "status-infographic.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("plots and illustrations generated:")
for p in sorted(PLOTS.glob("*.png")) + sorted(IMAGES.glob("*.png")):
    print("  ", p.relative_to(ROOT))

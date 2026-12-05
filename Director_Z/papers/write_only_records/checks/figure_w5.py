"""Balanced launch and zero potential. Render the W5 manuscript figure."""
from argparse import ArgumentParser
from datetime import datetime
import os
import time
from pathlib import Path
from math import comb
from itertools import product
from collections import Counter
import matplotlib.pyplot as plt
import numpy as np

args = ArgumentParser(description=__doc__)
args.add_argument("output_directory", type=Path, help="New directory for the two renders")
dest = args.parse_args().output_directory
dest.mkdir(parents=True, exist_ok=False)
# Preserve the deposited PDF's local creation-time metadata for hash comparison.
if hasattr(time, "tzset"):
    os.environ["TZ"] = "MST7"
    time.tzset()
created = datetime(2026, 12, 5, 12, 29, 41)
plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.facecolor": "white"})
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4), layout="constrained")
blue, orange = "#165d88", "#a34417"
sites = np.arange(-5, 6, 2)
mass = np.array([comb(5, k) / 32 for k in range(6)])
amplitudes, counts = Counter(), Counter()
for word in product((1, -1), repeat=5):
    x, rail, tag, sign = 0, 1, 0, 1
    for tick, step in enumerate(word, 1):
        sign *= -1 if step == rail == -1 else 1
        x += step
        rail = step
        if step == -1 and (tick <= 2 or (tick == 3 and x != -1)):
            tag ^= 1 << (tick-1)
    key = (x, rail, tag)
    amplitudes[key] += sign
    counts[key] += 1
quantum = [sum(a*a for (x, _, _), a in amplitudes.items() if x == site)/32 for site in sites]
assert np.array_equal(quantum, mass)
def excess(site, mask):
    key = (site, site, mask)
    return (amplitudes[key]**2 - counts[key])/32
ax = axes[0]
ax.bar(sites, quantum, width=.94, color=blue, label="Quantum")
ax.scatter(sites, mass, s=65, marker="_", linewidth=2, color="black", label="Classical", zorder=3)
ax.set(xlabel="Final site", ylabel="Probability per launch", xticks=sites, ylim=(0,.42))
ax.set_title("A   Position alone", loc="left", fontweight="bold")
ax.legend(frameon=False, loc="upper left", fontsize=8)

ax = axes[1]
ax.axhline(0, linewidth=.8, color="#555555")
for offset, mask, label, color in [(-.18, 1, "Mask 1 (LR)", blue),
                                   (.18, 2, "Mask 2 (RL)", orange)]:
    values = [excess(x, mask) for x in (-1, 1)]
    ax.bar(np.arange(2)+offset, values, width=.32, color=color, label=label)
ax.set(xticks=[0,1], xticklabels=["(−1, left)", "(+1, right)"],
       xlabel="Final (site, rail)", ylabel="Quantum − classical joint probability",
       yticks=[-1/16,0,1/16], yticklabels=["−1/16","0","+1/16"], ylim=(-.087,.107))
ax.set_title("B   Memory resolved", loc="left", fontweight="bold")
ax.legend(frameon=False, ncol=2, loc="upper center", fontsize=7.5,
          columnspacing=.9, handlelength=1)
for ext in ("pdf","png"):
    metadata = {"Creator":"OpenAI Codex"}
    if ext == "pdf":
        metadata["CreationDate"] = created
    fig.savefig(dest / ("w5_readout." + ext), dpi=170, metadata=metadata)

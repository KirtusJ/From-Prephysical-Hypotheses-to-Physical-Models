"""Five steps, balanced localized launch and a single-site phase sweep. Render the W5 manuscript figure."""
from pathlib import Path
from math import comb
from itertools import product
from collections import Counter
import matplotlib.pyplot as plt
import numpy as np

dest = Path(__file__).resolve().parent
plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.facecolor": "white"})
fig, axes = plt.subplots(1, 2, figsize=(16.9/2.54, 3.3), layout="constrained")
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
ax = axes[0]
ax.bar(sites, quantum, width=.94, color=blue, label="Quantum")
ax.scatter(sites, mass, s=65, marker="_", linewidth=2, color="black", label="Classical", zorder=3)
ax.set(xlabel="Final site", ylabel="Probability per launch", xticks=sites, ylim=(0,.42))
ax.set_title("A   Position alone", loc="left", fontweight="bold")
ax.legend(frameon=False, loc="upper left", fontsize=8)


# Sum the 32 signed paths directly for each recording rule. The phase
# counts departures from +1; the rail and record are projected at tick 5.
phi = np.linspace(0, 2*np.pi, 513)
def sweep(rule):
    cells = {}
    paths = Counter()
    for word in product((1, -1), repeat=5):
        x, rail, tag, sign, visits = 0, 1, 0, 1, 0
        for tick, step in enumerate(word, 1):
            visits += x == 1
            if rule == "parity":
                tag ^= 1 << (x+4)
            sign *= -1 if step == rail == -1 else 1
            x, rail = x + step, step
            if rule == "W5" and step == -1 and (tick <= 2 or (tick == 3 and x != -1)):
                tag ^= 1 << (tick-1)
        key = x, rail, tag
        cells[key] = cells.get(key, 0) + sign*np.exp(-1j*phi*visits)
        paths[key] += 1
    position = np.zeros((6, len(phi)))
    joint_tv = np.zeros(len(phi))
    for key, amplitude in cells.items():
        probability = abs(amplitude)**2/32
        position[(key[0]+5)//2] += probability
        joint_tv += abs(probability-paths[key]/32)/2
    return np.sum(abs(position-mass[:, None]), axis=0)/2, joint_tv

bare, _ = sweep("unrecorded")
parity, _ = sweep("parity")
w5, joint = sweep("W5")
# Independent rail recurrence with z=exp(-i phi) gives the site excesses
# in units of 1/32, in increasing site order:
# 0, 6-6c, -4-2c, -6, 4+8c, 0, with c=cos(phi).
# Total variation is the sum of the positive excesses.
c = np.cos(phi)
bare_theory = (6 - 6*c + np.maximum(4 + 8*c, 0)) / 32
np.testing.assert_allclose(bare, bare_theory, atol=1e-14, rtol=0)
for result, theory in ((parity, np.sin(phi)**2/8), (w5, 0), (joint, abs(np.cos(phi))/8)):
    np.testing.assert_allclose(result, theory, atol=1e-14, rtol=0)

# The deposited CSV uses the same five arrays passed to the plotting calls.
np.savetxt(dest / "w5_phase_sweep.csv",
           np.column_stack((phi/np.pi, bare, parity, w5, joint)),
           delimiter=",", fmt="%.17g", comments="",
           header="phase_over_pi,unrecorded_position_tv,site_parity_position_tv,w5_position_tv,w5_joint_tv")

ax = axes[1]
for values, label, style, color in (
    (bare, "Unrecorded position", "-", "#242424"),
    (parity, "Site-parity position", "--", orange),
    (w5, "W5 position", "-.", "#555555"),
    (joint, "W5 joint readout", ":", blue),
):
    ax.plot(phi/np.pi, values, linestyle=style, color=color, linewidth=1.6, label=label)
ax.set(xlabel=r"Phase at site +1, $\varphi/\pi$", ylabel="Total variation distance",
       xticks=[0,.5,1,1.5,2], xlim=(-.025,2.025), ylim=(-.018,.41),
       yticks=[0,.125,.25,.375], yticklabels=["0","1/8","1/4","3/8"])
ax.set_title("B   Static phase sweep", loc="left", fontweight="bold")
ax.legend(frameon=False, fontsize=7.2, loc="upper center", bbox_to_anchor=(.5,-.22),
          ncol=2, columnspacing=.9, handlelength=2)
fig.savefig(dest / "w5_readout.pdf", metadata={"Creator":"G5", "CreationDate":None})
fig.savefig(dest / "w5_readout.png", dpi=200, metadata={"Creator":"G5"})

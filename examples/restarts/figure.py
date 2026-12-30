"""Draw figure 1 from results.json (run climb.py first)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.style.use(Path(__file__).resolve().parents[2] / "assets" / "plain.mplstyle")
R = {(r["setting"], r["function"]): r for r in json.load(open("results.json"))}
names = ["Rastrigin", "Schwefel", "Ackley"]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
for setting, label, marker, face, dx in [("small step", "step 0.5 %", "^", "white", -0.18), ("main", "step 2 % (main test)", "o", "black", 0), ("large step", "step 10 %", "s", "#999999", 0.18)]:
    ax.plot([i + dx for i in range(3)], [100*R[setting, n]["share"] for n in names], linestyle="none", marker=marker, markersize=9, color="black", markerfacecolor=face, label=label)
for y, ls, text in [(65, "--", "needed: 65 %"), (50, ":", "no difference: 50 %")]:
    ax.axhline(y, color="black", linewidth=0.8, linestyle=ls, marker="")
    ax.text(2.42, y + 1.5, text, fontsize=9, ha="left")
ax.set_xticks(range(3), names); ax.set_xlim(-0.4, 3.25); ax.set_ylim(0, 100)
ax.set_ylabel("comparisons won by\nshort climbs (%)")
ax.legend(loc="lower left", ncol=3)
fig.savefig("figure1.png")

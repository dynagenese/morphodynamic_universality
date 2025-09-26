#!/usr/bin/env python3
# viz_alpha.py – quick visual check of distances & z‑scores

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("key_constants_scaling_enriched.csv")

# Scatter : distance vs. z‑score (log‑scale for z)
plt.figure(figsize=(8,5))
plt.scatter(df["distance_to_alpha"], df["z_score"], c="steelblue", s=60, alpha=0.7)
plt.yscale("log")
plt.xlabel("Distance to α_dyn")
plt.ylabel("z‑score (log scale)")
plt.title("Proximity of constants to α_dyn")
plt.grid(True, which="both", ls="--", lw=0.5, alpha=0.6)
plt.tight_layout()
plt.savefig("distance_vs_zscore.png", dpi=300)
plt.show()
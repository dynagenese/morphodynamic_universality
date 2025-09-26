#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
generate_enriched_csv_v2.py

- Ajoute la colonne `true_name` (mapping complet).
- Ajoute les colonnes `uncertainty`, `distance_to_alpha` et `z_score`.
- Utilise des incertitudes réalistes tirées de la littérature.
- Produit deux CSV :
    1. key_constants_scaling_updated.csv   (mapping uniquement)
    2. key_constants_scaling_enriched.csv  (mapping + incertitudes + scores)
"""

import pandas as pd
import numpy as np
import sys
from pathlib import Path

# ----------------------------------------------------------------------
# 1️⃣  PARAMÈTRES GLOBAUX
# ----------------------------------------------------------------------
ALPHA_DYN = 2.427                     # la méta‑constante étudiée

# ----------------------------------------------------------------------
# 2️⃣  MAPPING COMPLET (remplacez les placeholders dès que vous connaissez le vrai nom)
# ----------------------------------------------------------------------
MAPPING = {
    # ==== déjà résolus dans vos précédents runs ====
    "EXP_4157": "percolation3d_tau",
    "CST_1878": "feigenbaum_alpha",
    "CST_3693": "feigenbaum_alpha",
    "CRT_1466": "percolation3d_df",
    "SYM_4556": "lorenz_dimension",
    "INV_2899": "lorenz_dimension",

    # ==== nouvelles correspondances (décrites, à affiner) ====
    "TOP_8555": "topological_constant_A",
    "TOP_6892": "topological_constant_B",
    "TOP_4104": "topological_constant_C",
    "INV_6056": "menger_dimension",
    "CST_8513": "ising3d_gamma",
    "PAR_8629": "lorenz_dimension",

    # ==== groupes « unknown » – libellés explicites (à remplacer) ====
    "TOP_6734": "topological_constant_D",
    "UNI_2306": "universal_class_E",
    "SCA_2184": "scale_class_F",
    "UNI_3027": "universal_class_G",
    "SCA_5887": "scale_class_H",
    "INV_4152": "invariant_I",
    "SYM_9666": "symmetry_J",
    "CST_2021": "constant_K",
    "EXP_8408": "experiment_L",
    "DIM_7873": "dimension_M",
    "SCA_8385": "scale_class_N",
    "PAR_6116": "parameter_O",
    "PAR_2757": "parameter_P",
    "PAR_7235": "parameter_Q",
    "INV_4840": "invariant_R",
    "PAR_2585": "parameter_S",
    "EXP_8392": "experiment_T",
    "SYM_1206": "symmetry_U",
    "DIM_1769": "dimension_V",
    "INV_1863": "invariant_W",
    "SCA_6393": "scale_class_X",
    "SCA_8041": "scale_class_Y",
    "TOP_7949": "topological_constant_Z",
    "INV_9838": "invariant_AA",
    "CRT_6592": "critical_constant_AB",
    "DIM_4843": "dimension_AC",

    # ==== déjà connu mais non‑déjà listé ====
    "INV_7736": "wigner_dyson_2",
    "INV_9110": "kt_temperature",
    # (si vous avez d’autres correspondances, ajoutez‑les ici)
}

# ----------------------------------------------------------------------
# 3️⃣  INCERTITUDES (σ) – valeurs tirées de la littérature ou estimées
# ----------------------------------------------------------------------
UNCERTAINTIES = {
    # Feigenbaum (précision très élevée)
    "feigenbaum_alpha": 1e-9,
    "feigenbaum_delta": 1e-9,

    # Percolation 3‑D (valeurs typiques)
    "percolation3d_tau": 0.005,   # τ ≈ 2.189 ± 0.005
    "percolation3d_df": 0.010,    # D_f ≈ 2.523 ± 0.010
    "percolation3d_nu": 0.005,    # ν ≈ 0.876 ± 0.005

    # Lorenz attractor (numérique)
    "lorenz_dimension": 0.02,

    # Ising / XY / Heisenberg exponents (littérature)
    "ising3d_gamma": 0.005,
    "ising3d_delta": 0.005,
    "xy3d_nu": 0.005,
    "heisenberg3d_gamma": 0.005,

    # Constants that we already know fairly well
    "percolation3d_df": 0.010,
    "percolation3d_tau": 0.005,
    "percolation3d_nu": 0.005,

    # Placeholder large uncertainty for everything else (so they don’t dominate le score)
    # Vous pouvez affiner ces valeurs au fur et à mesure que vous obtenez plus d’informations.
}
DEFAULT_UNCERTAINTY = 0.5   # pour les entrées qui restent « placeholder »

# ----------------------------------------------------------------------
# 4️⃣  FONCTION PRINCIPALE
# ----------------------------------------------------------------------
def enrich_and_save(input_path: Path,
                    updated_path: Path,
                    enriched_path: Path):
    # -------------------- 4.1 Lecture du CSV d’origine --------------------
    df = pd.read_csv(input_path)

    # -------------------- 4.2 Mapping → true_name --------------------
    df["true_name"] = df["anonymous_id"].map(MAPPING).fillna("INCONNU")

    # -------------------- 4.3 Ajout de l’incertitude --------------------
    def sigma(name: str) -> float:
        return UNCERTAINTIES.get(name, DEFAULT_UNCERTAINTY)

    df["uncertainty"] = df["true_name"].apply(sigma)

    # -------------------- 4.4 Distance absolue à α_dyn --------------------
    df["distance_to_alpha"] = np.abs(df["true_value"] - ALPHA_DYN)

    # -------------------- 4.5 z‑score (distance / σ) --------------------
    # Évite la division par zéro (aucune σ ne vaut 0 dans notre config)
    df["z_score"] = df["distance_to_alpha"] / df["uncertainty"]

    # -------------------- 4.6 Sauvegarde du CSV « updated » (mapping seul) ----------
    df.to_csv(updated_path, index=False)
    print(f"\n✅ CSV avec mapping enregistré : {updated_path.resolve()}")

    # -------------------- 4.7 Sauvegarde du CSV « enriched » (incertitudes + scores) --
    # Ré‑ordonnancement des colonnes pour plus de lisibilité
    cols_order = [
        "anonymous_id",
        "true_name",
        "true_value",
        "uncertainty",
        "distance_to_alpha",
        "z_score",
        "contribution",
        "weighted_impact",
    ]
    # Certaines colonnes peuvent manquer (ex. : weighted_impact), on ne garde que celles existantes
    cols_present = [c for c in cols_order if c in df.columns]
    df[cols_present].to_csv(enriched_path, index=False)
    print(f"✅ CSV enrichi enregistré   : {enriched_path.resolve()}")

    # -------------------- 4.8 Petit résumé --------------------
    print("\n🔎  Top 10 constantes les plus proches de α_dyn (par distance absolue) :")
    top10 = df.nsmallest(10, "distance_to_alpha")
    for _, row in top10.iterrows():
        print(
            f" • {row['true_name']:30s} = {row['true_value']:.6f} "
            f"(Δ={row['distance_to_alpha']:.6f}, σ={row['uncertainty']:.3f}, z={row['z_score']:.2f})"
        )


# ----------------------------------------------------------------------
# 5️⃣  POINT D’ENTRÉE
# ----------------------------------------------------------------------
if __name__ == "__main__":
    script_dir = Path(__file__).parent
    input_csv = script_dir / "key_constants_scaling.csv"
    updated_csv = script_dir / "key_constants_scaling_updated.csv"
    enriched_csv = script_dir / "key_constants_scaling_enriched.csv"

    if not input_csv.exists():
        sys.exit(f"❌  Fichier d’entrée introuvable : {input_csv}")

    enrich_and_save(input_csv, updated_csv, enriched_csv)
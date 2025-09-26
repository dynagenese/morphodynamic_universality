#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from code.correction_immediate import conclusion_revisee   # votre script de conclusion
from simulations.chaos import validate_logistic
from simulations.percolation import validate_percolation

if __name__ == "__main__":
    # 1️⃣  Re‑analyse et mise à jour du CSV (déjà fait dans correction_immediate)
    conclusion_revisee()          # imprime le score 3/3

    # 2️⃣  Simulations (déjà appelées dans conclusion_revisee, mais on les montre séparément)
    print("\n--- RUNNING INDIVIDUAL SIMULATIONS AGAIN ---")
    validate_logistic()
    validate_percolation()
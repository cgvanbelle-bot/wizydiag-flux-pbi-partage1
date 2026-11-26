#!/usr/bin/env python3
"""Score de maturité UX d'une maquette WizyDiag (grille C1..C10)."""
import argparse, sys

CRITERES = ["Guidage", "Charge", "Contrôle", "Adaptabilité", "Erreurs",
            "Homogénéité", "Libellés", "Métier", "Accessibilité", "États"]
SYMB = {"ok": "✅", "partiel": "🟠", "absent": "❌", "na": "➖"}
POIDS = {"ok": 1.0, "partiel": 0.5, "absent": 0.0}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--crit", required=True, help="10 valeurs ok|partiel|absent|na séparées par des virgules (C1..C10)")
    p.add_argument("--graves", type=int, default=0, help="nombre de problèmes de gravité >= 3")
    p.add_argument("--bloquants", type=int, default=0, help="nombre de problèmes de gravité 4")
    a = p.parse_args()
    vals = [v.strip().lower() for v in a.crit.split(",")]
    if len(vals) != 10 or any(v not in SYMB for v in vals):
        sys.exit("Erreur : 10 valeurs attendues parmi ok, partiel, absent, na.")
    eval_ = [v for v in vals if v != "na"]
    if not eval_:
        sys.exit("Erreur : aucun critère évalué.")
    pts = sum(POIDS[v] for v in eval_)
    n = len(eval_)
    ratio = pts / n
    ligne = " ".join(f"C{i+1}{SYMB[v]}" for i, v in enumerate(vals))
    if a.bloquants > 0 or vals[4] == "absent" or ratio < 0.5:
        verdict, suite = "❌ À reprendre", "Corriger la maquette (problèmes majeurs/bloquants) avant toute rédaction de ticket de développement."
    elif a.graves > 0:
        verdict, suite = "🟠 À ajuster", "Traiter les recommandations de gravité ≥ 3 avant développement ; les autres peuvent devenir des tickets ou des correctifs maquette."
    elif ratio < 0.8:
        verdict, suite = "🟠 À ajuster", "Aucun problème majeur : appliquer les gains rapides (gravité 2, effort S) en correctifs maquette, puis rescorer."
    else:
        verdict, suite = "✅ Prête", "Maquette exploitable : rédiger les tickets via wizydiag-redaction-coach."
    print(ligne)
    print("Détail : " + " · ".join(f"C{i+1} {c}" for i, c in enumerate(CRITERES)))
    print(f"Maturité UX : {pts:g}/{n} ({ratio:.0%}) — {verdict}")
    print(f"Problèmes gravité ≥3 : {a.graves} (dont bloquants : {a.bloquants})")
    print(f"Suite : {suite}")

if __name__ == "__main__":
    main()

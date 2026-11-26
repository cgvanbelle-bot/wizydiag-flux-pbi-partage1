#!/usr/bin/env python3
"""Génère tokens.css à partir des jetons du Design System 2026 (skill wizydiag-ecran-ds2026 §2).

Usage : python3 gen_tokens.py [sortie.css]     (défaut : tokens.css)
Source unique : le dictionnaire JETONS ci-dessous. Le mettre à jour quand le Figma évolue,
puis regénérer. Le HTML ne doit utiliser que var(--...) : jamais de couleur en dur.
"""
import sys

JETONS = {
    "primary": {"light": "#E4E9F8", "medium": "#4575E0", "principal": "#0B1F8F", "dark": "#08135E", "voile": "#E7E9F4"},
    "navigation": {"principal": "#009DFF", "light": "#CCEBFF", "dark": "#0077BF"},
    "action": {"light": "#FEF7C0", "medium": "#FEF0A0", "principal": "#FDE002", "dark": "#7A6800"},
    "violet": {"light": "#EBD5F3", "medium": "#CD87EB", "principal": "#A242C7", "dark": "#7B2D99"},
    "information": {"light": "#ECF1FC", "medium": "#6E93E8", "principal": "#4575E0", "dark": "#1E264D", "clair": "#D6E1F8"},
    "gray": {"ultraLight": "#F6F7F7", "light": "#E3E7E6", "medium": "#8A9391", "principal": "#3B4544", "dark": "#222A29"},
    "statut": {"warning": "#FF8300", "success": "#7FBD00", "error": "#CC2A30", "neutre": "#6E7A79",
               "neutre-clair": "#D4D6D6", "progression": "#FDE002"},
}
BLANC = "#FFFFFF"
ESPACES = [2, 4, 6, 8, 10, 12, 14, 16, 20, 24]   # espace/2..24 (à ajuster si le Figma diffère)
RAYONS = {"2": "2px", "4": "4px", "6": "6px", "8": "8px", "12": "12px", "999": "999px"}
# Paires *-clair / *-encre : valeurs non fournies dans le skill -> à compléter depuis le Figma.
PAIRES_A_COMPLETER = ["statut/success-clair", "statut/success-encre", "statut/warning-clair",
                      "statut/warning-encre", "statut/error-clair", "statut/error-encre"]


def main():
    sortie = sys.argv[1] if len(sys.argv) > 1 else "tokens.css"
    lignes = ["/* Généré par gen_tokens.py depuis le DS 2026 — ne pas éditer à la main. */", ":root {"]
    for famille, vals in JETONS.items():
        for nom, hexa in vals.items():
            lignes.append(f"  --{famille}-{nom}: {hexa};")
    lignes.append(f"  --white: {BLANC};")
    for e in ESPACES:
        lignes.append(f"  --espace-{e}: {e}px;")
    for k, v in RAYONS.items():
        lignes.append(f"  --rayon-{k}: {v};")
    lignes += ["  --font-texte: 'Asap', sans-serif;", "  --font-titre: 'Asap Condensed', sans-serif;",
               "  --reserve-basse: 48px;", "}", ".ic { width: 24px; height: 24px; fill: currentColor; }"]
    if PAIRES_A_COMPLETER:
        lignes.append("/* À compléter depuis le Figma : " + ", ".join(PAIRES_A_COMPLETER) + " */")
    open(sortie, "w", encoding="utf-8").write("\n".join(lignes) + "\n")
    print(f"{sortie} écrit ({sum(len(v) for v in JETONS.values()) + 1} couleurs).")


if __name__ == "__main__":
    main()

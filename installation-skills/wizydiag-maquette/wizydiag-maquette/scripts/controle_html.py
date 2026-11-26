#!/usr/bin/env python3
"""Contrôle d'un prototype HTML WizyDiag avant livraison (règles du DS 2026).

Usage : python3 controle_html.py prototype.html [--icones chemin/icones.svg]

Contrôles :
  1. Couleurs écrites en dur hors du bloc :root (doit passer par var(--...)).
  2. Bleu navigation (#009DFF / var(--navigation-principal)) sur un bouton qui n'est pas de navigation.
  3. Barre d'actions basse ou bandeau bleu foncé (interdits par la coquille 2026).
  4. Icônes <use href="#x"> non définies dans le fichier, ou absentes de icones.svg.
  5. Réserve basse de 48 px non trouvée.
Code retour 0 = rien à signaler, 1 = anomalies. Les contrôles 2 et 3 sont heuristiques : à relire.
"""
import re
import sys
from pathlib import Path

NAV_MOTS = ("chevron", "suivant", "précédent", "precedent", "retour", "prev", "next", "nav", "page", "ouvrir l'éditeur", "ouvrir l’éditeur")


def sans_root(css_html):
    # retire les blocs :root { ... } pour ne pas signaler les définitions de variables
    return re.sub(r":root\s*\{[^}]*\}", "", css_html, flags=re.S)


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    html = Path(args[0]).read_text(encoding="utf-8")
    svg_path = args[args.index("--icones") + 1] if "--icones" in args else None
    problemes = []

    # 1. couleurs en dur
    hors_root = sans_root(html)
    # on ignore le contenu des symboles SVG embarqués
    hors_root = re.sub(r"<symbol.*?</symbol>", "", hors_root, flags=re.S)
    durs = sorted(set(re.findall(r"#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b", hors_root)))
    if durs:
        problemes.append(f"[couleur en dur] {len(durs)} valeur(s) hors :root : {', '.join(durs[:12])}")

    # 2. bleu navigation sur un bouton non navigation
    for m in re.finditer(r"<button\b[^>]*>.*?</button>", html, flags=re.S | re.I):
        b = m.group(0)
        if re.search(r"navigation-principal|009DFF", b, re.I) or re.search(r'class="[^"]*\bnav\b', b):
            txt = re.sub(r"<[^>]+>", " ", b).lower()
            # on ne regarde que le libellé, la classe, l'aria-label et le title (pas le style)
            attrs = " ".join(re.findall(r'(?:class|aria-label|title)="([^"]*)"', b)).lower()
            icones = " ".join(re.findall(r'href="#([^"]+)"', b)).lower()
            if not any(k in txt or k in attrs or k in icones for k in NAV_MOTS):
                problemes.append("[bleu navigation] bouton bleu qui ne ressemble pas à de la navigation : "
                                 + re.sub(r"\s+", " ", txt).strip()[:60])

    # 3. barre d'actions basse / bandeau bleu foncé
    if re.search(r'class="[^"]*(action-?bar|barre-actions|bottom-?bar|footer-actions)', html, re.I):
        problemes.append("[coquille] barre d'actions basse détectée (interdite : navigation par chevrons)")
    if re.search(r'class="[^"]*(bandeau-bleu|header-dark|top-banner)', html, re.I) or \
            re.search(r"background[^;]*var\(--primary-(dark|principal)\)[^;]*;[^}]*height:\s*56px", html, re.I):
        problemes.append("[coquille] bandeau bleu foncé 56 px détecté (remplacé par la barre de fenêtre 28 px)")

    # 4. icônes
    utilisees = set(re.findall(r'<use[^>]+href="#([^"]+)"', html))
    definies = set(re.findall(r'<symbol[^>]+id="([^"]+)"', html))
    manquantes = sorted(utilisees - definies)
    if manquantes:
        problemes.append(f"[icône] utilisée mais non définie dans le fichier : {', '.join(manquantes)}")
    if svg_path and Path(svg_path).exists():
        source = set(re.findall(r'<symbol[^>]+id="([^"]+)"', Path(svg_path).read_text(encoding="utf-8")))
        hors = sorted(i for i in utilisees if i not in source)
        if hors:
            problemes.append(f"[icône] absente de icones.svg (à proposer, ne pas dessiner) : {', '.join(hors)}")

    # 5. réserve basse
    if not re.search(r"48px|reserve-basse|réserve", html, re.I):
        problemes.append("[coquille] réserve basse de 48 px non trouvée")

    if problemes:
        print("\n".join(problemes))
        sys.exit(1)
    print("Rien à signaler.")


if __name__ == "__main__":
    main()

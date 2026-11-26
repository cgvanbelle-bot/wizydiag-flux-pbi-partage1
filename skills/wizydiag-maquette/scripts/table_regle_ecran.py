#!/usr/bin/env python3
"""Génère la table « règle → écran » (skill wizydiag-maquette §2 bis).

Usage : python3 table_regle_ecran.py ticket.txt prototype.html [--md sortie.md]

Entrées :
  - ticket.txt : texte du ticket (export ADO, copier-coller). Les règles sont repérées par
    « RG-12 » / « RG 12 » / « RG12 » et les cas d'acceptation par « Cas n°3 » / « Cas 3 ».
  - prototype.html : chaque écran porte data-ecran="Nom", et chaque élément qui illustre une règle
    porte data-rg="RG-12 Cas-3" (identifiants séparés par des espaces). Convention à respecter
    dans le prototype.

Statuts : illustrée · non illustrée (à signaler) · ajout de la maquette absent du ticket.
Le script ne tranche rien : il liste. Les écarts vont au registre des décisions.
"""
import re
import sys
from pathlib import Path


def norm(s):
    s = s.upper().replace("°", "").replace("N°", "")
    m = re.match(r"(RG|CAS)[\s\-_.]*N?\s*(\d+)", s.strip())
    return f"{m.group(1)}-{m.group(2)}" if m else s.strip()


def ids_ticket(texte):
    ids = {}
    for m in re.finditer(r"\b(RG)[\s\-_]?(\d+)\b|\bCas\s*(?:n°|no|n\s*°)?\s*(\d+)\b", texte, re.I):
        cle = f"RG-{m.group(2)}" if m.group(1) else f"CAS-{m.group(3)}"
        if cle not in ids:
            ligne = texte[m.start():texte.find("\n", m.start())].strip()
            ids[cle] = ligne[:90]
    return ids


def ids_html(html):
    """Retourne {id: [écrans]} d'après data-ecran / data-rg."""
    res = {}
    ecran_courant = "(écran non nommé)"
    for m in re.finditer(r'data-ecran="([^"]+)"|data-rg="([^"]+)"', html):
        if m.group(1):
            ecran_courant = m.group(1)
        else:
            for tok in re.findall(r"(?:RG|Cas)[\s\-_]?\d+", m.group(2), re.I):
                res.setdefault(norm(tok), [])
                if ecran_courant not in res[norm(tok)]:
                    res[norm(tok)].append(ecran_courant)
    return res


def cle_tri(k):
    t, n = k.split("-")
    return (t != "RG", int(n))


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    ticket = ids_ticket(Path(a[0]).read_text(encoding="utf-8"))
    html = ids_html(Path(a[1]).read_text(encoding="utf-8"))
    lignes = ["| Règle / cas | Écran ou état qui l'illustre | Statut |", "|---|---|---|"]
    for k in sorted(ticket, key=cle_tri):
        ecrans = html.get(k)
        lib = f"{k} — {ticket[k]}"
        lignes.append(f"| {lib} | {', '.join(ecrans) if ecrans else '—'} | "
                      f"{'illustrée' if ecrans else 'non illustrée (à signaler)'} |")
    for k in sorted(set(html) - set(ticket), key=cle_tri):
        lignes.append(f"| {k} (absent du ticket) | {', '.join(html[k])} | ajout de la maquette absent du ticket |")
    sortie = "\n".join(lignes)
    if "--md" in a:
        Path(a[a.index("--md") + 1]).write_text(sortie + "\n", encoding="utf-8")
    print(sortie)


if __name__ == "__main__":
    main()

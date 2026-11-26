#!/usr/bin/env python3
"""maquette_etats.py — génère des maquettes d'états UI (bouton, infobulle, modale) sur une capture WizyDiag.

Usage : python3 maquette_etats.py <spec.json> [--out <dossier>]
Sortie : une image PNG par état + une planche 2 colonnes (<prefixe>_planche.png).
Dépendance : Pillow (pip install pillow).

Spec JSON (voir exemple_2036.json) :
{
  "capture": "chemin/vers/capture.png",          # relatif au fichier spec
  "prefixe": "2036",
  "bouton": {"x0":1112,"y0":140,"x1":1293,"y1":170,"libelle":"Supprimer le plan",
             "couleur":"#D32F2F","icone":"corbeille"},   # icone : corbeille | aucune
  "etats": [
    {"nom":"1_bouton_actif","titre":"...","sous_titre":"...",
     "bouton":"actif|grise|aucun", "encadre":true,
     "infobulle":["Ligne en gras","ligne 2"],
     "modale":{"type":"danger|simple","titre":"...","lignes":["..."],"ok":"Supprimer","annuler":"Annuler"}}
  ]
}
Repérer les coordonnées du bouton : ouvrir la capture dans Paint, lire la position du curseur en bas à gauche.
"""
import json, os, sys, argparse
from PIL import Image, ImageDraw, ImageFont

def police(taille, gras=False):
    noms = (["DejaVuSans-Bold.ttf", "arialbd.ttf", "segoeuib.ttf"] if gras
            else ["DejaVuSans.ttf", "arial.ttf", "segoeui.ttf"])
    for n in noms:
        for d in ["", "/usr/share/fonts/truetype/dejavu/", "C:/Windows/Fonts/"]:
            try: return ImageFont.truetype(d + n, taille)
            except OSError: pass
    return ImageFont.load_default()

def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
GRIS, BLEU, ORANGE = (176, 180, 186), (25, 118, 210), (255, 152, 0)

def corbeille(d, x, y, c):
    d.rectangle([x, y+3, x+10, y+5], fill=c); d.rectangle([x+3, y, x+7, y+3], outline=c)
    d.rectangle([x+1, y+6, x+9, y+16], outline=c, width=2)

def dessiner_bouton(d, b, etat):
    x0, y0, x1, y1 = b["x0"], b["y0"], b["x1"], b["y1"]
    if etat == "actif":
        c = hexc(b.get("couleur", "#D32F2F")); d.rounded_rectangle([x0, y0, x1, y1], 4, fill="white", outline=c, width=2)
    else:
        c = GRIS; d.rounded_rectangle([x0, y0, x1, y1], 4, fill=(238, 239, 241), outline=c, width=2)
    tx = x0 + 10
    if b.get("icone", "corbeille") == "corbeille": corbeille(d, x0+10, y0+(y1-y0)//2-8, c); tx = x0 + 28
    d.text((tx, y0+(y1-y0)//2-8), b["libelle"], font=police(13, True), fill=c)

def infobulle(d, b, lignes, W):
    f = police(13); w = max(d.textlength(l, font=f) for l in lignes) + 24; h = 22*len(lignes) + 14
    x1 = min(b["x1"], W-4); x0 = max(4, x1-w); y0 = b["y1"] + 12; px = (b["x0"]+b["x1"])//2
    d.polygon([(px, b["y1"]+4), (px-8, y0), (px+8, y0)], fill=(50, 50, 50))
    d.rounded_rectangle([x0, y0, x0+w, y0+h], 5, fill=(50, 50, 50))
    for i, l in enumerate(lignes): d.text((x0+12, y0+8+22*i), l, font=police(13, i == 0), fill="white")

def modale(img, m, couleur):
    W, H = img.size; danger = m.get("type") == "danger"; lignes = m.get("lignes", [])
    img = Image.alpha_composite(img.convert("RGBA"), Image.new("RGBA", img.size, (0, 0, 0, 110))).convert("RGB")
    d = ImageDraw.Draw(img); f = police(14)
    mw = max(560, int(max([d.textlength(l, font=f) for l in lignes] + [0])) + 50)
    mh = (70 if danger else 60) + 24*len(lignes) + 80; x0 = (W-mw)//2; y0 = (H-mh)//2 - 30
    d.rounded_rectangle([x0, y0, x0+mw, y0+mh], 8, fill="white")
    if danger:
        d.rounded_rectangle([x0, y0, x0+mw, y0+52], 8, fill=couleur); d.rectangle([x0, y0+40, x0+mw, y0+52], fill=couleur)
        d.text((x0+20, y0+15), "⚠  " + m["titre"], font=police(17, True), fill="white"); ty = y0 + 70
    else:
        d.text((x0+20, y0+20), m["titre"], font=police(17, True), fill=(33, 33, 33)); ty = y0 + 60
    for i, l in enumerate(lignes): d.text((x0+20, ty+24*i), l, font=police(14, danger and i == 0), fill=(50, 50, 50))
    by = y0 + mh - 56; ok = m.get("ok", "Valider"); an = m.get("annuler", "Annuler"); fb = police(14, True)
    wok = d.textlength(ok, font=fb) + 30; wan = d.textlength(an, font=fb) + 40
    xo = x0 + mw - 20 - wok; xa = xo - 15 - wan
    d.rounded_rectangle([xa, by, xa+wan, by+36], 4, outline=GRIS, width=2, fill="white")
    d.text((xa+20, by+9), an, font=fb, fill=(80, 80, 80))
    d.rounded_rectangle([xo, by, xo+wok, by+36], 4, fill=couleur if danger else BLEU)
    d.text((xo+15, by+9), ok, font=fb, fill="white")
    return img

def legende(img, titre, sous):
    W, H = img.size; out = Image.new("RGB", (W, H+70), "white"); out.paste(img, (0, 70)); d = ImageDraw.Draw(out)
    d.text((20, 10), titre, font=police(22, True), fill=(33, 33, 33)); d.text((20, 40), sous, font=police(14), fill=(90, 90, 90))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--out")
    a = ap.parse_args(); spec = json.load(open(a.spec, encoding="utf-8")); base_dir = os.path.dirname(os.path.abspath(a.spec))
    cap = spec["capture"]; cap = cap if os.path.isabs(cap) else os.path.join(base_dir, cap)
    out = a.out or os.path.join(base_dir, "maquettes"); os.makedirs(out, exist_ok=True)
    base = Image.open(cap).convert("RGB"); b = spec["bouton"]; pre = spec.get("prefixe", "maquette")
    couleur = hexc(b.get("couleur", "#D32F2F")); imgs = []
    for e in spec["etats"]:
        img = base.copy(); d = ImageDraw.Draw(img)
        if e.get("bouton", "actif") != "aucun": dessiner_bouton(d, b, e.get("bouton", "actif"))
        if e.get("encadre"): d.rounded_rectangle([b["x0"]-6, b["y0"]-6, b["x1"]+6, b["y1"]+6], 6, outline=ORANGE, width=3)
        if e.get("infobulle"): infobulle(d, b, e["infobulle"], img.size[0])
        if e.get("modale"): img = modale(img, e["modale"], couleur)
        img = legende(img, e.get("titre", ""), e.get("sous_titre", ""))
        p = os.path.join(out, f"{pre}_{e['nom']}.png"); img.save(p); imgs.append(img); print(p)
    w, h = imgs[0].size; cols = 2 if len(imgs) > 1 else 1; rows = (len(imgs)+cols-1)//cols
    pl = Image.new("RGB", (w*cols+30*(cols-1), h*rows+30*(rows-1)), "#e0e0e0")
    for k, im in enumerate(imgs): pl.paste(im, ((k % cols)*(w+30), (k//cols)*(h+30)))
    p = os.path.join(out, f"{pre}_planche.png"); pl.save(p); print(p)

if __name__ == "__main__": main()

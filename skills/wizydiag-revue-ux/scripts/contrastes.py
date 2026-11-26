#!/usr/bin/env python3
"""Contrastes de paires de couleurs. Usage : python3 contrastes.py "nom:#texte:#fond" ...
Seuils : 4,5:1 texte courant ; 3:1 grand texte, pictogrammes, bordures de composants."""
import sys
def lum(h):
    h=h.lstrip('#'); f=lambda c:c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return .2126*f(r)+.7152*f(g)+.0722*f(b)
for arg in sys.argv[1:]:
    nom,fg,bg=arg.rsplit(':',2); x,y=sorted([lum(fg),lum(bg)],reverse=True); r=(x+.05)/(y+.05)
    v='✅' if r>=4.5 else ('🟠 grand texte / picto seulement' if r>=3 else '❌')
    print(f"{r:5.2f}:1 {v}  {nom} ({fg} sur {bg})")

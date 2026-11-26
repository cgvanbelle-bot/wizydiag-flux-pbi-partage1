#!/usr/bin/env python3
"""Audit couleurs d'une maquette HTML : couleurs hors charte AC Environnement et contrastes.
Usage : python3 audit_couleurs.py maquette.html"""
import re, sys
CHARTE = {"0b1f8f":"bleu-indigo","7fbd00":"vert-pomme","3b4544":"gris-charbon","ffffff":"blanc","000000":"noir",
          "cc2a30":"rouge-brique","4575e0":"bleu-royal","a242c7":"violet","ff8300":"tangerine"}
def norm(h):
    h=h.lower().lstrip('#'); return ''.join(c*2 for c in h) if len(h)==3 else h
def lum(h):
    f=lambda c:c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return .2126*f(r)+.7152*f(g)+.0722*f(b)
def ratio(a,b):
    x,y=sorted([lum(a),lum(b)],reverse=True); return (x+.05)/(y+.05)
s=open(sys.argv[1],encoding='utf-8').read()
css="\n".join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
var={k:norm(v) for k,v in re.findall(r'--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b',css)}
def val(x):
    x=x.strip(); m=re.match(r'var\(--([\w-]+)\)',x)
    if m: return var.get(m.group(1))
    m=re.match(r'#[0-9a-fA-F]{3,6}\b',x); return norm(m.group(0)) if m else None
used=sorted({norm(h) for h in re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b',css)})
hors=[h for h in used if h not in CHARTE]
print("Couleurs de la charte utilisées :",", ".join(f"{CHARTE[h]} #{h}" for h in used if h in CHARTE) or "aucune")
print(f"Couleurs hors charte ({len(hors)}) :",", ".join('#'+h for h in hors) or "aucune")
print("\nContrastes texte / fond (règles CSS) — seuil 4,5:1 (3:1 grand texte) :")
bad=0
for sel,body in re.findall(r'([^{}]+)\{([^{}]*)\}',css):
    c=re.search(r'(?<![-\w])color\s*:\s*([^;]+)',body); b=re.search(r'background(?:-color)?\s*:\s*([^;]+)',body)
    if not c: continue
    fg=val(c.group(1)); bg=val(b.group(1)) if b else 'ffffff'
    if not fg or not bg: continue
    r=ratio(fg,bg)
    if r<4.5:
        bad+=1; print(f"  ⚠️ {sel.strip()[:60]} : #{fg} sur #{bg}{'' if b else ' (fond supposé blanc)'} = {r:.2f}:1")
print(f"  {bad} règle(s) sous 4,5:1." if bad else "  Aucune règle sous 4,5:1.")

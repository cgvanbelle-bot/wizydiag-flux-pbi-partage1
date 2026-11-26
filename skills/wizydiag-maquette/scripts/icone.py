#!/usr/bin/env python3
"""Usage: python3 icone.py <nom> [<nom>...]   -> imprime les <symbol> demandés (à coller dans le HTML)
       python3 icone.py --cherche <mot>       -> liste les noms qui contiennent le mot"""
import re,sys,os
svg=open(os.path.join(os.path.dirname(__file__),'..','assets','icones.svg')).read()
syms=dict(re.findall(r'<symbol id="([^"]+)"(.*?</symbol>)',svg,re.S))
a=sys.argv[1:]
if a and a[0]=='--cherche':
    print('\n'.join(n for n in syms if a[1].lower() in n))
else:
    miss=[n for n in a if n not in syms]
    for n in a:
        if n in syms: print(f'<symbol id="{n}"{syms[n]}')
    if miss: print('ABSENTES (à signaler à l\'utilisateur):',', '.join(miss),file=sys.stderr); sys.exit(1)

# Charte AC Environnement — règles de couleur pour les maquettes

Source : design system « AC Environnement » (charte graphique et éditoriale, sept. 2024). Si l'utilisateur fournit une version plus récente, elle prime.

| Token | HEX | Texte sur blanc |
|---|---|---|
| bleu-indigo (marque) | #0B1F8F | ✅ 13,1:1 |
| gris-charbon (texte) | #3B4544 | ✅ 9,9:1 |
| rouge-brique | #CC2A30 | ✅ 5,3:1 |
| violet | #A242C7 | ✅ 5,1:1 |
| bleu-royal | #4575E0 | ⚠️ 4,3:1 — grand texte seulement (≥ 24 px, ou gras ≥ 19 px) |
| vert-pomme (accent) | #7FBD00 | ❌ 2,3:1 — jamais en texte ; texte noir ou gris-charbon dessus |
| tangerine | #FF8300 | ❌ 2,5:1 — jamais en texte ; texte noir dessus |

Police : Asap (condensée pour titres et tableaux). À l'écran, corps de texte ≥ 15 px recommandé.

## Règle de recommandation (C9 Accessibilité)
1. Un contraste insuffisant se corrige avec **la couleur de la charte la plus proche** qui atteint 4,5:1 (3:1 pour grand texte et composants). Ex. : texte gris clair → `gris-charbon`, la hiérarchie passant par la taille ou la graisse plutôt que par un gris plus pâle.
2. Si aucune couleur de la charte ne convient, ne pas inventer de teinte : écrire `[À trancher : couleur hors charte — avec le service communication]`.
3. Les couleurs déjà présentes dans l'interface WizyDiag existante (bandeaux, onglets) ne sont pas à repeindre dans une revue d'écran : signaler l'écart avec la charte une seule fois, comme point à trancher global.

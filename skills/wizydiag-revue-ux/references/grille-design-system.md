# Grille d'évaluation — design system (fondations Figma)

Mêmes 10 critères et même script de score que pour un écran ; seule la lecture change. Gravité 0–4 et effort S/M/L inchangés.

| Critère | Ce qu'on vérifie sur un design system |
|---|---|
| C1 Guidage | Règles d'usage documentées : quand utiliser chaque couleur, bouton, statut ; exemples « à faire / à éviter ». |
| C2 Charge (outillage) | Fondations exploitables sans ressaisie : variables (couleurs, espacements, rayons, tailles) plutôt que seules valeurs ; styles réellement appliqués aux calques ; nommage lisible par les développeurs. |
| C3 Contrôle | États interactifs complets des composants : défaut, survol, pressé, **focus visible**, désactivé, chargement. |
| C4 Adaptabilité | Usage terrain : cibles ≥ 44 px (variante tablette), texte courant ≥ 14 px sur tablette, échelle typographique lisible à bout de bras. |
| C5 Erreurs | Couleurs et composants de validation : erreur / avertissement / succès avec encre et fond clair, bandeaux de message, champ en erreur. |
| C6 Homogénéité | Une seule source de vérité : documentation = styles publiés ; pas de doublons ni de valeurs orphelines ; échelles d'espacement, de rayons et de pictogrammes régulières. |
| C7 Libellés | Nommage des styles, variables et composants (pas de « Frame », « Component 2 », « Variante3 ») ; langue homogène. |
| C8 Métier | Composants et règles propres à WizyDiag (onglets de prestation, statuts, actions du parcours) ; cohérence avec la charte AC Environnement. |
| C9 Accessibilité | Contraste de **chaque paire prévue** texte/fond (4,5:1 ; 3:1 grand texte, pictogrammes, bordures de champs) ; information jamais portée par la seule couleur. |
| C10 États | Couverture des cas : vide, chargement, hors connexion, désactivé, valeurs longues, droits restreints. |

## Méthode (économe)
1. `use_figma` en **lecture seule** avec `references/audit-ds-figma.js` (charger d'abord le skill `figma-use`) : pages, variables, styles, composants, tailles, taux de styles appliqués — un seul appel.
2. Si une page de documentation existe, un second appel lecture seule pour ses textes (règles d'usage) et ses mesures (hauteurs de boutons, tailles de pictogrammes, rayons, espacements).
3. Contrastes : `python3 scripts/contrastes.py "nom:texte:fond" …` sur les paires **prévues par la documentation** (boutons, pastilles, encre/fond clair, navigation).
4. Une capture seulement en cas de doute visuel.
5. Rapport, recommandations, puis synthèse — **aucune écriture dans Figma** sans demande explicite.

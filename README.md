# Paquet de partage — flux PBI WizyDiag

Ce paquet contient le skill `/wizydiag-flux-pbi` (cadrage, rédaction du ticket, maquette, cohérence, refinement, Figma) et tous les skills, scripts et fichiers qu'il appelle. Il fonctionne avec **le connecteur MCP Azure DevOps** de votre session **ou** avec `ado.py` : aucun jeton n'est fourni dans le paquet.

## Contenu

| Dossier | Rôle |
|---|---|
| `skills/` | 7 skills à installer : `wizydiag-flux-pbi`, `wizydiag-redaction-coach`, `wizydiag-maquette`, `wizydiag-coherence-maquette-ticket`, `wizydiag-refinement-review`, `wizydiag-revue-ux`, `wizydiag-ecran-ds2026` |
| `installation-skills/` | Les mêmes 7 skills, un fichier `.zip` par skill, prêts à importer |
| `dossier-connecte/` | `wizy_review.py` (v1.4.2) et `maquettes/` (états d'UI légers) : à copier dans votre dossier connecté |
| `INSTRUCTIONS-PROJET.md` | Texte facultatif à coller dans les instructions d'un projet Claude |

## Prérequis

1. Application de bureau Claude (Cowork) avec **un dossier connecté nommé `Claude-ADO`** (le nom compte : les skills l'utilisent tel quel).
2. Python 3 sur le poste. Pour les états d'UI légers (coach) : la bibliothèque Pillow.
3. Un accès à Azure DevOps :
   - **connecteur MCP Azure DevOps** actif dans la session (lecture et écriture) ; ou
   - `ado.py` et son jeton dans `Claude-ADO` (le skill `wizydiag-ado`), non fourni ici.
4. Accès en lecture au Figma « Design 2026 — WizyDiag » (nécessaire pour la maquette, et en édition pour la conversion Figma).

## Installation

1. **Skills** : importez chacun des 7 fichiers de `installation-skills/` dans vos skills Claude (menu des capacités / skills des paramètres ; l'intitulé exact varie selon la version de l'application). Vérifiez ensuite que les 7 apparaissent.
2. **Dossier connecté** : copiez `dossier-connecte/wizy_review.py` à la racine de `Claude-ADO`, et `dossier-connecte/maquettes/` dans `Claude-ADO/maquettes/`.
3. **ADO** : activez le connecteur MCP Azure DevOps, ou installez `ado.py` selon votre procédure habituelle.
4. **Facultatif** : collez `INSTRUCTIONS-PROJET.md` dans les instructions d'un projet.

## Premier test

- Demandez : « `/wizydiag-flux-pbi` », puis fournissez un texte brut ou un numéro de ticket. Le flux détecte le mode ADO (MCP ou `ado.py`) et le note au registre.
- Test du script : dans `Claude-ADO`, `python3 wizy_review.py version` doit répondre `1.4.2`, et `python3 wizy_review.py grille` afficher la grille de maturité.

## Ce qui marche selon le mode

| Fonction | Mode MCP | Mode `ado.py` |
|---|---|---|
| Grille et score de maturité, registre et reprise (`flux`) | oui | oui |
| Lecture du ticket, commentaires, liens | par le connecteur | `wizy_review.py fetch` |
| Routage par état (`New` → coach) | par le connecteur | `wizy_review.py state` |
| Contrôle registre → ticket | `flux check <clé> --fichier ticket.txt` | idem, ou sans `--fichier` |
| Tickets liés (`related`), lots (`batch`) | lecture MCP | oui |
| Mode complet du refinement (`impact`, code) | non (mode rapide) | oui, avec `ADO_PAT_CODE.txt` |

Dans les deux modes : aucune écriture dans ADO sans aperçu puis validation explicite.

## Règles à connaître

- Le coach est le seul rédacteur du texte du ticket ; les autres skills produisent des deltas.
- La revue UX (`wizydiag-revue-ux`) est toujours à votre demande, en général après la première maquette HTML.
- La conversion Figma se fait après le refinement, jamais avant.

## Versions

`wizy_review.py` 1.4.2 · `wizydiag-revue-ux` 1.7. Pour une mise à jour, réimportez le skill concerné et recopiez `wizy_review.py`.

## Sécurité

Ne partagez jamais un fichier `ADO_PAT*.txt`. Ce paquet n'en contient aucun.

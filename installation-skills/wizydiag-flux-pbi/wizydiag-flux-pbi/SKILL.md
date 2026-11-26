---
name: "wizydiag-flux-pbi"
description: "Flux complet WizyDiag : cadrage, rédaction du PBI, maquette si nécessaire, cohérence, refinement, puis Figma optionnelle. Reprise possible à l'étape en cours. À utiliser pour un PBI de bout en bout."
---

# Flux PBI WizyDiag — de la source brute au ticket prêt pour le Poker

Chaîne des skills existants, **dans cet ordre**. Ne jamais recopier leurs règles : charger chaque skill avec l'outil Skill au moment de son étape et suivre ses instructions. Le flux ne rédige **aucun texte de ticket** : le skill `wizydiag-redaction-coach` en est le **seul rédacteur** (rédaction, mises à jour par delta, format des 4 blocs). Répondre en français, parler métier (le PO est diagnostiqueur d'origine, peu technique).

## Principes
- **Une étape à la fois.** À la fin de chaque étape, résumer en 2-3 lignes le résultat, afficher le registre (voir « Registre commun des décisions ») et demander une validation claire du PO avant de passer à la suivante. Ne jamais décider à sa place.
- **Ne pas refaire ce qui est déjà fait** : réutiliser le ticket V<n> validé, les décisions du registre et les maquettes déjà produites ; ne relire un ticket ou une image que s'il a changé.
- **Économie de crédits** : un seul skill chargé à la fois ; corrections locales plutôt que tout refaire ; ne poser au PO que des questions dont la réponse n'est pas déjà au registre.
- Si le PO a déjà une étape faite (ticket déjà rédigé, maquette déjà validée), démarrer à l'étape suivante.

## Étape 0 — Cadrage (une seule fois par demande)

1. **Reprise** : lancer `python3 wizy_review.py flux list` dans `Claude-ADO` (voir « Reprise en cours »). Si une demande est en cours, la proposer en premier (« reprendre à l'étape X » ou « nouvelle demande ») et, si elle est choisie, lancer `flux resume <clé>` au lieu de relire le ticket. Signaler les demandes marquées ⚠ (plus de 7 jours sans mise à jour).
2. **Entrée** : un texte, transcript, conversation, enregistrement audio, ou un numéro ADO. Si absent, le demander en une seule question.
3. **Routage par état ADO** : pour un numéro de ticket, lancer `python3 wizy_review.py state <id>` dans `Claude-ADO` (sans `ado.py` : lire l'état du ticket par le connecteur MCP). État « New » → étape 1 (coach). Autre état → demander au PO s'il veut `wizydiag-redaction-coach` ou `wizydiag-refinement-review`, et démarrer à l'étape correspondante. Descriptif sans numéro → étape 1.
4. **Maquette nécessaire ?** Poser la question une seule fois, avec l'outil de questions à choix. Réponses : *aucune* · *états d'UI légers sur capture (dans le coach)* · *prototype HTML complet (`wizydiag-maquette`)* · *lien Figma existant suffisant* · *je ne sais pas encore*. Pour un Bug ou un Incident, proposer « aucune » par défaut. Poser aussi : **conversion Figma voulue après le refinement ?** (oui / non / à voir). Ces réponses sont **inscrites au registre et valent pour tout le flux** : ne les rouvrir que si une règle les contredit (ex. une règle ajoute un nouvel écran alors que « aucune » avait été choisi) ; dans ce cas, proposer de les changer, sans l'imposer. La **revue UX** n'est pas posée au cadrage : elle se demande **à la demande du PO**, en général après la première maquette HTML (étape 2).
5. **Pièces** : demander, en une série, seulement ce que le niveau de maquette choisi exige : capture de l'écran concerné, lien Figma éventuel, prestation concernée. Aucune capture si le choix est « aucune ».
6. **Modèle par étape** : proposer une seule fois un modèle adapté à chaque étape (ex. Haiku pour une mise à jour par delta, Sonnet pour la rédaction et le refinement, Opus seulement si le ticket est complexe ou découpé en plusieurs tickets avec dépendances) et attendre le choix du PO. Inscrire le choix au registre.
7. **Créer la demande** : `flux init <id ou brouillon-<date>-<mot-clé>> --titre "<titre>" --type <PBI|Bug|Incident>`, puis `flux set` avec les réponses de cadrage (voir « Reprise en cours »).

## Étape 1 — Rédaction : skill `wizydiag-redaction-coach`
Charger le skill et suivre ses tours de questions. Il boucle tant qu'il reste des questions pour le PO et ne produit le ticket complet (titre + 4 blocs) qu'ensuite. Si un découpage est proposé et accepté par le PO, suivre chaque ticket (A, B…) séparément dans le registre.
**Sortie de l'étape** : ticket V<n> au gabarit du coach, score de maturité, aucune question restante pour le PO (le reste est `[À trancher]` ou confié à un tiers). Si le cadrage a choisi « états d'UI légers », le coach produit ces visuels dans la même étape.
Point de contrôle : le PO valide la version du ticket.

## Étape 2 — Maquette (selon le cadrage)
- *Aucune*, *Figma existant suffisant* ou *états légers* déjà faits → passer à l'étape 4 (la cohérence est vérifiée par construction pour les états légers).
- *Prototype HTML complet* → skill `wizydiag-maquette` : partir de la capture fournie, de la liste des règles du ticket et du registre ; proposer deux options (fidèle à la capture avec changements minimaux, ou selon le Design System 2026) ; prototype HTML d'abord ; **aucune conversion Figma à ce stade**. Le skill remet une table règle → écran et consigne ses écarts au registre.
- **Revue UX (sur demande du PO)** : après la première maquette HTML d'un PBI, le skill maquette rappelle en une ligne qu'une revue UX est possible. Si le PO la demande, `wizydiag-revue-ux` est chargé en **mode intégré** (par le skill maquette) ; ses corrections sont **d'abord présentées en liste**, ses écarts vont au registre, aucun ticket n'est proposé à ce stade. Inscrire au registre `--decision "revue UX|faite (score n/N)|PO"` ou, si refusée, `--refus "revue UX"`. Ne pas la proposer pour un Bug ou un Incident, ni la reproposer après refus.
Point de contrôle : le PO valide la maquette (ou liste les ajustements).

## Étape 3 — Cohérence (seulement si prototype HTML complet)
Skill `wizydiag-coherence-maquette-ticket`, en mode incrémental, avec la table règle → écran et le registre. Pour chaque écart, le PO choisit : aligner la maquette ou mettre à jour le ticket. Le skill produit un **delta** ; le **coach** l'applique et fournit le ticket V<n+1> (blocs touchés uniquement, surlignage de version). Relancer `score` sur le ticket mis à jour.
Point de contrôle : le PO valide le ticket mis à jour.

## Étape 4 — Refinement : skill `wizydiag-refinement-review`
**Avant la revue**, contrôler que les décisions du registre figurent dans le ticket : `python3 wizy_review.py flux check <clé>` (ticket ADO déjà mis à jour ; nécessite `ado.py`) ou `flux check <clé> --fichier ticket.txt` (texte du ticket enregistré dans un fichier). C'est une aide, pas une preuve : vérifier chaque ⚠, et si le ticket est incomplet, remettre un **delta au coach** avant de lancer la revue.
Revue du point de vue du développeur (mode rapide par défaut) sur le **ticket final**. Le skill garde un regard indépendant (lecture « à l'aveugle » du ticket) puis rapproche ses questions du registre : seules les vraies lacunes sont posées au PO. Selon le verdict : ✅ Prêt pour le Poker ; 🟠 le skill produit un **delta**, le coach l'applique puis on relance en rapide ; 🔴 retour à l'étape 1 sur les seuls points bloquants. Si le delta touche un écran d'un prototype HTML complet, relancer la cohérence **sur les écrans concernés seulement** (étape 3 incrémentale).

## Étape 5 — Conversion Figma (optionnelle, après le refinement)
Seulement si le cadrage l'a demandé et si l'étape 4 est ✅ : skill `wizydiag-maquette`, section de conversion Figma, à partir du **prototype HTML validé** (aucune nouvelle revue de cohérence : la conversion ne change pas les règles, seulement un contrôle visuel de fidélité à l'HTML). Le lien Figma est ensuite ajouté par le coach dans le bloc 2 du ticket (maquettes), par un delta minimal. Pour protéger les crédits : convertir uniquement les écrans validés, une capture de contrôle par écran.

## Étape 6 — Clôture
Résumer : ticket final (4 blocs ou tickets A, B…), maquettes livrées (HTML, états légers, Figma), verdict de maturité, décisions et points à trancher en attente (le registre). Marquer la demande « terminée » avec `flux set <clé> --etape terminee`. Terminer par un conseil court pour que la prochaine demande soit plus rapide et consomme moins de crédits (ex. fournir dès le départ le numéro ADO, la capture et la prestation concernée, et choisir au cadrage le niveau de maquette le plus léger possible).

## Registre commun des décisions
Table tenue dans la conversation et affichée à chaque point de contrôle. **Chaque skill du flux la lit avant de poser une question et y ajoute ses décisions.** Contenu :
- **décisions** : date, sujet, décision, source (PO, ticket, commentaire ADO) ;
- **points à trancher** : point, interlocuteur (ex. équipe Salesforce), ticket concerné ;
- **cadrage** : niveau de maquette, Figma voulu ou non, modèle par étape, revue UX faite ou non ;
- **ticket** : version courante (V<n>), score, état de chaque ticket découpé (A, B…) ;
- **refus** : propositions refusées par le PO (y compris une revue UX ou une correction UX écartée), à ne pas reproposer.

Le registre est aussi enregistré dans le fichier d'état de la demande (voir ci-dessous) : la conversation et le fichier doivent rester identiques.

## Accès ADO : deux modes
Le flux fonctionne avec l'un ou l'autre, détecté une seule fois par conversation :
- **Mode `ado.py`** : skill `wizydiag-ado` installé et `ado.py` + jeton dans le dossier connecté `Claude-ADO`.
- **Mode MCP** : connecteur MCP Azure DevOps de la session (le chercher avec ToolSearch « azure devops work item »). Lecture des tickets, commentaires et liens par le connecteur ; `wizy_review.py` ne sert alors qu'aux commandes locales (`grille`, `score`, `scorebatch`, `flux`).
Dans les deux modes : **aucune écriture dans ADO sans aperçu puis validation explicite du PO**. Si aucun accès n'est disponible, travailler sur le texte collé. Inscrire le mode détecté au registre (cadrage).

## Reprise en cours
Chaque demande a un **fichier d'état** `Claude outputs/flux/<clé>.json` dans le dossier connecté `Claude-ADO` (`<clé>` = numéro ADO ; sans numéro, `brouillon-<date>-<mot-clé>`). Il est géré par les commandes de `wizy_review.py` (**version ≥ 1.4.1**, à lancer par `device_bash` depuis `Claude-ADO` ; si le script est absent ou plus ancien, l'installer depuis le dossier `dossier-connecte/` du paquet de partage, voir LISEZMOI). Ne jamais écrire ce fichier à la main ni par un script ponctuel.

| Besoin | Commande |
|---|---|
| Lister les demandes en cours (⚠ si > 7 jours sans mise à jour) | `flux list` (`--all` pour inclure les terminées) |
| Créer la demande | `flux init <clé> --titre "…" --type PBI` |
| Reprendre : étape, version du ticket, score, cadrage, décisions, points à trancher, refus | `flux resume <clé>` |
| Mettre à jour en fin d'étape | `flux set <clé> --etape N --version V3 --score 5/7` |
| Cadrage | `flux set <clé> --maquette etats-legers --figma non --modele "redaction=sonnet"` |
| Ajouter une décision | `flux set <clé> --decision "sujet\|décision\|source"` |
| Ajouter / lever un point à trancher | `--trancher "point\|interlocuteur\|ticket"` / `--clore "mot du point"` |
| Noter un refus | `--refus "proposition refusée"` |
| État d'un ticket découpé | `--ticket "A=V2 5/7"` |
| Contrôler que le registre figure dans le ticket | `flux check <clé> [--fichier ticket.txt]` |

Règles :
- **Mise à jour** : appeler `flux set` à la fin de chaque étape, avec les décisions prises pendant l'étape (plusieurs options `--decision` possibles dans le même appel).
- **Reprise** : `flux resume` suffit ; ne pas relire le ticket ni les images tant qu'ils n'ont pas changé. Le ticket V<n> est repris depuis ADO ou la conversation.
- Ne jamais y écrire de jeton ni de donnée personnelle.
- Si le script ou le dossier n'est pas accessible, tenir le registre dans la conversation et le dire en une ligne.
- Les commandes `flux set` d'une demande liée à un numéro ADO sont aussi journalisées (`journal --skill flux`).

## Rappels de chaînage
- Un seul rédacteur du ticket : le coach. La cohérence et le refinement produisent des **deltas**.
- Figma toujours **après** le refinement, jamais avant.
- La revue UX est **toujours sur demande**, jamais automatique, et ne rédige ni ne propose aucun ticket dans le flux.
- Les contraintes par défaut (ex. temps de chargement) ne sont pas obligatoires : le coach ne les inscrit que si le ticket le justifie et que le PO le confirme.
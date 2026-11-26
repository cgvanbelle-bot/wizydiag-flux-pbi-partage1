---
name: "wizydiag-maquette"
description: "Maquettes, écrans ou évolutions d'écran WizyDiag : cadrage, prototype HTML complet, table règle → écran, puis conversion Figma une fois le ticket refiné."
---

# Maquettes WizyDiag — du HTML à Figma

À utiliser pour toute demande de maquette, d'écran ou d'évolution d'écran WizyDiag (nouvelle prestation, refonte d'un onglet, nouveau module). Ce skill décrit la **méthode** et la **connaissance métier**. Le **Design System 2026** (jetons, coquille d'intervention, code couleur, pré-diag, gabarits) et la **construction dans Figma** sont dans le skill `wizydiag-ecran-ds2026`, qui est **la copie unique** de ces règles : ne pas les recopier ici, s'y référer.

L'utilisateur est PO, d'origine diagnostiqueur immobilier : parler métier, pas technique. Expliquer simplement ce qui est fait.

**Place dans le flux** (`wizydiag-flux-pbi`) : ce skill couvre les **prototypes HTML complets** (nouvel écran, refonte d'un onglet, plusieurs écrans ou parcours) et la **conversion Figma**. Les simples états d'UI (bouton, infobulle, modale de confirmation sur capture) sont produits par le coach de rédaction (`wizydiag-redaction-coach`), pas ici. Ce skill **ne rédige et ne modifie jamais le texte du ticket** : le coach en est le seul rédacteur. La **revue UX** (`wizydiag-revue-ux`) est appelable **sur demande** après un prototype HTML (§2 ter).

## 0. Règles de conduite (priment sur tout le reste)

- **Ne jamais prendre de décision sans consulter l'utilisateur.** Quand un choix se présente, proposer des options et attendre sa réponse. Sans réponse, **attendre** : aucune valeur par défaut n'est appliquée à sa place.
- **Poser autant de questions que nécessaire** pour cadrer la demande avant de dessiner, mais **jamais une question dont la réponse est déjà au registre des décisions** du flux (ou dans la conversation).
- **Source de vérité unique : le Figma « Design 2026 — WizyDiag »** (https://www.figma.com/design/hBqPJPVyzOgG7TfoGLCVgR/Design-2026-%E2%80%94-WizyDiag?node-id=33-2). Utiliser **exactement** les boutons, couleurs, icônes (copie fidèle dans `assets/icones.svg`), polices et composants qui y figurent. Les icônes sont sur la page ② Icônes (node `1:2`) ; `node-id=7-10` est le nuancier de couleurs. Ne rien inventer en dehors.
- **Ajout ou modification de la source** : si un ajout ou une modification est jugé nécessaire, le **proposer** à l'utilisateur ; s'il valide, **mettre à jour le Figma Design 2026** pour que le changement soit disponible aux maquettes suivantes.
- **Nouveaux pictogrammes** (absents de `assets/icones.svg`) : chercher **en priorité** sur https://pictogrammers.com/library/mdi/ (Material Design Icons) pour proposer des ajouts au design system.
- **UX, accessibilité, ergonomie « standards »** : les appliquer (contrastes, taille des zones tactiles, lisibilité, états, etc.). Si ces principes montrent que la source Figma doit évoluer, le **proposer**. Si l'utilisateur **refuse**, **garder son choix en mémoire** (registre des décisions, rubrique « refus ») et ne plus reproposer la même chose.
- **Captures d'écran** : selon la prestation concernée, **demander une capture des onglets concernés** si on n'en a pas déjà connaissance.
- **Ne jamais décider d'un changement du ticket.** Si la maquette révèle un cas non écrit, un libellé différent ou un écran en plus, le **consigner comme écart** (voir §2 bis) et laisser l'utilisateur trancher via `wizydiag-coherence-maquette-ticket` ; seul le coach met le ticket à jour.

## 1. Cadrer (avant de dessiner)

1. **Partir de ce que le flux fournit déjà** : le ticket validé (V<n>), la liste de ses règles de gestion (RG) et cas d'acceptation, le registre des décisions (niveau de maquette choisi, refus, points à trancher, gabarit) et la capture déjà donnée. Ne demander que ce qui manque, en une seule série.
2. Si la demande cite un ticket, PBI, feature ou epic Azure DevOps (org ACEnv, projet WizyDiag) qui n'est pas déjà dans la conversation : le lire avec l'outil ADO disponible (skill `wizydiag-ado` ou connecteur MCP Azure DevOps, lecture seule) et s'y conformer. Les features de la prestation Enrobés sont sous l'epic 6997 ; le bon de commande suit le ticket 6170.
3. **Déduire la prestation à partir de l'Area Path du ticket.** Si l'**onglet** concerné n'est pas précisé dans le ticket, **le demander** à l'utilisateur.
4. **Proposer le gabarit** (A écran de prestation, B liste/tableau, C formulaire, D vue plan, E pop-up / fiche / modale — définitions dans `wizydiag-ecran-ds2026` §3) avec une justification en une ligne, **attendre la validation**, puis **l'inscrire au registre des décisions**. CnPlan n'a pas de gabarit DS 2026 (voir §5).
5. Poser toutes les questions nécessaires (règle 0), en une ou plusieurs séries, jusqu'à ce que la demande soit claire. Ne pas décider à sa place.
6. Reprendre les écrans existants (app.wizydiag.fr, Figma « Prestation amiante 21_11 » `Y7ZqV5B5NxTqLKzfT6A9H2`, « Interface commande labo » `ODHG9STiwRwGdxO75Wbn1i`, « État de conservation » `Qw0bK0J52mNyqYRVWyMots`) : on **réadapte** ce qui existe, on ne redessine pas de zéro. Demander une capture si la prestation n'est pas connue.
7. Fichier Excel `categories_ouvrages` : toujours l'utiliser pour les catégories, ouvrages et revêtements servant à décrire les pièces (il est mis à jour de temps en temps : prendre la dernière version fournie).

## 2. Prototype HTML (étape principale)

**Avant d'écrire le HTML, charger `wizydiag-ecran-ds2026` en lecture seule** pour y prendre les jetons (§2), la coquille d'intervention (§3 bis), le code couleur (§2 bis et §4), le pré-diag (§3 ter) et le gabarit validé (§3). Le HTML suit ainsi le même design que le Figma futur.

- **Un seul fichier HTML** autonome, interactif, écrans navigables, cadre tablette **1440 × 900** (plancher 1280 × 800).
- Typographie, couleurs, boutons, icônes et composants **exactement ceux du Figma Design 2026** (règle 0), définis en variables CSS reprenant les noms de jetons de ds2026 (jamais de couleur en dur répétée). Charte AC Environnement 2024 : elle prime sur l'ancienne appli.
- **Jetons en CSS** : générer le bloc de variables avec `python3 scripts/gen_tokens.py tokens.css`, puis coller son contenu dans le `<style>` du HTML. Ne jamais retaper les couleurs à la main. Si un jeton manque (couleurs `*-clair` / `*-encre` des statuts), le signaler plutôt que d'en inventer la valeur.
- Respecter la coquille d'intervention de ds2026 §3 bis (barre de fenêtre, rangée d'onglets, sous-onglets, chevrons ‹ › de navigation, pas de barre d'actions en bas, pas de bandeau bleu foncé, réserve de 48 px en bas, état réseau).
- Pictogrammes de prestation : ceux du dossier SharePoint « Wizy Sims » ; ne jamais en inventer.
- **Icônes d'interface : uniquement celles du Figma, embarquées dans ce skill** (voir « Icônes » ci-dessous). Ne jamais en redessiner ni en écrire une de mémoire : les tracés MDI « de tête » diffèrent de ceux du Figma (cas constaté : le pinceau).
- **Repérage des règles dans le HTML** (pour la table règle → écran, §2 bis) : chaque écran porte `data-ecran="Nom de l'écran"`, et chaque élément qui illustre une règle ou un cas porte `data-rg="RG-2 Cas-1"` (identifiants séparés par des espaces, tels qu'écrits dans le ticket).
- Prévoir un **mode relecture par commentaires** : voir uniquement les commentaires de l'écran affiché ; un clic sur un commentaire ouvre l'écran concerné.
- Itérer sur le HTML jusqu'à validation. **Ne rien envoyer dans Figma avant que l'utilisateur dise que le prototype est terminé, et pas avant la fin du refinement du ticket** (voir §4).
- **Contrôle avant livraison** : lancer `python3 scripts/controle_html.py prototype.html --icones assets/icones.svg`. Il signale les couleurs écrites en dur, le bleu navigation sur un bouton qui n'est pas de navigation, une barre d'actions basse ou un bandeau bleu foncé, les icônes absentes, la réserve de 48 px manquante. Les contrôles du bleu et de la barre d'actions sont des heuristiques : relire chaque alerte avant de corriger, et ne pas livrer tant qu'une alerte n'est pas traitée ou justifiée.
- Livrer le fichier HTML (SendUserFile) avec 2-3 lignes : ce qui a changé, ce qui reste à décider.

## 2 bis. Table règle → écran et écarts

À chaque livraison du prototype, remettre une **table règle → écran**, construite à partir de la liste des RG et des cas d'acceptation du ticket. La générer avec `python3 scripts/table_regle_ecran.py ticket.txt prototype.html` (le texte du ticket en entrée, le HTML balisé comme au §2), puis relire :

| Règle / cas (RG-x, Cas n°x) | Écran ou état qui l'illustre | Statut |
|---|---|---|

Statuts : illustrée · non illustrée (à signaler) · ajout de la maquette absent du ticket. Le script se contente de lister : il ne juge pas si l'écran illustre réellement la règle, c'est à relire. Cette table alimente directement `wizydiag-coherence-maquette-ticket`, qui ne vérifie alors que les lignes douteuses ou modifiées.

Les **écarts** (libellé choisi, cas limite non écrit, écran supplémentaire, choix d'ergonomie qui change une règle) sont listés à part et **ajoutés au registre des décisions** ; ils ne sont **ni appliqués au ticket ni tranchés ici**. Une décision déjà au registre ne se redemande pas. À chaque itération suivante, ne mettre à jour que les lignes des écrans modifiés.

## 2 ter. Revue UX (sur demande)

La revue UX est **toujours à la demande de l'utilisateur**, jamais lancée d'office. Elle s'utilise en général **après la première maquette HTML livrée** (contrôle §2 passé, table règle → écran remise). Pour un Bug ou un Incident, ne pas la proposer, sauf demande.

1. **Rappel unique** : à la fin de la réponse qui livre la première maquette HTML d'un PBI (§6), rappeler en une ligne qu'une revue UX est possible (légère : contrôles automatiques ; complète : 10 critères, 3 écrans par passe). Si l'utilisateur ne la veut pas, le noter au registre (« refus ») et ne plus la reproposer. Si une revue a déjà été faite sur ce prototype, ne pas la reproposer sauf écran nouveau.
2. **Charger `wizydiag-revue-ux`** en **mode intégré** (§0 de ce skill) : il reprend le cadrage du ticket et du registre, lit le prototype, ne pose que les questions manquantes. Il ne redit pas les contrôles de `controle_html.py`.
3. **Corrections présentées d'abord en liste** : l'utilisateur choisit celles à appliquer ; rien n'est modifié avant sa réponse. Ne corriger que les écrans concernés.
4. Les recommandations qui changent une règle ou ajoutent un écran sont des **écarts** : ajoutés au registre, à trancher via `wizydiag-coherence-maquette-ticket`, jamais appliqués au ticket (aucun ticket n'est proposé par la revue dans ce mode).
5. Après les corrections appliquées : mettre à jour la table règle → écran **sur les écrans modifiés seulement** (§2 bis), relancer `controle_html.py` si le HTML a changé, et inscrire au registre « revue UX faite — score ».
6. Économie de crédits : Sonnet pour la revue complète ; la version légère (scripts seuls) peut se faire avec un modèle plus économe, à proposer à l'utilisateur.

## Icônes (source : Figma Design 2026, page ② Icônes)

Les vrais dessins sont dans `assets/icones.svg` (≈ 426 `<symbol>`, un par icône) ; la liste des noms est dans `references/icones-index.md`. Pourquoi : le HTML est créé sans accès au Figma, donc sans cette copie les icônes sont redessinées approximativement et ne ressemblent plus au produit.

**Correspondance des noms** : dans le Figma, l'icône s'appelle `icône/<nom>` ; dans `icones.svg`, l'identifiant du symbole porte un préfixe de catégorie (exemple : `icône/cloud-off-outline` = `nav-cloud-off-outline`). L'index `references/icones-index.md` donne les deux noms côte à côte : s'y fier, ne pas déduire un nom.

Procédure à chaque maquette :
1. Lister les icônes dont l'écran a besoin, puis chercher chacune : `python3 scripts/icone.py --cherche <mot>` (ou grep dans l'index). Prendre le nom exact, pas un « équivalent ».
2. Récupérer les symboles : `python3 scripts/icone.py nom1 nom2 …` et coller le résultat dans un `<svg style="display:none">` en tête du HTML (seulement ceux utilisés, pour garder le fichier léger).
3. Les utiliser par `<svg class="ic"><use href="#nom"/></svg>` ; la couleur vient de `currentColor` (`.ic{width:24px;height:24px;fill:currentColor}`, déjà présent dans `tokens.css`). Respecter le `viewBox` du symbole.
4. Icône absente (le script le signale) : ne pas la dessiner. La **proposer** à l'utilisateur (nom MDI sur pictogrammers.com/library/mdi/), attendre sa décision, et si validée, l'ajouter au Figma puis re-synchroniser. En attendant, laisser un repère visible « icône à valider ».
5. Plusieurs variantes proches (ex. `brush-variant-1`) : choisir celle utilisée dans le Figma de référence, en cas de doute demander.
6. **Icône `cloud` (nuage vert plein, état en ligne)** : absente de la copie locale à ce jour. La proposer pour ajout au Figma (MDI `cloud`) ; en attendant, repère « icône à valider ».

**Re-synchronisation** : à chaque fois que l'utilisateur indique que des icônes ont été modifiées ou ajoutées dans le Figma (ou si un Figma plus récent semble différer), suivre `references/resync-icones.md` pour regénérer `assets/icones.svg` et l'index, puis annoncer ce qui a changé. Proposer cette mise à jour avant de commencer une nouvelle série de maquettes si elle n'a pas été faite récemment.

## 3. Règles d'ergonomie (apprises des maquettes précédentes)

Le code couleur de base (bleu navigation, jaune, vert, rouge) et l'état réseau sont dans `wizydiag-ecran-ds2026` (§2 bis, §3 bis, §4). Ci-dessous, seulement ce qui s'y ajoute. La vérification de ces règles sur un prototype fini se fait par la revue UX (§2 ter), sur demande.

- Usage **terrain**, utilisateurs qui lisent peu : du visuel, de la couleur, **boutons avec pictogramme**.
- **Pas de mur de tuiles** : préférer une **liste** où tout est visible sans déplier.
- Quand une card contient trop de choses : la découper en **sous-onglets** (modèle du Reste à faire de l'amiante : Pièces / Ouvrages / Actions / ZPSO).
- Pas de glisser-déposer pour réordonner : sélection puis flèches.
- Pas de barre de progression sous des lignes : un **compteur rond**.
- Un champ **modifiable** est en **gris clair** ; une valeur dans un champ noir n'est pas lisible.
- Champ date : toujours un bouton **calendrier** (mois/année avec flèches, jours Lun→Dim).
- Boutons spécifiques : « Annuler » texte et contour rouges ; croix de pop-up fond rouge ; poubelle rouge (grisée si l'élément est obligatoire). Boutons « À analyser » noirs. « Impossibilité technique » orange, picto Cancel, texte blanc. Bouton « Modèles » violet, « Décrire » jaune.
- Bascule mode liste / mode plan : boutons à icône tout à gauche de l'écran.
- Une fiche (prélèvement, besoin…) a des boutons **Annuler** et **Valider** pour la fermer (gabarit E).
- Alertes non bloquantes avec **justification** plutôt que blocage.
- Le menu latéral n'est **pas replié** sur tablette. Menu 3 traits = bascule entre prestations ; « Pré-diag » renvoie toujours vers l'onglet Fiche.
- Boutons de nature différente = couleurs différentes ; garder les boutons déjà développés (ne pas toucher aux écrans déjà en développement, ajouter seulement).
- Quand une ergonomie est jugée complexe pour un opérateur : **proposer** une version plus simple (et non seulement reprendre l'existant), la décision revenant à l'utilisateur.

## 4. Conversion Figma

**Quand** : seulement après validation du HTML **et** après le refinement du ticket (verdict ✅ dans le flux), pour éviter les allers-retours : une règle qui change au refinement modifie l'écran avant la conversion, pas après. Si l'utilisateur la demande plus tôt, le faire, en rappelant en une ligne le risque de reprise. La conversion **ne change pas les règles** : elle ne redéclenche pas de revue de cohérence, seulement un contrôle visuel de fidélité au HTML validé. Convertir uniquement les écrans validés.

1. Suivre la procédure de `wizydiag-ecran-ds2026` §5 (bibliothèque « Design 2026 — WizyDiag » `hBqPJPVyzOgG7TfoGLCVgR`, gabarit validé au cadrage, jetons, styles de texte). Si ce skill n'est pas disponible dans la session, le dire en une ligne et demander à l'utilisateur comment procéder (ne pas improviser les gabarits et les jetons).
2. Maquette **construite avec composants et variables**, jamais un rendu à plat ; instances des composants (Button avec sa propriété Picto, Chips, Input…).
3. Un fichier Figma par prestation ou par lot, dans l'équipe « Design », nom `WizyDiag — <Prestation> 2026`.
4. Vérifier chaque écran par **une capture de contrôle** : texte tronqué, chevauchements, contenu sous la réserve basse, aucun bouton d'action en bleu de navigation.
5. Rappeler si besoin que la bibliothèque doit être publiée manuellement dans Figma pour l'import inter-fichiers.
6. **Droits Figma** : l'écriture dans Figma demande un siège avec droits d'édition et un quota d'appels suffisant. Si l'outil Figma répond par une limite d'appels ou un refus d'écriture, **ne pas réessayer en boucle** : le dire en une ligne et proposer un pas-à-pas manuel à l'utilisateur.
7. Remettre au flux le **lien Figma** : le coach l'ajoute au bloc 2 du ticket (maquettes) par un delta minimal.

## 5. Connaissance métier WizyDiag à réutiliser

**Pré-diag (socle commun)** : le détail des six onglets et leurs règles est dans `wizydiag-ecran-ds2026` §3 ter (copie unique). À retenir ici : les informations du bien sont dans Informations, jamais dans Description ; « Importer un plan » est dans l'onglet Description, l'import de fond de carte se fait dans l'éditeur après « Ouvrir l'éditeur ».

**Prestations** : Enrobés renommés « Infrastructures de transport ». La règle « une seule prestation d'une même famille à phases par intervention » est détaillée dans ds2026 §3 ter (onglet Liste des prestations).

**Enrobés / HAP** : onglet Investigation (sous-onglets Besoins / Repérage), ZPSO créées automatiquement selon catégorie et caractéristiques de la carotte, une couche = une ZPSO, carottage systématique, nombre de prélèvements selon NF X 46-102 (tableau A.1) avec alerte non bloquante, deux rapports (Amiante et HAP), HAP seul = vérifier la présence d'amiante avant, boutons de type d'analyse Amiante rouge / HAP gris foncé, dessin de carotte coloré par résultat.

**Mode liste (Description)** : numéro d'espace « Esp 0.1 » (nom d'usage entre parenthèses, numéro jamais modifié), états de visite par cadenas (Partielle / Non visitée avec justification prédéfinie), pièces modèles pré-équipées, ouvrages en mode simplifié par défaut puis détaillé, pièces proposées issues de l'Excel Paramétrage Wizy descriptif 2026, demande d'ajout au listing validée par les administrateurs.

**BdC laboratoire / cartons** : 1 carton = plusieurs BdC ; flux CONSTITUER → AIGUILLER → EXPÉDIER → SUIVRE ; le labo confirme la réception par BdC via l'API ; BT = bon de transport produit par micro-service ; pas de saisie du n° de suivi ; écran 1380 × 872 ; contrainte COFRAC ; 8 profils de droits (Opérateur, CP Agence, CP National, Assistantes, Gestionnaire, Administrateur, SAV).

**CnPlan** (description dans le plan) : a son **propre style** d'écran (pop-up de saisie, « Affectation groupée » par étapes) — **ne pas lui appliquer le DS 2026** ni ses gabarits.

## 6. Fin de réponse

Terminer par : ce qui est livré, la **table règle → écran**, les **écarts ajoutés au registre**, **toutes les questions et décisions en attente** (aucune décision prise sans l'utilisateur), et le prochain pas logique (cohérence, puis refinement, puis Figma si demandée). Après la **première maquette HTML d'un PBI**, ajouter en une ligne le rappel de la revue UX sur demande (§2 ter), sauf refus déjà noté au registre. Rester sobre : ne pas refaire tout le prototype quand une correction locale suffit (modifier l'écran concerné seulement) afin de limiter la consommation de crédits. Proposer en une ligne une idée d'amélioration ou d'automatisation pour la prochaine maquette.

## Scripts du skill (dossier `scripts/`)

- `icone.py` : recherche et extraction des icônes (voir « Icônes »).
- `gen_tokens.py` : génère `tokens.css` depuis les jetons du DS 2026 (la table des jetons est dans le script : la mettre à jour quand le Figma change, puis relancer).
- `controle_html.py` : contrôle du prototype avant livraison (§2).
- `table_regle_ecran.py` : table règle → écran (§2 bis).

Si l'un de ces fichiers est absent du dossier du skill, le dire en une ligne à l'utilisateur et faire le contrôle à la main plutôt que d'improviser un script.
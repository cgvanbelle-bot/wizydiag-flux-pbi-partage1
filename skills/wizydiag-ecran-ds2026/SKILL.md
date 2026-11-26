---
name: "wizydiag-ecran-ds2026"
description: "Générer ou faire évoluer un écran WizyDiag dans Figma conforme au Design System 2026 : prestation à onglets, pré-diag (fiche d'intervention), liste/tableau de gestion, formulaire de saisie, vue plan ou pop-up/fiche. Pour une demande issue d'un ticket ou d'un prototype, passer d'abord par wizydiag-maquette."
---

# Générateur d'écran WizyDiag — Design System 2026

À utiliser dès qu'il faut maquetter un écran WizyDiag dans Figma : nouvelle prestation, évolution métier ou technique, nouveau module. **Ne jamais redessiner un écran de zéro** : partir d'un gabarit, remplacer le contenu.

**Garde-fou — place dans le flux.** Ce skill est la **copie unique** du Design System 2026 (jetons, coquille d'intervention, code couleur, pré-diag, gabarits) et le skill de **construction Figma**. Si la demande vient d'un ticket ou d'un prototype (nouvel écran à concevoir, refonte d'onglet, parcours), passer d'abord par `wizydiag-maquette` : cadrage, prototype HTML, cohérence, refinement, et seulement ensuite la conversion Figma ici. `wizydiag-maquette` charge aussi ce skill en lecture seule pour y prendre jetons et coquille. Ce skill ne rédige ni ne modifie jamais le texte d'un ticket.

**CnPlan** (description dans le plan) a son **propre style** : ne pas lui appliquer ce Design System ni ses gabarits.

## 0. Ce qu'il faut savoir avant de construire

Ne poser **que ce qui manque** : reprendre d'abord le registre des décisions du flux et la conversation (gabarit déjà validé, prestation, onglets, fichier cible). Ne jamais reposer une question déjà tranchée. Questions éventuelles, en un seul tour :
- Quel **gabarit** (A / B / C / D / E — voir §3), s'il n'est pas déjà au registre. Le **proposer avec une justification en une ligne**, attendre la validation de l'utilisateur, puis l'inscrire au registre des décisions.
- Le **nom de la prestation ou du module**, et les **onglets d'étape** ou les **colonnes** attendus.
- Pour une nouvelle prestation : son **pictogramme** (dossier SharePoint « Wizy Sims ») et ce qui change dans le **pré-diag** (§3 ter) par rapport au socle commun.
- Le **fichier cible** : un fichier Figma par prestation ou par lot (convention retenue). Si le fichier n'existe pas, le créer dans l'équipe Figma **« Design »** (`planKey: team::1648965104105881796`) sous le nom `WizyDiag — <Prestation> 2026`, après accord de l'utilisateur.

**Si la réponse ne vient pas : attendre le choix de l'utilisateur.** Aucun gabarit ni fichier n'est choisi par défaut. On peut préparer ce qui ne dépend pas du choix (lecture du ticket, liste des écrans) et poser la question.

## 1. Références du design system

Bibliothèque : **« Design 2026 — WizyDiag »**, `fileKey hBqPJPVyzOgG7TfoGLCVgR`.
Pages : `0:1` ① Fondations · `1:2` ② Icônes · `1:3` ③ Composants · `1:4` ④ Navigation · `33:2` ⑤ Gabarits.

**Gabarits de référence (page ⑤)** — les cloner plutôt que les reconstruire :
| Gabarit | nodeId |
|---|---|
| A — Écran de prestation (onglets) | `33:3` |
| B — Liste / tableau de gestion | `34:27` |
| C — Formulaire de saisie | `37:216` |
| D — Vue plan | `38:239` |
| E — Pop-up / fiche / modale | à créer (nodeId à renseigner ici une fois créé) |

**Composants (nodeId dans la bibliothèque / clé publiée)**
| Composant | nodeId | clé |
|---|---|---|
| Button (set) | `5:34` | `dc9c061d711881706e27f1994bd80bdaa1165671` |
| Chips (set) | `5:71` | `6ba2a2afdfbe6ca340a97964920adf3b6d0843f7` |
| Input (set) | `6:12` | `55cebac1fee37e35583a9f018f02c57624b960fe` |
| checkbox (set) | `6:16` | `33f3bdb0739350736a9b962e6543827498f262ff` |
| onglet tab (set) | `6:23` | `f77007401c0e2bd137621180d6b2661ae794c737` |
| Bandeau (set) | `6:36` | `c478cffc699c075411420367e429696815ec3686` |
| menu/item (set) | `3:33` | `9259221195a040ef2999fcfc8f6a70a80e36524e` |
| menu/principal | `4:8` | `7c3c3a62358f1dfa41654c77bf6b4886349698e4` |
| topbar/module | `4:129` | `58cd8d89055f0e6bdbd6ea81bf735ff24a4d60a7` |

Noms de variantes exacts : `Color=<famille>, Type=Default|Border, State=Default` (Button, Chips) · `type=text|select, state=Default, aspect=light` (Input) · `statut=True|False, aspect=light` (checkbox) · `State=actif|inactif|disabled` (onglet tab) · `Ton=information|warning|error|success` (Bandeau).
Familles de couleur : `primary, actions, validation, danger, warning, informations, violet, gray-light, gray-dark, navigation`.

**Icônes** : la page ② contient des composants nommés `icône/<nom>` (dashboard, interventions, microscope, biens, commandes, rapports, contacts, employes, agences, cofracs, documents, livrables, commentaires, reglages, chevron-left, floor-plan, file-check, cog, eyedropper, list-box, comment-multiple, card-text, script, map-search, eye, lock, check, exclamation-thick, cloud-check-variant, cloud-off-outline, layers, cursor-default, image-filter-center-focus, magnify-plus-outline, magnify-minus-outline, filter-variant, menu).
- **Source unique des dessins : `assets/icones.svg` et `references/icones-index.md` du skill `wizydiag-maquette`** (≈ 426 symboles). Correspondance de noms : Figma `icône/<nom>` = symbole `<catégorie>-<nom>` (exemple : `icône/cloud-off-outline` = `nav-cloud-off-outline`). L'index donne les deux noms côte à côte ; ne pas déduire un nom.
- **Icône hors des composants existants** : ne pas la dessiner. La chercher dans l'index, puis dans MDI (pictogrammers.com/library/mdi/) ; la **proposer** à l'utilisateur ; si validée, créer le composant `icône/<nom>` sur la page ② avec le tracé MDI officiel, puis demander la re-synchronisation de `assets/icones.svg` côté `wizydiag-maquette`.
- **Icône `cloud` (nuage vert plein, état en ligne)** : manquante à ce jour ; à ajouter après validation (MDI `cloud`).

## 2. Jetons (ne jamais écrire une couleur en dur)

Collection **Couleurs** (mode Clair) : `primary/{light #E4E9F8, medium #4575E0, principal #0B1F8F, dark #08135E, voile #E7E9F4}` · `navigation/{principal #009DFF, light #CCEBFF, dark #0077BF}` · `action/{light #FEF7C0, medium #FEF0A0, principal #FDE002, dark #7A6800}` · `violet/{light #EBD5F3, medium #CD87EB, principal #A242C7, dark #7B2D99}` · `information/{light #ECF1FC, medium #6E93E8, principal #4575E0, dark #1E264D, clair #D6E1F8}` · `gray/{ultraLight #F6F7F7, light #E3E7E6, medium #8A9391, principal #3B4544, dark #222A29}` · `white #FFFFFF` · `statut/{warning #FF8300, success #7FBD00, error #CC2A30, neutre #6E7A79, neutre-clair #D4D6D6, progression #FDE002}` et les paires `*-clair` / `*-encre` pour success, warning, error.
Collection **Espacements** : `espace/2..24`, `rayon/2,4,6,8,12,999`.

Styles de texte (Asap / Asap Condensed — attention : `SemiBold` sans espace, `Medium Italic` avec) : `Titre/1` 28/34 Cond Black · `Titre/2` 21/26 Cond Black · `Titre/3` 16/20 Cond Black · `Titre/4` 13/17 Cond SemiBold · `Étiquette/capitales` 11/14 Cond SemiBold · `Tableau/contenu` 12,5/17 Cond Regular · `Code/carton` 14/18 Cond Bold · `Paragraphe/normal` 12,5/18 Asap Regular · `Paragraphe/bold` 12,5/18 Asap SemiBold · `Paragraphe/xl bold` 14/20 Asap Bold · `Description/normal` 11/15 · `Description/italic` 11/15 Medium Italic · `Placeholder/normal` 11,5/16 · `Placeholder/bold` 11,5/16 · `Bouton/libellé` 13/18 Asap SemiBold.

(Pour un prototype HTML, reprendre ces mêmes noms de jetons en variables CSS. Automatisation proposée : un fichier `tokens.css` généré une fois depuis cette section.)

## 2 bis. Boutons de navigation — `navigation/principal #009DFF`

Le bleu **#009DFF** est la couleur réservée à la **navigation** : tout contrôle qui sert à se déplacer d'un élément à l'autre sans rien modifier.

- Fond `navigation/principal`, pictogramme et libellé en `white`, jamais de texte foncé dessus.
- Concerné : les paires de chevrons ‹ › de navigation entre éléments (matériau / pièce / niveau / bien précédent-suivant), les flèches de pagination d'un tableau, les boutons « retour » et « étape suivante » de pure navigation, le bouton **« Ouvrir l'éditeur »** (ouvre l'éditeur de plan, décision maintenue : bleu), l'entrée active de la barre latérale.
- Non concerné : les actions déclenchantes (jaune `action/principal`), les validations (vert `statut/success`), les actions destructrices (`statut/error`). Un bouton qui enregistre, valide ou déclenche un traitement n'est **jamais** bleu #009DFF.
- États : survol/pression `navigation/dark`, fond inactif `navigation/light` avec pictogramme `navigation/principal`, `disabled` en `gray/light` + pictogramme `gray/medium`.
- Gabarit visuel : bouton carré 44 × 48 pour les chevrons appairés (les deux collés, rayon 4 aux angles extérieurs seulement), pictogramme MDI `chevron-left` / `chevron-right` 24 px.
- Comme toute couleur, elle passe par la variable `navigation/*` — jamais `#009DFF` en dur. Si la famille `navigation` n'existe pas encore dans la collection Couleurs du fichier, la créer avant de l'utiliser.

## 3. Les cinq gabarits (1440 × 900 à 100 %)

Hauteurs de bandes, à respecter à l'identique :

**A — Écran de prestation à onglets** : coquille d'intervention décrite au §3 bis (barre de fenêtre 28 → rangée d'onglets 50 → progression 4 → barre de sous-onglets 44 → zone de contenu → réserve barre des tâches 48). **Pas de bandeau bleu foncé en tête, pas de barre d'actions en bas.** Exemple : un onglet de la prestation Amiante ou Enrobés.
*État du Figma* : le gabarit `33:3` (et donc C `37:216` et D `38:239`, qui reprennent la même coquille) porte encore l'ancienne coquille (bandeau 56, barre d'actions 64). **À corriger une fois pour toutes dans la bibliothèque** (mise à jour validée par l'utilisateur). Tant que ce n'est pas fait, après clonage remplacer la coquille par celle du §3 bis ; une fois fait, retirer cette consigne.

**B — Liste / tableau de gestion** : corps horizontal = menu/principal 236 (ou 64 replié) + colonne module ; colonne = topbar/module 64 → barre de filtres 56 → tableau (entête 38, ligne 42, pied 44) ; puis réserve 48 en pleine largeur sous le corps. Pagination du pied de tableau en boutons de navigation (§2 bis). Exemple : liste des interventions, des commandes, des biens.

**C — Formulaire de saisie** : même coquille que A ; sections en cartes (rayon 8, fond white, bordure gray/light, padding 14), titre de section en Titre/4 primary, grille 2 colonnes, libellé de champ en Étiquette/capitales gray/medium au-dessus du contrôle. Dernière section en `layoutSizingVertical = FILL`. Exemple : Informations du bien.

**D — Vue plan** : même coquille que A, zone de contenu en HORIZONTAL sans padding ; rail/outils 56 à gauche (liste, plan, zoom +, zoom −, recentrage) ; colonne plan = navigation bien / niveaux en onglets / pièce 44 → canevas de plan (FILL) → état de visite 72. Les chevrons ‹ › de passage d'un élément au suivant sont des boutons de navigation `navigation/principal` (§2 bis), alignés à droite de la barre de navigation bien/pièce. Pas de barre d'actions : le bandeau bas la remplace.

**E — Pop-up / fiche / modale** (à créer dans la page ⑤ puis renseigner son nodeId au §1). Trois variantes :
- **E1 — Pop-up de saisie** : fenêtre centrée au-dessus de l'écran voilé (`primary/voile`), titre Titre/3, croix de fermeture en **fond rouge** `statut/error`, champs comme en C, pied avec **Annuler** (texte et contour rouges) et **Valider** (vert `statut/success`).
- **E2 — Fiche avec Annuler / Valider** (prélèvement, besoin…) : fiche ouverte sur l'écran, même pied Annuler / Valider qui la ferme.
- **E3 — Modale de confirmation** : titre, message court, deux boutons (action destructrice en rouge, retour discret).
La coquille d'intervention reste visible derrière ; réserve 48 respectée ; aucun bouton d'action en bleu de navigation. Ne s'applique pas à CnPlan (style propre).

## 3 bis. Coquille d'une intervention (pré-diag et prestations)

Commune à tous les écrans d'une intervention. De haut en bas :

1. **Barre de fenêtre 28** (`primary/medium`) : icône + « WizyDiag » à gauche, réduire / agrandir / fermer à droite. Elle remplace l'ancien bandeau bleu foncé.
2. **Rangée d'onglets 50** (fond `white`) :
   - à gauche le **logo WizyDiag** (hexagone bleu à loupe, 40 px), puis les onglets (pictogramme au-dessus du libellé, pastille d'état « ! » orange ou ✔ verte) ;
   - à droite, sur la même rangée : le **nom de l'écran** (« Fiche intervention » ou nom de la prestation) avec la **référence en dessous**, puis l'**état réseau**, puis le **menu 3 traits**.
   - **État réseau (copie unique)** : **nuage vert plein** (`statut/success`, icône MDI `cloud`) en ligne, **nuage barré rouge** (`statut/error`, icône `cloud-off-outline`) hors ligne. Pas de libellé « EN LIGNE ».
3. **Progression 4** (jaune).
4. **Barre de sous-onglets 44** (`primary/principal`) : sous-onglets à gauche ; à droite les actions contextuelles de l'écran, les icônes personnes et aide, puis la **paire de chevrons ‹ ›** `navigation/principal`.
   - Les chevrons passent au sous-onglet suivant, puis à l'onglet suivant. **C'est la seule navigation entre onglets : aucune barre d'actions en bas d'écran.**
   - Les boutons d'action d'un écran (enregistrer, générer…) se placent dans cette barre ou dans le contenu, jamais dans une bande basse.
5. **Zone de contenu**, puis **réserve 48**.

**Menu 3 traits = bascule entre prestations.** Il ouvre une colonne de 76 px à droite, sous la rangée d'onglets, qui **pousse** le contenu et la barre de sous-onglets (les chevrons restent visibles à sa gauche) :
- première entrée **« Pré-diag »** (icône presse-papiers) : renvoie **toujours vers l'onglet Fiche** ;
- puis une entrée par prestation de l'intervention, avec son **pictogramme** (40 px) et son libellé court ; elle rouvre la prestation sur le dernier onglet consulté ;
- entrée en cours : fond `gray/light` + liseré gauche 4 px `primary/principal` (pas de bleu navigation) ;
- un nouvel appui sur le menu referme la colonne.

Pictogrammes de prestation : PNG du dossier SharePoint **« Wizy Sims »** (`CN Plan/CNDIAG/Icone maquettes/Pictos Wizy prestation Version Sims/Wizy Sims`, un sous-dossier par famille ; autres familles dans `Paramétrage Wizy/Pictos presta Wizy_Sims/Base <famille>`). Ne pas inventer de pictogramme : s'il manque, le demander.

## 3 ter. Pré-diag (fiche d'intervention) — copie unique

Le pré-diag est le socle commun à toutes les prestations d'une intervention. Titre de l'écran : « Fiche intervention ». Six onglets, **dans cet ordre** :

`Fiche` → `Informations` → `Documents` → `Description` → `Programmes travaux` → `Liste des prestations`

Pour une nouvelle prestation, reprendre ces écrans tels quels et n'adapter que ce qui est signalé « à adapter ».

**1. Fiche** — écran en **1/3 – 2/3**.
- Colonne 1/3 : carte intervention **compacte** (référence + date à gauche, bouton rouge « Intervention non réalisée » et commentaire à droite, sur une ligne ; en dessous, adresses « RDV sur le lieu de l'intervention » et « Bien principal » **côte à côte** ; « Contact entrée » sur une ligne) ; deux zones d'image (image du bien, image aérienne) ; « Synchroniser volumes patrimoine ».
- Colonne 2/3 : « Exigence de plan* » en tuiles (Sans descriptif, Liste, Croquis, Plan ; les niveaux non autorisés par la prestation sont grisés) ; carte « Liste des prestations » (même liste que l'onglet 6) ; bandeau warning « Pensez à valider les présences » ; carte **« Description des travaux envisagés* »** ; cartes contacts (Propriétaire, Donneur d'ordres) avec « Présent ce jour » ✔/✘, et « Ajouter un contact ».
- « Démarrer » reste grisé tant que les présences ne sont pas renseignées.

**2. Informations** — sous-onglets « Bien principal » et « Bien(s) annexe(s) ». Toutes les informations du bien sont ici, jamais dans Description : désignation, type de bien en tuiles, adresse, référence client, numéro de lot, référence cadastrale, coordonnées GPS, surface, propriétaire. « Enregistrer » en vert, « Annuler » discret. *À adapter* : type de bien présélectionné et champs propres au type d'ouvrage.

**3. Documents** — liste par catégorie à gauche, détail du document à droite. Pour chaque document :
- « Document présenté » ✔/✘ ;
- si présenté : **date du document, auteur, référence**, tous obligatoires ;
- si **obligatoire et non présenté** : bandeau warning + **justification de l'absence** obligatoire ; si facultatif et non présenté : rien de plus ;
- poubelle **grisée et inactive** pour un document obligatoire, **rouge et active** sinon ;
- état dans la liste : « ! » orange à compléter, ✔ complet, ✘ absent.
- L'onglet **« Validation docs »** d'une prestation est **le même écran avec, en plus, les points de contrôle** ✔/✘, affichés une fois le document présenté. Les réponses sont partagées entre les deux onglets.

**4. Description** — sert à **réaliser les plans et créer les espaces qui délimitent les investigations**. Sous-onglet « Bien principal ».
- Rail gauche : vue Liste / vue Plan, recentrage, zoom.
- Barre d'outils : puces de niveau, puis à droite **« Importer un plan »** (secondaire) et **« Ouvrir l'éditeur »** (`navigation/principal`, il ouvre l'éditeur de plan ; ancien libellé « Ouvrir le plan »).
- Centre : le plan ; droite : nom du niveau + crayon, liste des espaces avec cadenas, surface ou « Étiquette », renommer, supprimer ; en pied « Créer un espace » (jaune) et la bascule « Sans description ».
- **L'import d'un fond de carte se fait dans l'éditeur de plan**, après « Ouvrir l'éditeur », jamais depuis l'onglet. Barre de l'éditeur : Sélection, Espace, Étiquette, Mesurer, Caler, Importer / Remplacer le fond, opacité, Fermer.
- Espace sélectionné : `primary/light` + contour `primary/principal` (pas de bleu navigation).
- Les espaces alimentent ensuite le périmètre et la localisation des investigations de la prestation.
- *À adapter* : la notion de niveau (étages d'un bâtiment, sections de route…).

**5. Programmes travaux** — sous-onglets **« Programmes de travaux »** et **« DICT »**, **sans « Périmètres »** (le périmètre reste dans la prestation).
- Programmes : liste à gauche (recherche, « Ajouter un programme de travaux »), détail à droite (nom*, objectifs des travaux*, ensembles d'espaces, catégories d'ouvrage, analyses attendues, options). Même écran que le programme de travaux de la prestation amiante (Figma « Prestation amiante 21_11 », `fileKey Y7ZqV5B5NxTqLKzfT6A9H2`).
- « DICT » n'apparaît que si l'option « Soumis à la DICT » est activée dans un programme.
- Les données sont partagées avec l'onglet programme de la prestation.
- *À adapter* : ensembles d'espaces, catégories d'ouvrage et analyses propres à la prestation.

**6. Liste des prestations** — carte centrée : aide, « Ajouter une prestation » (bouton **secondaire**, pas bleu), messages bloquants en rouge (`statut/error`), puis une ligne par prestation : pictogramme, nom, état, « Démarrer » (jaune), commentaire, poubelle rouge.
- **Règle métier (copie unique), à vérifier pour chaque famille** : **une intervention ne contient qu'une seule prestation d'une même famille à phases** (exemple Enrobés : étude de situation, visite, terrain et validation sont des interventions distinctes) ; elle peut être complétée par des prestations d'une autre famille (Plomb, Amiante…). Dans « Ajouter une prestation », les choix interdits sont grisés avec l'explication.
- Les choix propres à une famille (Travaux / Démolition, meublé, occupé…) ne sont repris que s'ils s'appliquent.
- Cette liste alimente la colonne de bascule du menu 3 traits (§3 bis).

**États des onglets du pré-diag** : règle générale du §4 (« ! » orange / ✔ verte). Programmes travaux est incomplet tant qu'un programme ou la DICT l'est.

## 4. Règles non négociables

- **Deux navigations exclusives** : barre latérale hors prestation, onglets horizontaux pendant une prestation. Jamais les deux.
- **États d'onglet** : libellé orange `statut/warning` + « ! » tant qu'une information manque, coche verte `statut/success` une fois complété — y compris pour l'onglet actif. L'onglet actif porte un soulignement 3 px et un fond `information/light`.
- **Navigation entre onglets** : uniquement par les chevrons ‹ › à droite de la barre de sous-onglets (§3 bis). Pas de barre d'actions en bas pour passer d'un onglet à l'autre.
- **Un code couleur par intention (copie unique)** : bleu `navigation/principal #009DFF` = navigation (se déplacer), **jaune = action déclencheuse** (`action/principal` / `statut/progression`), **vert = validation intermédiaire**, rouge = destructif. Jamais l'inverse. La barre de progression reste jaune.
- **Réserve barre des tâches Windows** : bande 48 px en bas, aucun contenu utile dedans. Plancher défavorable 1280 × 800 (même ratio) — vérifier que rien d'essentiel ne sort de la zone sûre.
- Le menu latéral n'est **pas replié par défaut** sur tablette.
- Toute couleur et tout texte passent par une variable et un style — jamais de valeur en dur.

## 5. Procédure

1. `mcp__Figma__get_figma_skill` sur `skill://figma/figma-use/SKILL.md` (obligatoire avant tout `use_figma`).
2. Fichier cible : le créer si besoin (`create_new_file`, équipe Design) ou reprendre son `fileKey`.
3. **Si la bibliothèque Design 2026 est publiée et rattachée au fichier** : `importComponentSetByKeyAsync` / `importVariableByKeyAsync` / `importStyleByKeyAsync` avec les clés du §1-2, puis assembler des instances.
   **Sinon** (cas actuel tant qu'elle n'est pas publiée) : travailler dans la page ⑤ Gabarits de la bibliothèque, ou lancer le plugin Figma *WizyDiag — Générateur d'écran* (id `3c30da84-7823-4a9f-9282-eb2f138c67f9`) qui redessine les mêmes jetons localement. Rappeler à l'utilisateur que la publication de la bibliothèque se fait manuellement dans Figma.
4. Cloner le gabarit validé (`node.clone()`), le renommer, **vider la `zone de contenu`** et la remplir — ne jamais toucher à la réserve. Pour un écran d'intervention (gabarits A, C, D, E), vérifier que la coquille est celle du §3 bis (cf. état du Figma au §3).
   Pour une nouvelle prestation, commencer par les six écrans du pré-diag (§3 ter), puis les onglets de la prestation.
5. Travailler par petites étapes (≤ 10 opérations par appel), retourner tous les ids créés.
6. Vérifier avec `await node.screenshot()` ou `get_screenshot` : texte tronqué, chevauchement, contraste, contenu passant sous la réserve, qu'aucun bouton d'action n'a été colorié en bleu de navigation, et qu'aucune barre d'actions basse ni bandeau bleu foncé n'est resté.

## 6. Pièges rencontrés

- `figma.createAutoLayout`, `node.query`, `node.set`, `node.screenshot`, `node.placeholder` n'existent **que** dans `use_figma` — interdits dans le code d'un plugin Figma.
- Une frame créée par `createAutoLayout` a un **fond blanc par défaut** : mettre `fills = []` pour les conteneurs transparents.
- `setBoundVariableForPaint` avec une variable inexistante renvoie la peinture noire sans erreur : vérifier que le nom de variable existe (il n'y a **pas** de famille `secondary` — le jaune est dans `action` et `statut/progression`, le bleu de navigation dans `navigation`).
- `appendChild` dans un nœud situé à l'intérieur d'une instance échoue : vérifier l'id du parent.
- Charger les polices Asap avant toute écriture de texte.
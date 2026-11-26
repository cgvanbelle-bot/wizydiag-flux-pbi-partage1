# Grille d'évaluation UX — WizyDiag

Sources : critères ergonomiques de Bastien & Scapin, heuristiques de Nielsen, RGAA 4 / WCAG 2.1 (niveau AA), adaptés à un logiciel métier de diagnostic immobilier.

## Critères

### C1 — Guidage
L'utilisateur sait où il est, ce qu'il peut faire et ce qui va se passer.
- Titre d'écran / fil d'Ariane, étape courante d'un parcours visible.
- Action principale identifiable en moins de 3 s (un seul bouton primaire par zone).
- Regroupement visuel des champs liés, hiérarchie typographique nette.
- Retour immédiat après action (confirmation, chargement, état changé).

### C2 — Charge de travail
Minimiser lectures, clics, saisies et mémorisation.
- Valeurs par défaut pertinentes, pré-remplissage depuis les données connues.
- Pas de ressaisie d'une information déjà fournie ailleurs.
- Nombre de clics de la tâche principale ; listes longues filtrables.
- Densité adaptée : ni écran surchargé, ni information dispersée sur plusieurs écrans.

### C3 — Contrôle utilisateur
L'utilisateur garde la main.
- Annuler / revenir en arrière, brouillon, sortie sans perte.
- Pas d'action destructive sans confirmation ; actions longues interruptibles.
- L'utilisateur choisit le rythme (pas de validation automatique surprise).

### C4 — Adaptabilité (terrain)
Adapté au support et au contexte d'usage.
- Tablette : cibles tactiles ≥ 44 × 44 px, espacement suffisant, saisie au pouce.
- Lisibilité en extérieur (contrastes forts), usage d'une main si mobilité.
- Mode hors ligne : ce qui est disponible, ce qui sera synchronisé, signalé clairement.
- Raccourcis ou saisie rapide pour les utilisateurs experts.

### C5 — Gestion des erreurs
Prévenir, signaler, aider à corriger.
- Contrôles de saisie au plus tôt (format, obligatoire, cohérence).
- Message d'erreur près du champ, qui dit quoi faire (pas seulement « erreur »).
- Champs obligatoires signalés avant la soumission.
- La saisie n'est pas perdue après une erreur.

### C6 — Homogénéité
Même chose = même apparence = même place.
- Position constante des boutons (Valider, Annuler), des filtres, des actions de ligne.
- Mêmes composants pour les mêmes usages ; cohérence avec les écrans WizyDiag voisins et le design system.
- Terminologie identique d'un écran à l'autre.

### C7 — Signifiance des libellés
Libellés, icônes et codes compris sans ambiguïté.
- Libellés de boutons = verbes d'action (« Enregistrer le prélèvement », pas « OK »).
- Icônes accompagnées d'un libellé ou d'une infobulle si non universelles.
- Codes couleur doublés d'un texte ou d'une forme.
- Vocabulaire métier des utilisateurs (ne pas le pénaliser).

### C8 — Compatibilité métier
L'interface suit le déroulement réel du travail.
- Ordre des écrans / champs = ordre des opérations sur le terrain ou au bureau.
- Données présentées dans le format attendu (unités, références normatives, nomenclatures).
- Cohérence avec les livrables produits (rapport, bon de commande labo…).

### C9 — Accessibilité (RGAA / WCAG AA)
- Contraste texte ≥ 4,5:1 (≥ 3:1 pour grand texte et composants).
- Information non portée par la seule couleur.
- Champs avec libellé associé ; images informatives avec alternative.
- Ordre de tabulation logique, focus visible (maquette HTML).
- Taille de texte ≥ 14 px sur tablette.

### C10 — États et cas limites
La maquette prévoit les situations hors chemin nominal.
- État vide (aucune donnée), chargement, erreur réseau, hors ligne.
- Listes très longues, textes très longs, valeurs extrêmes.
- Droits restreints (élément masqué ou désactivé, et pourquoi).
- Données historiques / reprise.

## Évaluation d'un critère
- `ok` : conforme, aucun problème de gravité ≥ 2.
- `partiel` : au moins un problème de gravité 2, ou plusieurs de gravité 1.
- `absent` : au moins un problème de gravité ≥ 3, ou critère ignoré par la maquette.
- `na` : sans objet pour ce périmètre (justifier en quelques mots).

## Échelle de gravité (Nielsen)
- **0** — Pas un problème d'utilisabilité.
- **1** — Cosmétique : à corriger si le temps le permet.
- **2** — Mineur : gêne, ralentit, faible priorité.
- **3** — Majeur : erreur probable ou forte perte de temps, à corriger avant développement.
- **4** — Bloquant : la tâche ne peut pas aboutir ou risque de donnée fausse / perdue.

Pondérer par **fréquence** (tâche quotidienne vs exceptionnelle) et **impact** (donnée réglementaire, rapport livré au client).

## Effort
- **S** : correction de maquette ou libellé, < ½ j.
- **M** : réorganisation d'écran ou nouveau composant, ½ à 3 j.
- **L** : refonte de parcours, nouvelle règle de gestion, > 3 j.

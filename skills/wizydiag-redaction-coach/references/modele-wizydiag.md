# Modèle de processus WizyDiag (Azure DevOps, org ACEnv) — relevé du 14/09/2026

Vérité vivante : `ado.py types`, `ado.py areas`, `ado.py iterations`, `ado.py tree`. Ce fichier sert de repère ; en cas d'écart, la sortie du script fait foi.

## Hiérarchie et types

```
Epic  (une prestation ou un domaine transverse : « Prestation Gaz », « Général », « Tableau de bord »…)
└─ Feature  (une étape fonctionnelle, nommée « F0x - … » : « F04 - Périmètres », « F19 - Rapport - Aperçu Rapport »)
   └─ Product Backlog Item (US / évolution)   Bug (anomalie)   Incident (production)
      └─ Task
```

- Un **Bug** ou un **Incident** peut aussi être rattaché directement au PBI concerné ou à l'Epic si aucune Feature ne convient.
- Les prestations Amiante Travaux / Santé partagent le même moteur ; le découpage se fait par Epic.
- États usuels : `New` → `To Do` → `Committed` → `In Progress` → `Ready to test` → `Done`. PBI : états amont `Design`, `Validation métier`, `Critères acceptance`, `Refinement`, `Chiffrage`, et `Attente PO`. Ne jamais utiliser `Removed`.

## Types autorisés en écriture et champs

| Type | Obligatoires à la création | Champs habituels |
|---|---|---|
| **Incident** | Titre, **Severity**, **Custom.OrigineIncident** (`SAV (Support)` par défaut, ou `TERRAIN (techniciens)`) | Repro Steps, Description, Acceptance Criteria (résultat attendu), Area Path, `Custom.foundinBuild`, Priority, Tags |
| **Bug** | Titre, **Severity** | Repro Steps, Description, Acceptance Criteria, Area Path, Iteration Path, Priority, Target Version, Tags |
| **Product Backlog Item** | Titre, Priority (défaut 2), Value Area (défaut Business) | Description (BF-x), Acceptance Criteria (TA-x), Valeur métier, Area Path, Target Version, Effort, Tags |
| **Feature** | Titre, Value Area | Description, Area Path, parent Epic |
| **Epic** | Titre, Priority, Value Area | Description, Area Path |

Valeurs autorisées :
- `Microsoft.VSTS.Common.Severity` : `1 - Bloquant` · `2 - Majeur` · `3 - Mineur`
- `Microsoft.VSTS.Common.Priority` : `1` · `2` · `3`
- `Custom.OrigineIncident` : `SAV (Support)` · `TERRAIN (techniciens)`
- `Custom.TargetVersion` : liste fermée (09/2026 : 5.28.0, 5.29.0, 5.30.0, 5.40.0, 5.50.0, 6.0.0, 6.1.0) — `ado.py types` pour la liste à jour
- Valeur métier (PBI, `Custom.1824a5f8-…`) : `1 - Indispensable` · `2 - Forte` · `3 - Faible`

Les cases DoR / DoD des PBI (booléens `Custom.…`) sont obligatoires mais ont une valeur par défaut : ne pas y toucher.

## Area Paths (prestation / module)

`WizyDiag\Général`, `\Prédiag`, `\Descriptif`, `\Tableau de bord`, `\Salesforce`, `\Rapport`, `\Comm Labo`, `\CN Map`, `\Tech – Amélioration continue`, `\Team Dev`, `\Team QA`,
`WizyDiag\Prestations\Diag {Amiante | Polluant | Electricite | Gaz | Plomb | CREP | Bois | Mesurage | Assainissement | Hap | CEE | Etat parasitaire | Termites}`,
sous-areas Amiante : `DAT DAD`, `DAPP`, `DAPP Liste B`, `DAPP Liste B RAT`, `Vente`, `DTA`, `Etat de Conservation`, `Amiante et HAP - Enrobés`.

Dans une spec, on peut écrire `"area": "Prestations\\Diag Gaz"` — le préfixe `WizyDiag\` est ajouté automatiquement.

## Iteration Paths

Sprints de 3 semaines nommés `WizyDiag\Sprint 0NN` (sprints passés sous `WizyDiag\Past Sprints\`). `ado.py sprint` donne le sprint courant. Par défaut, créer dans la racine `WizyDiag` (backlog) et laisser le PO planifier, sauf demande explicite.

## Epics de référence (ids stables, état 09/2026)

Prestations : Amiante Travaux 190 · Commun Amiante 1684 · Plomb Travaux 544 · CREP 545 · Bois 614 · Termites 622 · État parasitaire 899 · Assainissement 615 · Mesurage 616 · Gaz 618 · Polluant (Étude de situation 619 · Prélèvements 620 · Rapport final 621) · Enrobés Amiante & HAP 623.
Transverse : Authentification 575 · Général 624 · Descriptif 625 · Prédiag 626 · Salesforce 627 · Tableau de bord 628 · Commande Laboratoire 629.
Toujours confirmer avec `tree` : la liste bouge.

## Gabarits rédactionnels

**Titre** : `<Verbe ou symptôme> — <objet> — <contexte>` en ≤ 90 caractères. Ex. « Impossible d'ajouter un processus polluant depuis l'admin », « Type de construction "Autre" non repris dans le livrable Termites ».

**Incident / Bug — Repro Steps** (liste numérotée, une action par ligne) :
```
1. Se connecter à WizyDiag en tant que <rôle>
2. Ouvrir <module> > <écran>
3. <action>
4. <action déclenchante>
```
**Description** : contexte (prestation, environnement : Prod / Formation / Recette, build), comportement observé, impact (qui est bloqué, contournement éventuel).
**Acceptance Criteria** : comportement attendu, formulé comme une règle vérifiable (« Si … alors … »).
**Severity** : `1 - Bloquant` = pas de contournement, activité arrêtée · `2 - Majeur` = fonction dégradée avec contournement · `3 - Mineur` = cosmétique / confort.

**US (PBI) — Description** :
```
[BF-1] En tant que <utilisateur>, je veux <action>, afin de <valeur>.
Contexte : …
Règles métier : …
```
**Acceptance Criteria** :
```
[TA-1] Étant donné <contexte>, lorsque <action>, alors <résultat>.
[TA-2] …
```
Une US = un incrément testable indépendamment. Si le besoin décrit couvre plusieurs incréments, proposer un découpage en plusieurs PBI sous la même Feature (dry-run en lot, ≤ 20).

## Conventions d'équipe

- Tickets en français ; pas de données personnelles de clients finaux dans les tickets.
- Tags fréquents : nom de prestation (`Amiante`, `Plomb`, `Bois`…), `SAV`, `Prod`, `Reporté`, `Indispensable` / `Important` / `Secondaire`. Réutiliser l'existant, ne pas créer de nouveau tag sans demande.
- Ne pas fixer `Custom.TargetVersion` ni `Iteration Path` à la place du PO, sauf instruction.

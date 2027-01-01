# Données de l'Atlas — v1.0

## Provenance

Les exports sont produits à partir de l'objet `DATA` du fichier [docs/index.html](../docs/index.html). [corpus.json](corpus.json) contient l'intégralité de cet objet, sans perte de structure ni ajout documentaire. Le [script d'export](../scripts/exporter-donnees.py) régénère les exports et vérifie les principales relations entre tables.

Les CSV utilisent UTF-8, le séparateur virgule et les guillemets CSV standard. Dans un tableur, choisir l'import UTF-8 avec séparateur virgule. Les listes et objets imbriqués (références, sources, listes d'identifiants, etc.) sont conservés sous forme de JSON textuel. Une cellule vide signifie que la valeur est absente, nulle ou textuellement vide ; pour conserver cette distinction, se référer au JSON. La première ligne contient les noms des colonnes.

## Tables principales

| Fichier CSV | Lignes | Contenu / lien |
| --- | ---: | --- |
| [auteurs](csv/auteurs.csv) | 287 | Identifiant `id`, nom, année et texte-repère, notice, contexte géoculturel ; anciennes familles conservées comme champs historiques |
| [relations-auteurs](csv/relations-auteurs.csv) | 424 | `a`, `b` → auteurs ; type, commentaire et éventuelles sources |
| [aires-culturelles](csv/aires-culturelles.csv) | 7 | Espaces et contextes |
| [super-familles-traditions](csv/super-familles-traditions.csv) | 14 | Groupes de traditions |
| [traditions](csv/traditions.csv) | 87 | `id`, `groupId`, nature, définition et références |
| [rattachements-traditions](csv/rattachements-traditions.csv) | 249 | `authorId` et `traditionId` ; statut, justification et repères |
| [grands-domaines](csv/grands-domaines.csv) | 12 | Groupes de domaines |
| [sous-domaines](csv/sous-domaines.csv) | 75 | `id`, `groupId`, libellé |
| [rattachements-domaines](csv/rattachements-domaines.csv) | 618 | `authorId` et `domainId` ; justification et repère |
| [themes-concepts](csv/themes-concepts.csv) | 8 | Thèmes de regroupement |
| [concepts](csv/concepts.csv) | 53 | Trajectoires conceptuelles |
| [formulations-concepts](csv/formulations-concepts.csv) | 259 | `concept` → concept ; `authors` → auteurs ; année, terme, texte-repère et définition |
| [liens-auteurs-formulations](csv/liens-auteurs-formulations.csv) | 284 | Table d'association `stageId` / `authorId` |
| [relations-formulations](csv/relations-formulations.csv) | 230 | `a`, `b` → formulations |
| [articulations-concepts](csv/articulations-concepts.csv) | 96 | `a`, `b` → concepts |
| [positionnements-structures-actions-methodes](csv/positionnements-structures-actions-methodes.csv) | 215 | `id` → auteur, primat explicatif et méthode |
| [positionnements-echelles-temporalites-finalites](csv/positionnements-echelles-temporalites-finalites.csv) | 287 | Échelle, temporalité et finalités, justifications ; l'échelle et la temporalité sont renseignées pour 247 auteurs |
| [abstentions-epistemologiques](csv/abstentions-epistemologiques.csv) | 74 | Auteurs ayant au moins une absence motivée (72 méthodes, 40 échelles ; recouvrement) |
| [sources-epistemologiques](csv/sources-epistemologiques.csv) | 164 | Identifiant d'auteur et URL |
| [audit-positionnements](csv/audit-positionnements.csv) | 194 | Décisions de contrôle, avant/après, comparaisons, justification |
| [references-orientation](csv/references-orientation.csv) | 122 | Références générales d'orientation |
| [references-concepts](csv/references-concepts.csv) | 59 | Références d'orientation conceptuelle |

Les tables de références ne prétendent pas reproduire à elles seules la bibliographie consolidée affichée dans l'interface : d'autres références existent dans les champs des auteurs, rattachements, formulations, positions et relations.

## Codes de lecture

- Rattachements aux traditions : **A** attesté, **F** filiation documentée, **P** proximité théorique (non-affiliation).
- Relations d'auteurs : **F** filiation, **I** influence, **C** critique, **B** collaboration, **A** affinité, **O** antagonisme / controverse. Les trois derniers rapprochements (B, A et O) se lisent sans orientation ; F, I et C sont orientés.
- Relations entre formulations : **R** reprise explicite, **I** influence, **T** transformation, **C** critique, **V** voisinage analytique non orienté.
- Primat explicatif : 1 structures et rapports sociaux ; 2 plutôt structures/institutions ; 3 articulation structure–action ; 4 plutôt action/interactions ; 5 actions et raisons des acteurs.
- Méthodes : `quant` quantitative dominante ; `mixed` combinée ; `qual` qualitative dominante ; `theory` théorique/conceptuelle hors axe empirique.
- Échelles : `micro`, `meso`, `macro`, `multi` (multi-échelles).
- Temporalités : `situational` synchronie/processus proches ; `historical` transformations historiques ; `long` longue durée sociale ; `evolution` temps évolutif.
- Finalités : `interpret` décrire/comprendre ; `explain` expliquer ; `critical` critiquer/évaluer ; `design` prescrire/concevoir.

## Données historiques

Les fichiers du sous-dossier [historique](historique/) conservent les 30 anciennes familles de lecture, neuf anciennes super-familles et l'audit par ancienne famille. Ils ne sont pas la nomenclature actuelle des traditions. De même, les champs `family` et `secondaryFamilies` d'auteurs sont des traces de classifications de travail antérieures.

Pour interpréter les liens, positions et limites de traçabilité, consulter la [documentation de conception](../documentation/documentation-conception.md).

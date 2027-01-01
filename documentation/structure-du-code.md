# Structure technique de l'Atlas — v1.0

## Architecture

L'Atlas est une application web statique autonome, constituée d'un seul fichier : [docs/index.html](../docs/index.html). Ce fichier réunit le balisage HTML, les styles CSS, le corpus sous forme d'objet JavaScript `DATA` (JSON valide) et le code d'interaction. Aucun fichier JavaScript ou CSS externe n'est déclaré dans le document ; aucun serveur applicatif ni étape de compilation n'est nécessaire pour le publier.

| Partie | Rôle |
| --- | --- |
| HTML | Navigation principale, filtres, panneaux, pages de lecture et pied de page |
| CSS | Mise en page, styles, responsive design, visualisations et états de sélection |
| Premier bloc JavaScript | Corpus `DATA`, index et tables de correspondance, filtres, frise, notices, répertoires, réseau d'auteurs |
| Deuxième bloc JavaScript | Trajectoires conceptuelles, relations et notices de concepts |
| Troisième bloc JavaScript | Trois cartes épistémologiques, justifications, abstentions et audits |
| Quatrième bloc JavaScript | Bibliographie, cartes chronologiques des traditions et domaines, historique et parcours |

L'affichage des cartes repose notamment sur du SVG généré par le code. Les identifiants internes permettent de relier les auteurs, concepts, formulations, traditions et domaines. Les liens externes documentaires mènent à des références bibliographiques ; ils ne sont pas nécessaires au chargement du site.

L'historique de navigation est sauvegardé localement pour la session via `sessionStorage` (clé `atlas-sociales-parcours-v10`). Il n'y a pas d'API de données déclarée dans le fichier HTML.

## Principes de maintenance

1. Modifier et tester le corpus et les interactions à partir de `docs/index.html`, source de référence de cette publication.
2. Examiner les conséquences d'un changement d'identifiant sur les relations et rattachements.
3. Régénérer les exports via `python3 scripts/exporter-donnees.py`.
4. Consigner les modifications et leurs justifications dans le changelog et, si nécessaire, la documentation de conception.
5. Tester en navigateur les filtres, cartes et notices ; ne pas assimiler un contrôle technique à une validation documentaire ou scientifique.

Les fichiers CSV et JSON ne sont pas une deuxième source indépendante : ils sont des produits d'extraction de l'objet `DATA` embarqué. Ils ne sont pas chargés par l'application.

Voir [le dictionnaire des données](../donnees/README.md).

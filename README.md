# Atlas des sciences sociales

**Version 1.0 · Décembre 2026 · Atlas évolutif**

Cartographie analytique, non exhaustive, des sciences sociales : auteurs, courants et traditions intellectuelles, domaines de recherche, filiations et relations conceptuelles, positionnements épistémologiques.

**[Consulter l'Atlas interactif](https://matthieu-genty.github.io/atlas-sciences-sociales/)** (adresse de publication prévue sur GitHub Pages).

## Périmètre et usages

L'Atlas propose des parcours de lecture par chronologie, relation entre auteurs, trajectoire conceptuelle, tradition intellectuelle ou domaine de recherche, ainsi que trois cartes épistémologiques. Il est conçu comme un outil heuristique, pédagogique et exploratoire, et non comme une encyclopédie exhaustive ni une validation scientifique externe.

État du corpus v1.0 :

| Objet | Nombre |
| --- | ---: |
| Auteurs | 287 |
| Relations entre auteurs | 424 |
| Traditions intellectuelles | 87 |
| Super-familles de traditions | 14 |
| Sous-domaines de recherche | 75 |
| Grands domaines | 12 |
| Attributions de domaines | 618 |
| Rattachements attestés ou filiations documentées | 229 |
| Proximités théoriques (non-affiliations) | 20 |
| Trajectoires conceptuelles | 53 |
| Formulations conceptuelles | 259 |
| Liens entre formulations | 230 |
| Articulations entre concepts | 96 |

Les attributions, relations et positions sont des propositions de lecture documentées à des degrés variables. Les repères bibliographiques ne prouvent pas une consultation intégrale des ouvrages ; seules 56 des 424 relations entre auteurs, 24 des 230 liens entre formulations et 12 des 96 articulations disposent d'un champ de source documentaire explicite dans cet état. Cette asymétrie est une limite importante.

## Contenu du dépôt

- [Atlas HTML](docs/index.html) : application autonome, source et données embarquées.
- [Documentation de conception](documentation/documentation-conception.md) : conventions, méthode, limites de lecture et audits historiques.
- [Structure du code](documentation/structure-du-code.md) : organisation technique.
- [Données et dictionnaire des exports](donnees/README.md) : JSON complet et CSV extraits du HTML.
- [Historique des versions](CHANGELOG.md) et [rapport de publication v1.0](documentation/rapport-v1.0.md).
- [Script d'export](scripts/exporter-donnees.py) : reproduction des fichiers de données à partir du HTML.

L'application est utilisable en ouvrant localement `docs/index.html` dans un navigateur moderne ; ses données se trouvent dans le fichier, sans installation. La bibliographie et les références externes peuvent nécessiter une connexion.

## Conception et crédits

Conception et responsabilité éditoriale : **Matthieu Genty** · [LinkedIn](https://www.linkedin.com/in/matthieu-genty-45988170/).

Co-construction avec **ChatGPT (OpenAI), GPT-6.2 Sol (raisonnement élevé)**.

La démarche de co-construction, ses limites et le rôle de l'intelligence artificielle sont présentés dans l'onglet « À propos de l'outil » de l'Atlas. Les analyses, taxonomies et choix de représentation sont révisables.

## Licence

L'Atlas affiche la licence **[Creative Commons BY-NC 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/deed.fr)** (Attribution – Utilisation non commerciale). Voir [les précisions relatives à la licence](LICENCE.md).

Les remarques documentées, corrections et suggestions peuvent être signalées au moyen des Issues GitHub.

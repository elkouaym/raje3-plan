# Raje3 Plan

Transformez vos heures libres en un plan de révision qui indique aussi le travail impossible à caser. Exemple fictif de deux contrôles de Java et Linux.

## Démarrer

Prérequis : Python 3.8 ou plus récent. Téléchargez et décompressez le projet, puis ouvrez un terminal dans son dossier. Aucun paquet supplémentaire à installer.

```sh
python revision.py semaine.json
python -m unittest -v
```

Sur Windows, remplacez python par py si nécessaire. La démo affiche 50 minutes de Java jeudi, 25 vendredi et 50 de Linux samedi. Il manque 25 minutes de Linux. Passez la capacité du vendredi de 1 à 2 pour obtenir « Tout est planifié. »

## Votre semaine

Dans une copie de semaine.json, indiquez les jours disponibles avec leur nombre de blocs de 25 minutes et, pour chaque matière, son nom unique, la date du contrôle et le nombre de blocs souhaité. Un jour absent a une capacité nulle. Les dates sont explicites : traitez uniquement les jours encore disponibles. Le jour du contrôle est exclu, même si le contrôle a lieu le soir. Les temps libres et les besoins sont vos estimations.

L’outil parcourt les jours dans l’ordre et réserve les blocs pour le contrôle le plus proche, avec départage par nom. Les blocs d’une matière restent interchangeables. Le total affiché pour un jour et une matière peut être réparti entre plusieurs séances. Les minutes non planifiées restent visibles. Les données restent sur votre ordinateur.

## Inspirations consultées le 26 novembre 2026

- [Anki](https://github.com/ankitects/anki), logiciel de révision sur ordinateur par cartes espacées. [Version 26.09.4 publiée le 4 novembre 2026](https://github.com/ankitects/anki/releases/tag/26.09.4). Licence principale AGPL-3.0-or-later, avec exceptions indiquées par le projet.
- [Taskwarrior](https://github.com/GothenburgBitFactory/taskwarrior), gestion de tâches dans un terminal. [Version 3.6.0 publiée le 25 novembre 2026](https://github.com/GothenburgBitFactory/taskwarrior/releases/tag/v3.6.0), avec tâches itératives expérimentales. Licence MIT.

Le calcul du planning, les tests et les données de Raje3 Plan sont originaux. Seuls les outils fournis avec Python sont utilisés.

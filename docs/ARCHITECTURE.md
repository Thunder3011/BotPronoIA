# BotPronoIA — Architecture V1

## Objectif

BotPronoIA est un moteur de prédiction football capable de :

- importer des données depuis plusieurs sources ;
- normaliser et valider les données ;
- stocker les matchs dans PostgreSQL ;
- calculer des statistiques ;
- générer des probabilités ;
- mesurer ses performances avec du backtesting ;
- exposer les résultats via Discord, puis une API et un dashboard.

## Pipeline général

```text
Sources
  ↓
Collectors
  ↓
Normalizers
  ↓
Validators
  ↓
Repositories
  ↓
PostgreSQL
  ↓
Feature Engine
  ↓
Prediction Engine
  ↓
Backtesting / Discord / API
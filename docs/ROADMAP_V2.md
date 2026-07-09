# BotPronoIA V2 — Roadmap

## Objectif

Construire une plateforme de prédiction football complète :

- moteur de prédiction
- import massif de données
- backtesting avancé
- API REST
- bot Discord
- dashboard web
- machine learning

## Phase 1 — Data Engineering

Objectif : constituer une base historique solide.

### Tâches

- importer plusieurs saisons via football-data.co.uk
- organiser un Data Lake local
- normaliser toutes les sources
- éviter les doublons
- journaliser les imports
- créer des rapports d'import

### Critère de validation

- au moins 50 000 matchs importés
- aucune erreur critique
- import relançable sans doublons

## Phase 2 — Feature Engineering

Objectif : passer de 15 features à 80+.

### Features prioritaires

- forme 5 matchs
- forme 10 matchs
- forme domicile
- forme extérieur
- Elo
- clean sheet rate
- BTTS rate
- over 2.5 rate
- buts marqués
- buts encaissés
- dynamique récente
- historique H2H

## Phase 3 — Prediction Engine V2

Objectif : améliorer les probabilités.

### Tâches

- pondérations configurables
- meilleure gestion du nul
- Elo intégré
- Poisson amélioré
- calibration des probabilités

## Phase 4 — Backtesting Pro

Objectif : mesurer objectivement le modèle.

### Métriques

- accuracy
- Brier Score
- Log Loss
- ROI simulé
- yield
- calibration
- matrice de confusion

## Phase 5 — API REST

Objectif : séparer le moteur des interfaces.

### Endpoints

- `/predict`
- `/team/{name}/stats`
- `/backtest`
- `/matches`
- `/health`

## Phase 6 — Discord V2

Objectif : Discord devient une interface du moteur.

### Commandes

- `/predict`
- `/stats`
- `/backtest`
- `/matchs`
- `/elo`

## Phase 7 — Machine Learning

Objectif : entraîner et comparer des modèles.

### Modèles

- Random Forest
- XGBoost
- LightGBM
- CatBoost

## Phase 8 — Dashboard

Objectif : visualiser les performances.

### Pages

- performances
- prédictions
- équipes
- backtests
- Elo
- value bets

## Version cible V1.0

BotPronoIA doit pouvoir :

1. importer les données automatiquement
2. calculer les features
3. produire une prédiction
4. expliquer la prédiction
5. mesurer ses performances
6. exposer les résultats via API et Discord
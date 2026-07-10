# BotPronoIA V3 — Revue d'architecture

## Objectif V3

Transformer BotPronoIA en plateforme complète de prédiction football :

- moteur de prédiction
- data platform
- backtesting
- API REST
- bot Discord
- dashboard
- machine learning

---

## Points forts actuels

- PostgreSQL + SQLAlchemy
- Alembic
- Collectors
- Normalizers
- Validators
- Repositories
- Feature Engine
- Prediction Engine
- Backtesting Engine
- Optimizer
- Data Lake local
- Tests pytest
- Git
- Documentation

---

## Faiblesses actuelles

### 1. Architecture encore trop plate

Les dossiers `engine/`, `collectors/`, `services/` vont grossir rapidement.

À terme, il faudra probablement organiser par domaine :

```text
engines/
├── prediction/
├── statistics/
├── ratings/
├── backtesting/
└── optimization/
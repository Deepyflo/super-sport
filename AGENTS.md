# Shop
FastAPI + SQLAlchemy 2 + PostgreSQL ; Angular 18.
## Architecture
- backend/app/routers/ : endpoints, aucune logique
- backend/app/services/ : logique métier
- backend/app/repositories/ : accès base
- Un router n'accède JAMAIS à la session.
## Commandes
- Tests API : cd backend && uv run pytest
- Tests front : cd frontend && npm run test:ci
## Conventions
- Montants en centimes (int), jamais float.
## Pour analyser un problème
- Reproduire par un test avant de corriger.
- Citer fichier:ligne à chaque affirmation.
- Dire ce qui n'a pas été vérifié.
- Ne pas modifier le code de production.
# Super SPORT

Plateforme web de gestion de salles de sport : abonnements, coaching virtuel, cours collectifs en direct, salles géolocalisées, défis quotidiens, suivi physique et conseils nutritionnels.

## Stack

- **Backend** : Python, FastAPI, SQLAlchemy 2.x, PostgreSQL, Pydantic, Pytest (`uv`).
- **Frontend** : Angular 22, TypeScript strict, Angular Material 22, CSS personnalisé, Leaflet pour la carte des salles (`npm`).
- **Docker** : `docker compose` lance PostgreSQL, l'API et le frontend servi par Nginx.
- **Temps réel** : WebSocket FastAPI pour la messagerie instantanée entre utilisateurs.

## Démarrage avec Docker

```bash
cp .env.example .env   # facultatif : personnaliser SUPERSPORT_JWT_SECRET
docker compose up --build
```

- Frontend : http://localhost:8080
- API : http://localhost:8000/api
- Documentation OpenAPI : http://localhost:8000/docs
- PostgreSQL : `localhost:5432` (base `supersport`)

Au démarrage en mode développement, la base est créée et alimentée avec les données de démonstration (salles, programmes, cours, défis, recettes, utilisateurs).

### Comptes de démonstration (développement uniquement)

| Rôle | Identifiant | Mot de passe |
| --- | --- | --- |
| ADMIN | `admin` | `admin` |
| COACH | `coach` | `coach` |
| MEMBER | `member` | `member` |

Les mots de passe sont hachés avec bcrypt et ne sont jamais stockés en clair. Le compte `member` démarre sans abonnement actif afin de pouvoir tester la souscription et la simulation de paiement (carte se terminant par `0000` = refus simulé).

## Messagerie instantanée

Après connexion, ouvrez **Messagerie** dans le menu ou rendez-vous sur http://localhost:8080/app/messaging. Vous pouvez rechercher un membre, consulter l'historique et échanger des messages en temps réel. La page affiche la présence des membres, les messages non lus et les accusés de lecture.

La messagerie est réservée aux utilisateurs authentifiés et actifs. Elle utilise l'API HTTP pour l'historique et l'envoi, et un WebSocket authentifié pour les nouveaux messages, les changements de présence et les accusés de lecture. Nginx relaie également les connexions WebSocket en environnement Docker.

## Fonctionnalités récentes

- **Cours collectifs** : le planning regroupe les séances par date et se filtre par type, mode (présentiel/en ligne), ville et salle. Les ADMIN et COACH peuvent créer une séance datée ; les membres peuvent réserver ou annuler une place.
- **Salles** : les ADMIN peuvent ajouter une salle depuis la carte interactive en choisissant son emplacement, puis compléter ses coordonnées, horaires, équipements et capacité. Les champs invalides affichent des indications pour corriger le formulaire.
- **Profil et bien-être** : le profil prend en charge la date de naissance, la taille et l'objectif sportif. La page Nutrition propose un repère d'hydratation estimatif à partir des mesures disponibles, ainsi que des conseils et recettes ; ces repères ne remplacent pas un avis médical ou diététique.
- **Easter egg** : saisissez ↑ ↑ ↓ ↓ ← → ← → B A puis Entrée sur n'importe quelle page pour lancer **Super Pac**, un mini-jeu jouable au clavier ou avec les commandes à l'écran. Échap ferme le jeu.

Les détails des routes de cours, de salles et des autres fonctionnalités sont disponibles dans [`docs/api/endpoints.md`](docs/api/endpoints.md).

## Développement local (sans conteneurs)

```bash
# Backend
cd backend
uv sync
uv run uvicorn app.main:app --reload --port 8000

# Frontend (proxy /api vers localhost:8000)
cd frontend
npm install
npm start
```

## Tests

```bash
cd backend && uv run pytest
cd frontend && npm run test:ci
```

- Backend : tests Pytest des règles métier, de l'authentification/permissions, des fonctionnalités et de la messagerie temps réel.
- Frontend : tests Vitest des services, guards et formulaires.

Les scénarios E2E recommandés sont décrits dans [`docs/api/e2e.md`](docs/api/e2e.md).
Les routes et événements de messagerie sont détaillés dans [`docs/api/endpoints.md`](docs/api/endpoints.md).

## Structure

```text
backend/app/        routers → services → repositories, models, schemas, core, database
backend/tests/      unit, functional
frontend/src/app/   core (auth, guards, modèles), features (pages métier), shared, layouts
mockups/            maquettes PNG (pages, composants, design system)
docs/               architecture, base de données, API, règles métier, E2E
ux.md               principes UX et Design System
```

## Documentation

- [Architecture](docs/architecture/architecture.md)
- [Modèle de données](docs/database/data-model.md) et schémas PNG : `docs/database/erd.png`, `docs/database/relational-schema.png`
- [Endpoints API](docs/api/endpoints.md)
- [Règles métier](docs/api/business-rules.md)
- [Authentification et permissions](docs/api/auth-permissions.md)
- [Scénarios E2E](docs/api/e2e.md)
- [UX et Design System](ux.md)

## Sécurité et limites

- Les paiements sont **entièrement simulés** : aucune donnée bancaire réelle n'est collectée ni transmise à un établissement bancaire ; seule la fin du numéro fictif (`last4`) est conservée.
- Le suivi physique et la nutrition fournissent des **estimations indicatives** sans valeur de diagnostic ou de prescription médicale.
- En production : définir un `SUPERSPORT_JWT_SECRET` long et aléatoire, désactiver `SUPERSPORT_SEED_DEMO_DATA` et changer les comptes de démonstration.

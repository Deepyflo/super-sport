# Architecture Super SPORT

## 1. Vue d'ensemble

```text
Navigateur ──▶ Nginx (frontend Angular 22, port 8080)
                   │ /api/* (proxy)
                   ▼
              FastAPI (backend, port 8000)
                   │ SQLAlchemy 2.x + psycopg
                   ▼
              PostgreSQL 16 (service db)
```

En développement local, `ng serve` utilise `frontend/proxy.conf.json` pour rediriger `/api` vers `http://localhost:8000`.

## 2. Backend — architecture en couches

```text
backend/app/
├── main.py              Application FastAPI, CORS, mapping DomainError → HTTP, lifespan (create_all + seed)
├── core/                config, sécurité JWT/bcrypt, dépendances, exceptions, horloge UTC
├── database/            engine/session SQLAlchemy, Base, seed de démonstration
├── models/              modèles ORM (16 tables)
├── schemas/             schémas Pydantic d'entrée/sortie
├── repositories/        requêtes SQLAlchemy et CRUD uniquement
├── services/            règles métier, orchestration, validations, transactions
└── routers/             endpoints HTTP, validation des entrées, codes de statut
```

Règles respectées :
- les routers ne contiennent aucune logique métier et n'accèdent jamais à la session SQLAlchemy ;
- les services portent les règles métier (abonnements, droits d'accès, réservations, défis, santé) ;
- les repositories centralisent les requêtes et ne décident d'aucune règle métier ;
- les erreurs métier (`app/core/exceptions.py`) sont traduites en réponses JSON `{detail, code}` dans `app/main.py`.

### Injection de dépendances

`app/core/deps.py` fournit la session (`get_db`), l'utilisateur courant (`get_current_user` → 401 si jeton absent/invalide ou compte désactivé) et les contrôles de rôles (`require_roles` → 403). Les permissions sont toujours vérifiées côté backend.

## 3. Frontend — architecture modulaire

```text
frontend/src/app/
├── app.ts / app.config.ts / app.routes.ts
├── core/
│   ├── auth/             AuthService (signals, localStorage), intercepteur Bearer, guards
│   ├── models/           interfaces TypeScript des réponses API
│   └── http-error.ts     messages d'erreur et formatage (prix, dates, taille)
├── layouts/main-layout   coquille authentifiée (navigation par rôle, menu mobile)
├── shared/components/    logo, mascotte Super Fox, bloc d'état
└── features/
    ├── landing, auth, dashboard, subscriptions, coaching
    ├── live-classes, gyms, challenges, health, nutrition
    ├── messaging           (page de chat, service HTTP + WebSocket temps réel)
    ├── profile, users
    └── chaque dossier contient page(s) .ts/.html/.css et service API dédié
```

- Composants standalone, chargés en lazy (`loadComponent`) via `app.routes.ts`.
- Angular 22 zoneless + Vitest ; Material 22 importé par composant.
- `AuthService` expose des signals (`user`, `token`) et des rôles calculés (`isAdmin`, `isStaff`, `hasRole`).
- Les appels API sont centralisés dans les services de fonctionnalité ; les erreurs sont normalisées par `extractErrorMessage`.
- Les resources vectorielles statiques sont dans `frontend/public/assets/` et servies sous `/assets/...`.

Routes :
- `/`, `/login`, `/register` (guards invité) ;
- `/app/*` protégé par `authGuard` : `dashboard`, `messaging`, `subscriptions`, `coaching`, `coaching/:id`, `classes`, `gyms`, `gyms/:slug`, `challenges`, `health`, `nutrition`, `profile`, `users` (`roleGuard('ADMIN')`).

## 4. Configuration et exécution

- Variables d'environnement préfixées `SUPERSPORT_` (voir `app/core/config.py`) : `DATABASE_URL`, `JWT_SECRET`, `SEED_DEMO_DATA`, `ENVIRONMENT`, `CORS_ORIGINS`.
- Docker Compose : `db` (PostgreSQL 16 + volume + healthcheck), `backend` (image Python 3.12 installée avec `uv`, attend `db`), `frontend` (build Node 24 puis Nginx 1.27 qui sert le SPA et proxifie `/api/`, y compris l'upgrade WebSocket pour la messagerie).
- En-têtes de sécurité Nginx : `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`.

## 5. Choix techniques

- JWT HS256 (`PyJWT`) + hachage `bcrypt` direct, sans passlib.
- SQLite en mémoire pour les tests (`StaticPool`) avec `TestClient` sans lifespan Postgres.
- Paiement simulé : carte se terminant par `0000` refusée, sinon acceptée ; aucun numéro complet stocké (uniquement `last4`).
- Aucune dépendance d'animation Angular ; animations CSS discrètes.
- Messagerie instantanée : persistance SQLAlchemy (`messages`), diffusion temps réel via WebSocket FastAPI (`app/core/realtime.py`) et fallback HTTP pour l'envoi/historique.

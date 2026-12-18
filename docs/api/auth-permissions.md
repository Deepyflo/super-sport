# Authentification et permissions

## Mécanisme

1. `POST /api/auth/login` vérifie `username` + `password` (bcrypt) et renvoie un JWT `access_token` (HS256, `sub` = id utilisateur, expiration 24 h par défaut) ainsi que l'utilisateur.
2. Le frontend stocke le jeton dans `localStorage` (`supersport_token`) et `AuthService` l'ajoute à chaque requête via `auth.interceptor.ts` (`Authorization: Bearer ...`).
3. Les guards Angular :
   - `authGuard` : protège `/app/**`, redirige vers `/login` si non authentifié ; charge le profil via `/auth/me` si nécessaire.
   - `guestGuard` : redirige un utilisateur connecté de `/login` et `/register` vers `/app/dashboard`.
   - `roleGuard('ADMIN')` : restreint `/app/users` aux administrateurs.
4. Côté backend, `get_current_user` décode le JWT, charge l'utilisateur et refuse les comptes désactivés (401). `require_roles(...)` renvoie 403 si le rôle n'est pas autorisé.
5. La messagerie utilise les mêmes JWT : en HTTP via l'en-tête `Authorization`, et pour le WebSocket `/api/messaging/ws` via le paramètre `token` (le navigateur ne permet pas d'en-tête personnalisé sur une connexion WebSocket).

Les contrôles frontend ne sont qu'ergonomiques : toutes les règles d'accès sont vérifiées par les services backend.

## Matrice des rôles

| Domaine | Public | MEMBER | COACH | ADMIN |
| --- | --- | --- | --- | --- |
| Accueil, plans, programmes (liste), salles, planning, défis (classement), nutrition | ✔ | ✔ | ✔ | ✔ |
| Tableau de bord, profil, mesures, objectifs, réservations personnelles | — | ✔ | ✔ | ✔ |
| Détail programme | — | selon formule | selon formule | selon formule |
| Souscription / paiement simulé | — | ✔ | ✔ | ✔ |
| Réserver un cours | — | ✔ (abonnement) | ✔ | ✔ |
| Créer un cours | — | — | ✔ | ✔ |
| Défis : rejoindre / progression | — | ✔ | ✔ | ✔ |
| Messagerie instantanée (`/messaging`, `/app/messaging`) | — | ✔ | ✔ | ✔ |
| Gestion des utilisateurs (`/users`, `/app/users`) | — | — | — | ✔ |

## Comptes de démonstration

| Rôle | Username | Mot de passe | Usage |
| --- | --- | --- | --- |
| ADMIN | `admin` | `admin` | Administration, gestion des utilisateurs |
| COACH | `coach` | `coach` | Création de cours, réservations |
| MEMBER | `member` | `member` | Parcours membre complet |

Ces identifiants sont réservés au développement et à la démonstration. Le mot de passe est haché avec bcrypt au seed ; en production, utiliser des secrets forts et désactiver le seed de démonstration.

## Bonnes pratiques appliquées

- Validation Pydantic de toutes les entrées.
- CORS limité aux origines configurées (`SUPERSPORT_CORS_ORIGINS`).
- Aucun numéro de carte complet stocké ; uniquement `card_last4`.
- En-têtes de sécurité HTTP ajoutés par Nginx.
- Mots de passe minimum 6 caractères à l'inscription/changement (à renforcer en production).

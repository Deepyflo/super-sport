# Endpoints API

Préfixe commun : `/api`. Documentation interactive : `/docs` (Swagger) et `/openapi.json`.

Sauf mention contraire, les endpoints authentifiés attendent `Authorization: Bearer <token>`. Les erreurs métier renvoient `{"detail": "...", "code": "..."}`.

## Statut

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/status` | Public | Statut de l'API |

## Authentification (`/auth`)

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| POST | `/auth/login` | Public | Connexion (`username`, `password`) → jeton + utilisateur |
| POST | `/auth/register` | Public | Inscription (crée un MEMBER) → jeton + utilisateur (201) |
| GET | `/auth/me` | Authentifié | Profil courant |
| PATCH | `/auth/me` | Authentifié | Mise à jour du profil |
| POST | `/auth/me/password` | Authentifié | Changement de mot de passe (204) |

## Utilisateurs (`/users`) — ADMIN uniquement

| Méthode | Chemin | Description |
| --- | --- | --- |
| GET | `/users?role=&search=` | Liste filtrable |
| POST | `/users` | Création d'un compte (201) |
| GET | `/users/{user_id}` | Détail |
| PATCH | `/users/{user_id}` | Modification (profil, rôle, etc.) |
| PATCH | `/users/{user_id}/activation` | Activation / désactivation |

## Messagerie instantanée (`/messaging`)

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/messaging/contacts` | Authentifié | Membres actifs (hors soi), dernier message, compteur non lu, présence en ligne |
| GET | `/messaging/unread` | Authentifié | Nombre total de messages non lus |
| GET | `/messaging/conversations/{peer_id}/messages?limit=` | Authentifié | Historique de la conversation (100 derniers par défaut, max 200) |
| POST | `/messaging/messages` | Authentifié | Envoi d'un message (`recipient_id`, `body`) → message (201), diffusé en temps réel |
| POST | `/messaging/conversations/{peer_id}/read` | Authentifié | Marque comme lus les messages reçus de ce membre |
| WS | `/messaging/ws?token=<jwt>` | Authentifié | Flux temps réel (`connected`, `presence.changed`, `message.created`, `messages.read`, `pong`) |

## Abonnements et paiements simulés

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/plans` | Public | Liste des formules BASIC, PREMIUM, KING |
| GET | `/subscriptions/me` | Authentifié | Mes abonnements (historique) |
| POST | `/subscriptions` | Authentifié | Souscription (`plan_code`, `card_number`, `auto_renew`) → `{success, payment, subscription}` (201) |
| POST | `/subscriptions/{id}/cancel` | Propriétaire | Annulation (`?immediate=true/false`) |
| POST | `/subscriptions/{id}/renew` | Propriétaire | Renouvellement avec paiement simulé |
| GET | `/payments/me` | Authentifié | Historique des transactions fictives |

## Coaching virtuel

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/programs?level=&session_type=` | Public | Catalogue filtrable |
| GET | `/programs/{program_id}` | Authentifié + droit formule | Détail, illustrations et exercices (403 si formule insuffisante) |

## Cours collectifs

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/classes?class_type=&online=&gym_id=` | Public | Planning des cours à venir avec places restantes |
| GET | `/classes/{class_id}` | Public | Détail d'un cours |
| POST | `/classes` | ADMIN/COACH | Création d'un cours |
| POST | `/classes/{class_id}/bookings` | MEMBER/COACH/ADMIN abonné | Réservation (201) |
| GET | `/bookings/me` | Authentifié | Mes réservations |
| DELETE | `/bookings/{booking_id}` | Propriétaire | Annulation (204) |

## Salles

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/gyms` | Public | Liste des salles (coordonnées, équipements, horaires) |
| GET | `/gyms/{slug}` | Public | Fiche détaillée : salle, coachs associés, cours à venir |
| POST | `/gyms` | ADMIN | Création d'une salle (nom, adresse, coordonnées, horaires, équipements, capacité, image, téléphone) → salle (201) |

## Défis

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/challenges` | Authentifié | Liste des défis |
| GET | `/challenges/today` | Authentifié | Défi du jour avec statut de participation |
| GET | `/challenges/leaderboard` | Public | Classement des membres (XP, niveau, badges) |
| GET | `/challenges/me` | Authentifié | Historique de mes participations |
| GET | `/challenges/{id}` | Authentifié | Détail d'un défi |
| POST | `/challenges/{id}/join` | Authentifié | Rejoindre un défi (201) |
| POST | `/challenges/{id}/progress` | Participant | Mettre à jour la progression ; récompense si objectif atteint |

## Suivi physique (`/health`)

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/health/measurements` | Authentifié | Historique des mesures |
| POST | `/health/measurements` | Authentifié | Ajout d'une mesure, calcul de l'IMC (201) |
| GET | `/health/stats` | Authentifié | IMC, estimations caloriques et dépense, mention indicative |
| GET | `/health/goals` | Authentifié | Mes objectifs |
| POST | `/health/goals` | Authentifié | Création d'un objectif (201) |
| PATCH | `/health/goals/{goal_id}` | Propriétaire | Mise à jour / atteinte d'un objectif |

## Nutrition (`/nutrition`)

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/nutrition/tips/today` | Public | Conseil du jour |
| GET | `/nutrition/tips` | Public | Tous les conseils |
| GET | `/nutrition/recipes?meal_type=` | Public | Recettes filtrables |

## Tableau de bord

| Méthode | Chemin | Accès | Description |
| --- | --- | --- | --- |
| GET | `/dashboard/me` | Authentifié | Synthèse : XP/niveau, abonnement actif, dernière mesure, réservations, défi du jour, recommandations |

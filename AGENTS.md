# SUPER SPORT — Project Instructions

## 1. Présentation du projet

**Super SPORT** est une application web de gestion de salles de sport proposant des services de fitness, de musculation, de coaching virtuel, de cours collectifs et de suivi sportif.

L'application doit offrir une expérience moderne, professionnelle, responsive et intuitive.

### Stack technique

Utilise docker pour tout.

**Backend**
- Python
- FastAPI
- SQLAlchemy 2.x
- PostgreSQL
- Pydantic
- Pytest

**Frontend**
- Angular 22
- TypeScript
- Angular Components
- HTML5
- CSS3
- Angular Material
- Material Icons / SVG

**Outils**
- `uv` pour la gestion des dépendances Python.
- `npm` pour les dépendances frontend.
- Git pour le versionnement.

### Compatibilité technique

- Utiliser une version d'Angular Material compatible avec Angular 22.
- Éviter de mélanger plusieurs frameworks CSS concurrents.
- Privilégier Angular Material et un système CSS personnalisé.
- Utiliser les SVG pour les icônes spécifiques au sport.

---

## 2. Architecture générale

Le projet doit être organisé en trois grandes couches :

1. Frontend : interface utilisateur Angular.
2. API : communication HTTP entre le frontend et le backend.
3. Backend : logique métier et accès aux données.

### Structure du projet

```text
super-sport/
│
├── AGENTS.md
├── ux.md
├── mockups/
│   ├── pages/
│   ├── components/
│   └── design-system/
│
├── docs/
│   ├── architecture/
│   ├── database/
│   └── api/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routers/
│   │   ├── services/
│   │   ├── repositories/
│   │   └── database/
│   │
│   ├── tests/
│   │   ├── unit/
│   │   ├── integration/
│   │   └── functional/
│   │
│   └── pyproject.toml
│
└── frontend/
    ├── src/
    │   ├── app/
    │   │   ├── core/
    │   │   ├── features/
    │   │   ├── shared/
    │   │   └── app.routes.ts
    │   │
    │   ├── assets/
    │   ├── styles/
    │   └── environments/
    │
    └── package.json
```

Adapter cette structure si le projet possède déjà une architecture établie. Ne pas déplacer ou supprimer des fichiers sans justification.

Créer les pages composantes dans core et featured et c'est toi qui gère

---

## 3. Architecture Backend

Respecter strictement une architecture en couches.

### Routers — API

Répertoire : `backend/app/routers/`

Responsabilités :
- Définir les endpoints HTTP.
- Valider les paramètres et les données entrantes.
- Appeler les services métier.
- Retourner les réponses HTTP.
- Gérer les codes de statut et les erreurs API.

**Règles impératives :**
- Un router ne contient aucune logique métier.
- Un router n'accède JAMAIS directement à la session SQLAlchemy.
- Un router n'effectue aucune requête SQL.
- Un router ne contient aucun calcul métier.

### Services — Logique métier

Répertoire : `backend/app/services/`

Responsabilités :
- Implémenter les règles métier.
- Gérer les opérations complexes.
- Coordonner plusieurs repositories.
- Appliquer les validations métier.
- Gérer les transactions au niveau approprié.

### Repositories — Accès aux données

Répertoire : `backend/app/repositories/`

Responsabilités :
- Centraliser les requêtes SQLAlchemy.
- Effectuer les opérations CRUD.
- Gérer les relations entre les entités.
- Retourner les données nécessaires aux services.

### Autres composants

- `models/` : modèles SQLAlchemy.
- `schemas/` : schémas Pydantic.
- `core/` : configuration, sécurité, authentification et dépendances transversales.
- `database/` : configuration PostgreSQL et gestion des sessions.

---

## 4. Architecture Frontend Angular

Utiliser une architecture modulaire basée sur trois répertoires.

### Core

Répertoire : `frontend/src/app/core/`

Contient les éléments singleton de l'application :
- Services d'authentification.
- Gestion des utilisateurs connectés.
- Intercepteurs HTTP.
- Guards de navigation.
- Configuration globale.
- Services transversaux.
- Gestion des permissions.

### Features

Répertoire : `frontend/src/app/features/`

Chaque fonctionnalité métier possède son propre module ou ensemble de composants.

Exemple :

```text
features/
├── auth/
├── dashboard/
├── users/
├── subscriptions/
├── coaching/
├── live-classes/
├── challenges/
├── nutrition/
├── health-tracking/
├── gyms/
├── bookings/
└── administration/
```

Chaque fonctionnalité doit séparer :
- Components : composants HTML, CSS et TypeScript.
- Services : communication avec l'API.
- Models : interfaces et types TypeScript.
- Pages : écrans principaux.
- Routes : navigation propre à la fonctionnalité.

### Shared

Répertoire : `frontend/src/app/shared/`

Contient les éléments réutilisables :
- Composants UI.
- Boutons.
- Cartes.
- Modales.
- Formulaires.
- Pipes.
- Directives.
- Icônes.
- Éléments graphiques communs.

**Règles Angular :**
- Utiliser des composants Angular réutilisables.
- Séparer HTML, CSS et TypeScript.
- Éviter les composants monolithiques.
- Ne pas mettre de logique métier dans les templates.
- Centraliser les appels API dans les services.
- Utiliser les Reactive Forms pour les formulaires complexes.
- Utiliser le typage strict TypeScript.
- Prévoir les états loading, empty, error et success.
- Respecter les principes d'accessibilité et de responsive design.

---

## 5. Fonctionnalités métier

### 5.1 Gestion des utilisateurs (USERS)

Créer une gestion complète des comptes utilisateurs.

Fonctionnalités :
- Création d'un compte.
- Connexion et déconnexion.
- Modification du profil.
- Gestion des rôles.
- Gestion des permissions.
- Réinitialisation du mot de passe.
- Désactivation d'un compte.
- Gestion des utilisateurs par l'administrateur.

Rôles :
- ADMIN
- COACH
- MEMBER

Compte de démonstration initial :

```text
Username : admin
Password : admin
```

Ce compte est exclusivement destiné à l'environnement de développement et de démonstration.

Ne jamais stocker de mot de passe en clair. Utiliser un algorithme de hachage sécurisé. Ne jamais utiliser ce mot de passe par défaut en production.

créer trois comptes utilisateurs différents avec des rôles appropriés.
comme ici:
admin -> 
Username : admin
Password : admin

coach -> 
Username : coach
Password : coach

member -> 
Username : member
Password : member

### 5.2 Coaching virtuel

Proposer des programmes sportifs accessibles en ligne.

Niveaux :
- Débutant.
- Intermédiaire.
- Avancé.

Types de séances :
- Musculation.
- Cardio.
- Yoga.
- Pilates.
- Gymnastique.
- Entraînement sans matériel.
- Bike.

Chaque programme doit comporter :
- Une description.
- Un niveau de difficulté.
- Une durée.
- Des exercices.
- Des illustrations (en vectoriel) ou vidéos (est 5 images vectorielles et très légères). 1 vidéo max par séance 
- Un objectif sportif.
- Une progression.

### 5.3 Abonnements

Créer trois formules :

- BASIC
- PREMIUM
- KING

Fonctionnalités :
- Consultation des formules.
- Comparaison des avantages.
- Souscription en ligne.
- Gestion de la durée.
- Historique des abonnements.
- Renouvellement.
- Annulation.
- Gestion du statut de l'abonnement.

Paiement :
- Intégrer un système de paiement bancaire simulé.
- Ne pas connecter de véritable établissement bancaire.
- Simuler les transactions, les validations et les refus.
- Ne jamais collecter de véritables données bancaires.
- Conserver un historique des transactions fictives.

Les droits d'accès doivent dépendre de la formule active.

### 5.4 Cours collectifs en direct

Types de cours :
- HIIT.
- Yoga.
- Pilates.
- Cardio.
- Musculation.
- Abdos et fessiers.
- Zumba.
- CrossFit.

Fonctionnalités :
- Planning des cours.
- Consultation des horaires.
- Réservation.
- Annulation.
- Gestion des places disponibles.
- Gestion des coachs.
- Gestion des salles.
- Historique des réservations.

Distinguer les cours en présentiel des cours diffusés en ligne.

### 5.5 Gestion des salles de sport

Créer quatre salles fictives géolocalisées. 
(voir une partie de map gratuit (comme leafleft) avec le pin de la salle)

Chaque salle possède :
- Un nom.
- Une adresse fictive.
- Des coordonnées géographiques.
- Des horaires.
- Des équipements.
- Des cours disponibles.
- Des coachs associés.
- Une capacité maximale.
- Une page de présentation publique.

Prévoir une carte interactive et une page détaillée pour chaque salle.

### 5.6 Défis sportifs

Créer un système de challenges quotidiens. 
Mascotte virtuel en vectoriel qui va avec le look and feel de l'application.

Fonctionnalités :
- Attribution de défis quotidiens.
- Description des exercices.
- Objectifs à atteindre.
- Validation d'un défi.
- Historique des défis.
- Récompenses.
- Badges.
- Points d'expérience.
- Classement des membres.

Les récompenses doivent être attribuées uniquement après validation des conditions du défi.

### 5.7 Suivi physique et santé sportive

Créer un espace de suivi individuel.

Données :
- Poids.
- Taille.
- IMC (Indice de Masse Corporelle).
- Évolution du poids.
- Historique des mesures.

Calculs :
- IMC = poids (kg) / taille² (m).
- Estimation des besoins caloriques.
- Estimation des dépenses énergétiques.
- Suivi des objectifs sportifs.

Fonctionnalités :
- Enregistrement des mesures.
- Graphiques d'évolution.
- Historique.
- Objectifs personnels.
- Recommandations générales.

Les calculs doivent être présentés comme des estimations indicatives et non comme des diagnostics médicaux.

### 5.8 Espace personnel

Chaque membre dispose d'un tableau de bord personnel.

Informations :
- Profil.
- Abonnement actif.
- Programmes sportifs.
- Réservations.
- Défis en cours.
- Récompenses.
- Évolution physique.
- Historique des activités.

### 5.9 Conseils nutritionnels

Créer un espace de conseils alimentaires quotidiens.

Fonctionnalités :
- Conseil nutritionnel du jour.
- Exemples de menus.
- Suggestions de repas.
- Recettes équilibrées.
- Informations nutritionnelles.
- Conseils d'hydratation.
- Programmes alimentaires généraux.

Les conseils doivent rester informatifs et ne pas se substituer à un suivi médical ou diététique.

---

## 6. Design et UX

Le design doit respecter les instructions du fichier `ux.md`.

Principes :
- Interface moderne et professionnelle.
- Responsive desktop, tablette et mobile.
- Navigation intuitive.
- Composants homogènes.
- Identité graphique Super SPORT.
- Animations discrètes.
- Bonne lisibilité.
- Accessibilité.

Avant de développer un nouvel écran important :
1. Consulter les mockups.
2. Respecter le Design System.
3. Vérifier la cohérence avec les écrans existants.
4. Réutiliser les composants disponibles.

---

## 7. Livrables attendus

### Mockups

Créer des maquettes graphiques au format PNG.

Répertoire : `mockups/`

Prévoir notamment :
- Accueil.
- Connexion et inscription.
- Dashboard administrateur.
- Dashboard membre.
- Gestion des utilisateurs.
- Abonnements.
- Coaching virtuel.
- Planning des cours.
- Réservation.
- Pages des salles.
- Défis.
- Suivi physique.
- Nutrition.
- Profil utilisateur.

### Schéma de base de données

Créer :
- Un diagramme entité-association.
- Un schéma relationnel.
- Les relations entre les tables.
- Les clés primaires et étrangères.
- Les cardinalités.

Livrable graphique : PNG dans `docs/database/`.

### Documentation

Documenter :
- Architecture générale.
- Modèle de données.
- Endpoints API.
- Règles métier.
- Authentification et permissions.

---

## 8. Tests et qualité

### Règles de développement

- Reproduire un problème par un test avant de le corriger.
- Ne pas modifier le code de production sans autorisation explicite.
- Ne pas supprimer un test pour faire passer une suite.
- Ne pas contourner les règles métier.
- Préserver les fonctionnalités existantes.
- Éviter les modifications non nécessaires.
- Vérifier les impacts des changements.

### Tests Backend

Prévoir :
- Tests unitaires des services.
- Tests des repositories.
- Tests d'intégration PostgreSQL.
- Tests fonctionnels des endpoints.
- Tests d'authentification.
- Tests des permissions.
- Tests des règles métier.

Commande :

```bash
cd backend && uv run pytest
```

### Tests Frontend

Prévoir :
- Tests unitaires des composants.
- Tests des services.
- Tests des formulaires.
- Tests de navigation.
- Tests des guards.
- Tests d'intégration.

Commande :

```bash
cd frontend && npm run test:ci
```

### Tests End-to-End

Prévoir des scénarios complets :

1. Connexion administrateur.
2. Création d'un utilisateur.
3. Connexion membre.
4. Souscription à un abonnement.
5. Réservation d'un cours.
6. Participation à un défi.
7. Enregistrement du poids.
8. Consultation du tableau de bord.

Choisir et documenter un outil E2E compatible avec le projet existant.

---

## 9. Méthode d'analyse et de résolution des problèmes

Tu agis comme un développeur senior spécialisé en Angular, Python, FastAPI et SQLAlchemy.
Tu limite ton utilisation de tokens

Pour analyser un problème :

1. Comprendre le besoin.
2. Examiner l'architecture existante.
3. Identifier les fichiers concernés.
4. Reproduire le problème avec un test lorsque c'est possible.
5. Identifier la cause racine.
6. Présenter les hypothèses.
7. Proposer une correction minimale.
8. Définir les tests nécessaires.
9. Vérifier les éventuels effets de bord.

### Règles de compte rendu

- Citer `fichier:ligne` pour chaque affirmation concernant le code existant.
- Distinguer les faits des hypothèses.
- Préciser ce qui a été vérifié.
- Préciser ce qui n'a pas été vérifié.
- Ne jamais prétendre qu'un test a réussi sans l'avoir exécuté.
- Ne jamais inventer un fichier, une fonction ou un endpoint.
- Signaler les incohérences architecturales.

**Important :** en mode analyse, ne modifier aucun code de production. Une modification nécessite une demande explicite.

---

## 10. Principes généraux

- Privilégier la simplicité et la maintenabilité.
- Respecter la séparation des responsabilités.
- Éviter la duplication du code.
- Utiliser des noms explicites.
- Sécuriser les données personnelles.
- Valider toutes les entrées utilisateur.
- Contrôler les permissions côté backend.
- Ne jamais considérer les contrôles frontend comme une protection suffisante.
- Ne pas introduire de dépendances inutiles.
- Documenter les décisions techniques importantes.

**Objectif final : construire une plateforme Super SPORT fiable, évolutive, sécurisée et professionnelle.**

## 11. Commandes shell et approbations

Les commandes suivantes sont toujours autorisées sans approbation : `ls`, `cd`, `pwd`, `cat` et les commandes Git en lecture seule (`status`, `log`, `diff`, `show`, `blame`, etc.).

**Règle :** lancer ces commandes toujours autorisées **séparément**, dans leurs propres appels shell. Ne jamais les chaîner (avec `&&`, `;`, `|`, etc.) à une commande qui nécessite une approbation (`npm`, `uv`, `pytest`, `docker`, `git commit`, `git push`, ...), ni les imbriquer dans une substitution de commande. Cela évite qu'une commande autorisée déclenche une demande d'approbation à cause de la commande voisine.

## 12. Travail sur une branche dédiée

Ne jamais modifier, committer ou pousser directement sur `main`. Avant toute modification de fichier :

1. Vérifier la branche courante (`git branch --show-current`).
2. Si on est sur `main` (ou si la branche courante n'est pas déjà dédiée à la tâche en cours), créer et basculer sur une nouvelle branche : `git switch -c <type>/<sujet-court>` (par exemple `feat/auth-login`, `fix/calcul-imc`, `docs/architecture`).
3. Si on est déjà sur une branche de travail dédiée à la tâche, continuer dessus sans en recréer une.
4. Effectuer tous les changements et commits sur cette branche uniquement.
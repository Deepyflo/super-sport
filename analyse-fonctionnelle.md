# Analyse fonctionnelle — SUPER SPORT

> Document de référence établi à partir de `AGENTS.md` (version projet).
> Les éléments non explicitement tranchés dans `AGENTS.md` sont marqués **« Hypothèse »** et devront être validés par le client.
> Statut : brouillon v1.0 — Date : 18/12/2026

---

## Sommaire

1. [Note de cadrage](#1-note-de-cadrage)
2. [Questions au client et compte rendu](#2-questions-au-client-et-compte-rendu)
3. [Périmètre](#3-périmètre)
4. [Acteurs et exigences](#4-acteurs-et-exigences)
5. [Règles de gestion](#5-règles-de-gestion)
6. [Parcours et wireframes](#6-parcours-et-wireframes)
7. [Architecture](#7-architecture)
8. [Product backlog](#8-product-backlog)
9. [Estimation](#9-estimation)
10. [Plan des sprints](#10-plan-des-sprints)

---

## 1. Note de cadrage

### 1.1 Le besoin reformulé

**SUPER SPORT** souhaite disposer d'une plateforme web unique de gestion de salles de sport, accessible en ligne sur desktop, tablette et mobile. L'objectif est de réunir dans un seul outil :

- la présentation publique de quatre salles fictives géolocalisées ;
- la gestion des comptes et des rôles (administrateur, coach, membre) ;
- la vente et le suivi d'abonnements (*BASIC*, *PREMIUM*, *KING*) avec un paiement bancaire **simulé** ;
- un espace de coaching virtuel (programmes sportifs par niveau et par type de séance) ;
- la réservation de cours collectifs en direct, en présentiel ou en ligne ;
- des défis sportifs quotidiens gamifiés (points, badges, classement, mascotte virtuelle) ;
- un suivi individuel de la condition physique (poids, taille, IMC estimé, objectifs) ;
- des conseils nutritionnels informatifs ;
- un tableau de bord personnel regroupant l'activité du membre.

Le besoin exprimé est donc celui d'une **application web moderne, professionnelle, responsive et intuitive**, où les droits d'accès dépendent de l'abonnement actif, et dont la logique métier est contrôlée côté serveur.

### 1.2 Objectifs du projet (adaptés du modèle)

| N° | Objectif | Indicateur de réussite |
|----|----------|------------------------|
| O1 | Centraliser l'offre de la salle dans une plateforme unique | Toutes les fonctionnalités de `AGENTS.md` §5 couvertes en MVP ou en backlog |
| O2 | Permettre à un membre de s'inscrire et souscrire seul en ligne | Parcours inscription → souscription → réservation réalisable sans intervention |
| O3 | Sécuriser les comptes et les accès | Mots de passe hachés, permissions contrôlées côté backend |
| O4 | Offrir une expérience responsive et accessible | Interfaces conformes à `ux.md` (desktop/tablette/mobile) |
| O5 | Fidéliser les membres par la gamification | Défis quotidiens validés, badges et classement visibles |
| O6 | Garantir la maintenabilité et l'évolutivité | Architecture en couches respectée, tests automatisés présents |

### 1.3 Contraintes structurantes (rappel)

- Stack imposée : **Backend** Python / FastAPI / SQLAlchemy 2.x / PostgreSQL / Pydantic / Pytest ; **Frontend** Angular 22 / TypeScript / Angular Material / Material Icons & SVG ; outils `uv`, `npm`, Git.
- **Docker pour tout** : l'environnement (frontend, backend, PostgreSQL, tests, exécution) est conteneurisé et orchestré via Docker / Docker Compose.
- Architecture backend stricte en couches : `routers → services → repositories → models`, sans accès SQL ni logique métier dans les routers.
- Aucune connexion à un établissement bancaire réel : paiement **simulé** et aucune donnée bancaire réelle collectée.
- Les calculs de santé sont **indicatifs** et ne constituent pas un diagnostic médical.
- Comptes de démonstration : `admin/admin`, `coach/coach`, `member/member`, **en développement uniquement**.

### 1.4 Équipe et délais (Hypothèse)

| Élément | Hypothèse |
|---------|-----------|
| Équipe | 1 développeur full-stack encadré (formation) |
| Durée cible | 6 sprints de 2 semaines soit 12 semaines |
| Capacité | ~20 story points / sprint (vélocité initiale estimée, à ajuster) |
| Méthode | Scrum allégé, livraisons incrémentales |

---

## 2. Questions au client et compte rendu

### 2.1 Questions classées par priorité

**Priorité HAUTE (bloquantes pour le périmètre / la sécurité)**

| N° | Question | Réponse retenue |
|----|----------|-----------------|
| Q01 | Quels rôles et permissions exacts ? | 3 rôles : `ADMIN`, `COACH`, `MEMBER`. L'ADMIN gère utilisateurs, salles, cours, abonnements. Le COACH gère ses cours et programmes. Le MEMBER gère son espace. (Issu d'`AGENTS.md` §5.1/§5.4) |
| Q02 | Quels sont les droits associés à chaque formule *BASIC* / *PREMIUM* / *KING* ? | **Hypothèse de travail** : BASIC = accès salles + cours collectifs + conseils nutrition ; PREMIUM = BASIC + coaching virtuel + suivi physique ; KING = PREMIUM + défis complets/classement + avantages exclusifs. À confirmer. |
| Q03 | Le paiement doit-il être réel ? | Non, paiement **simulé** uniquement, sans collecte de données bancaires réelles, avec historique des transactions fictives et simulation d'acceptation/refus. (`AGENTS.md` §5.3) |
| Q04 | Faut-il de vraies données médicales ou bancaires ? | Non. Calculs indicatifs, aucune donnée bancaire réelle, mentions de non-diagnostic obligatoires. |
| Q05 | Les salles sont-elles réelles ? | Non, 4 salles **fictives** géolocalisées, carte libre type Leaflet. (`AGENTS.md` §5.5) |

**Priorité MOYENNE (précisions fonctionnelles)**

| N° | Question | Réponse retenue |
|----|----------|-----------------|
| Q06 | Types de cours collectifs à afficher ? | HIIT, Yoga, Pilates, Cardio, Musculation, Abdos et fessiers, Zumba, CrossFit. Présentiel **et** en ligne à distinguer. (`AGENTS.md` §5.4) |
| Q07 | Types de séances de coaching virtuel ? | Musculation, Cardio, Yoga, Pilates, Gymnastique, Sans matériel, Bike. Niveaux : débutant/intermédiaire/avancé. (`AGENTS.md` §5.2) |
| Q08 | Combien d'illustrations/vidéos par séance ? | 5 images vectorielles légères **ou** 1 vidéo maximum par séance. (`AGENTS.md` §5.2) |
| Q09 | Comment sont validés les défis ? | Validation par le membre (auto-déclaration) sur base des exercices/objectifs ; récompenses (XP, badges) attribuées **uniquement après validation** du défi. (`AGENTS.md` §5.6) |
| Q10 | Contenu nutritionnel ? | Conseil du jour, menus types, suggestions, recettes, infos nutritionnelles, hydratation, programmes généraux — à titre informatif. (`AGENTS.md` §5.9) |
| Q11 | Historiques attendus ? | Réservations, abonnements, transactions fictives, défis, mesures physiques, activités. (`AGENTS.md` §5.3, §5.4, §5.6, §5.7, §5.8) |

**Priorité BASSE (confort / industrialisation)**

| N° | Question | Réponse retenue |
|----|----------|-----------------|
| Q12 | Outil E2E ? | **Hypothèse** : Playwright, compatible Angular + CI, à documenter dans `docs/`. |
| Q13 | Réinitialisation du mot de passe réelle (email) ? | **Hypothèse** : simulation locale / jeton en développement, pas d'envoi d'email réel en MVP. |
| Q14 | Langue de l'interface ? | Français. |
| Q15 | Contraintes d'accessibilité ? | Bonne lisibilité, contrastes, navigation clavier, responsive (`ux.md`). |

### 2.2 Compte rendu de validation

- Les réponses Q01, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11 sont **des faits** issus directement d'`AGENTS.md`.
- Les réponses Q02, Q12, Q13 et l'équipe/délai (§1.4) sont des **hypothèses** à faire valider par le client.
- Décision : démarrer avec ces hypothèses, à revoir au plus tard avant le sprint 2.

---

## 3. Périmètre

### 3.1 In scope (MVP et livrables)

| Domaine | Inclus |
|---------|--------|
| Utilisateurs | Inscription, connexion/déconnexion, profil, rôles/permissions, reset mot de passe (simulé), désactivation, gestion admin, 3 comptes de démo |
| Coaching virtuel | Catalogue de programmes, niveaux, types de séances, description, durée, exercices, objectif, progression, illustrations SVG / 1 vidéo max |
| Abonnements | 3 formules, comparaison, souscription, durée, renouvellement, annulation, historique, statut, paiement simulé + transactions fictives |
| Cours collectifs | Planning, consultation, réservation, annulation, places disponibles, coachs, salles, historique, présentiel vs en ligne |
| Salles | 4 salles fictives, nom, adresse, coordonnées, horaires, équipements, cours, coachs, capacité, page publique, carte interactive |
| Défis | Défis quotidiens, description, objectifs, validation, historique, récompenses, badges, XP, classement, mascotte vectorielle |
| Suivi santé | Poids, taille, IMC, évolution, historique, objectifs, graphiques, recommandations, estimations caloriques/dépenses |
| Espace personnel | Dashboard membre (profil, abonnement, programmes, réservations, défis, récompenses, évolution, historique) |
| Nutrition | Conseil du jour, menus, suggestions, recettes, infos nutritionnelles, hydratation, programmes généraux |
| Design | Mockups PNG, design system, responsive, accessibilité (`ux.md`) |
| Documentation | Architecture, modèle de données (schéma PNG), endpoints API, règles métier, auth/permissions |
| Qualité | Tests backend (unit/integration/functional), frontend, E2E |

### 3.2 Out of scope

- Paiement bancaire réel et connexion à un PSP.
- Envoi d'e-mails transactionnels réels (Hypothèse MVP).
- Données médicales réelles, diagnostic médical, téléconsultation.
- Gestion de matériel, planning des coachs au-delà des cours, paie.
- Application mobile native (responsive web uniquement).
- Multi-langue, multi-devise.
- Notifications push temps réel (hors périmètre MVP).

### 3.3 Contraintes

| Type | Contrainte |
|------|-----------|
| Technique | Stack imposée (§1.3), architecture en couches obligatoire, **Docker pour tout** (services conteneurisés) |
| Sécurité | Hachage des mots de passe, permissions backend, validation des entrées |
| Légal / éthique | Paiement simulé, aucune donnée bancaire réelle, mentions non-médicales |
| UX | Respecter `ux.md`, mockups et design system avant tout nouvel écran |
| Méthode | Tests avant correction, pas de suppression de tests, contrôle des impacts |
| Ressources | Équipe réduite (Hypothèse), 6 sprints de 2 semaines |

---

## 4. Acteurs et exigences

### 4.1 Acteurs et droits

| Acteur | Description | Droits principaux |
|--------|-------------|-------------------|
| **Visiteur** | Non authentifié | Consulter l'accueil, les formules, le planning, les salles et la carte ; s'inscrire ; se connecter |
| **MEMBER** | Membre inscrit | Gérer son profil, souscrire/renouveler/annuler son abonnement, réserver/annuler des cours, suivre les programmes autorisés par sa formule, participer aux défis, saisir ses mesures, consulter son dashboard et la nutrition |
| **COACH** | Encadrant | Tout ou partie des droits membre selon décision + créer/modifier ses programmes et ses cours, consulter les participants |
| **ADMIN** | Administrateur | Gérer utilisateurs, rôles, salles, cours, coachs, formules, défis et contenus (nutrition, programmes) ; tout pouvoir de gestion |
| **Système (paiement simulé)** | Composant interne | Simuler l'acceptation/refus des transactions et en conserver l'historique |
| **Système (défis)** | Composant interne | Attribuer les défis quotidiens et récompenses après validation |

> **Hypothèse** sur les droits exacts du COACH : reprise de ses cours/programmes, sans administration des utilisateurs.

### 4.2 Exigences fonctionnelles

| ID | Exigence | Domaine |
|----|----------|---------|
| RF-01 | Créer un compte (inscription) et se connecter/déconnecter | USERS |
| RF-02 | Modifier son profil (nom, prénom, informations personnelles) | USERS |
| RF-03 | Gérer les rôles (`ADMIN`, `COACH`, `MEMBER`) et permissions | USERS |
| RF-04 | Réinitialiser le mot de passe (processus simulé) | USERS |
| RF-05 | Désactiver un compte (admin) et gérer les utilisateurs | USERS |
| RF-06 | Fournir 3 comptes de démonstration en développement | USERS |
| RF-07 | Afficher le catalogue des programmes sportifs (niveaux, types, durée, objectif) | COACHING |
| RF-08 | Afficher le détail d'un programme (exercices, progression, 5 SVG ou 1 vidéo max) | COACHING |
| RF-09 | Suivre la progression dans un programme | COACHING |
| RF-10 | Afficher et comparer les formules BASIC / PREMIUM / KING | ABONNEMENTS |
| RF-11 | Souscrire en ligne avec paiement simulé (acceptation/refus) | ABONNEMENTS |
| RF-12 | Gérer la durée, renouveler, annuler et gérer le statut de l'abonnement | ABONNEMENTS |
| RF-13 | Consulter l'historique des abonnements et des transactions fictives | ABONNEMENTS |
| RF-14 | Conditionner les droits d'accès à la formule active | ABONNEMENTS |
| RF-15 | Afficher le planning des cours collectifs (horaires, présentiel/en ligne, places) | COURS |
| RF-16 | Réserver un cours et annuler une réservation | COURS |
| RF-17 | Gérer les places disponibles et l'historique des réservations | COURS |
| RF-18 | Gérer les coachs, les salles et les cours (admin/coach) | COURS |
| RF-19 | Afficher une carte interactive des 4 salles fictives | SALLES |
| RF-20 | Afficher la page publique détaillée d'une salle | SALLES |
| RF-21 | Attribuer des défis quotidiens et afficher leurs exercices/objectifs | DÉFIS |
| RF-22 | Valider un défi et attribuer récompenses (XP, badges) après validation | DÉFIS |
| RF-23 | Consulter l'historique des défis, les badges et le classement | DÉFIS |
| RF-24 | Afficher la mascotte virtuelle vectorielle | DÉFIS |
| RF-25 | Enregistrer poids, taille et mesures dans l'historique | SANTÉ |
| RF-26 | Calculer l'IMC et présenter graphiques d'évolution | SANTÉ |
| RF-27 | Estimer besoins caloriques et dépenses énergétiques (indicatif) | SANTÉ |
| RF-28 | Définir et suivre des objectifs sportifs personnels | SANTÉ |
| RF-29 | Fournir un dashboard personnel agrégé | ESPACE PERSO |
| RF-30 | Afficher le conseil nutritionnel du jour, menus, recettes et infos | NUTRITION |
| RF-31 | Afficher programmes alimentaires généraux et conseils d'hydratation | NUTRITION |
| RF-32 | Sécuriser l'authentification et les autorisations | SÉCURITÉ |

### 4.3 Exigences non fonctionnelles

| ID | Exigence | Cible / Critère |
|----|----------|-----------------|
| RNF-01 | Performance | Réponses API courantes < 500 ms en local ; pages principales < 2 s |
| RNF-02 | Responsive | Desktop, tablette, mobile sans perte de fonctionnalité |
| RNF-03 | Accessibilité | Contrastes, libellés, navigation clavier, focus visibles |
| RNF-04 | Sécurité | Mots de passe hachés (jamais en clair), contrôle des permissions côté backend, validation Pydantic |
| RNF-05 | Maintenabilité | Séparation routers/services/repositories ; pas de SQL dans les routers |
| RNF-06 | Testabilité | Tests unitaires, intégration, fonctionnels, E2E ; commandes `uv run pytest` et `npm run test:ci` |
| RNF-07 | Robustesse / UX | États loading, empty, error, success sur chaque écran |
| RNF-08 | Compatibilité | Angular Material compatible Angular 22 ; pas de CSS concurrent |
| RNF-09 | Évolutivité | Monolithe modulaire en couches, ajout de fonctionnalités sans refonte |
| RNF-10 | Traçabilité / légalité | Mentions indicatives santé, paiement fictif signalé, comptes démo limités au dev |
| RNF-11 | Portabilité / déploiement | **Docker pour tout** : Dockerfiles + Docker Compose (frontend, backend, PostgreSQL, tests) ; configuration par variables d'environnement |
| RNF-12 | Qualité graphique | Identité Super SPORT, animations discrètes, SVG légers |

---

## 5. Règles de gestion

| ID | Règle |
|----|-------|
| RG01 | Un mot de passe n'est **jamais** stocké en clair ; il est haché avec un algorithme sécurisé. |
| RG02 | Les comptes `admin/admin`, `coach/coach`, `member/member` sont réservés au développement/démonstration et interdits en production. |
| RG03 | Chaque utilisateur possède un et un seul rôle principal : `ADMIN`, `COACH` ou `MEMBER`. |
| RG04 | Les droits d'accès aux fonctionnalités dépendent de la formule active du membre (BASIC < PREMIUM < KING, **hypothèse**). |
| RG05 | Un abonnement possède un statut (actif, expiré, annulé, en attente) et une durée ; l'historique est conservé. |
| RG06 | Le paiement est **simulé** : aucune donnée bancaire réelle n'est collectée ; les transactions fictives sont historisées avec statut accepté/refusé. |
| RG07 | Un cours possède une capacité maximale ; une réservation est refusée si la place n'est plus disponible. |
| RG08 | Un membre ne peut pas réserver deux fois le même cours ni réserver un cours déjà commencé/passé. |
| RG09 | Une annulation libère la place et est tracée dans l'historique. |
| RG10 | Un cours est soit en **présentiel** (dans une salle), soit **en ligne** ; le type est toujours affiché. |
| RG11 | Un cours en présentiel est rattaché à une salle et à un coach ; un cours en ligne est rattaché à un coach. |
| RG12 | Les 4 salles sont fictives, chacune avec coordonnées géographiques, horaires, équipements, cours, coachs et capacité. |
| RG13 | Un défi est attribué par jour ; les récompenses (XP, badges) ne sont attribuées **qu'après validation** des conditions du défi. |
| RG14 | Un badge n'est obtenu qu'une fois ; les points d'expérience s'accumulent et alimentent le classement. |
| RG15 | IMC = poids (kg) / taille² (m) ; le résultat est une estimation indicative, jamais un diagnostic médical. |
| RG16 | Les estimations caloriques et dépenses énergétiques sont présentées comme indicatives. |
| RG17 | Chaque programme sportif possède description, niveau, durée, exercices, objectif, progression et 5 illustrations vectorielles légères ou 1 vidéo maximum par séance. |
| RG18 | Les conseils nutritionnels sont informatifs et ne remplacent pas un suivi médical/diététique. |
| RG19 | Toute opération sensible (gestion utilisateurs, salles, cours) est réservée à l'ADMIN (ou au COACH pour ses propres cours/programmes). |
| RG20 | Les permissions sont toujours contrôlées côté backend, jamais uniquement côté frontend. |
| RG21 | Les entrées utilisateur sont validées (Pydantic côté API, Reactive Forms côté UI). |
| RG22 | Les historiques (réservations, abonnements, transactions, défis, mesures, activités) sont conservés et consultables. |

---

## 6. Parcours et wireframes

### 6.1 Parcours utilisateurs clés

```mermaid
flowchart LR
  A[Visiteur] --> B[Accueil public]
  B --> C[Inscription]
  B --> D[Connexion]
  C --> D
  D --> E[Dashboard membre]
  E --> F[Choisir une formule]
  F --> G[Paiement simulé]
  G -->|Accepté| H[Abonnement actif]
  G -->|Refusé| F
  H --> I[Coaching virtuel]
  H --> J[Planning & réservation]
  H --> K[Défis quotidiens]
  H --> L[Suivi physique]
  H --> M[Nutrition]
  J --> N[Historique réservations]
  K --> O[Validation → XP / badges / classement]
  L --> P[Mesures → IMC → graphiques]
```

**Parcours Admin :** connexion → dashboard admin → gestion utilisateurs / salles / cours / défis / contenus.
**Parcours Coach :** connexion → mes cours / mes programmes → création/modification → participants.

### 6.2 Wireframes (basse fidélité, à décliner en PNG dans `mockups/`)

**Accueil public**

```text
+--------------------------------------------------------------+
| [LOGO SUPER SPORT]   Accueil  Salles  Cours  Abonnements  [Connexion] |
+--------------------------------------------------------------+
|  HERO : "Bougez avec Super SPORT"           [CTA S'inscrire] |
|  [Illustration vectorielle sportive]                         |
+----------------+----------------+----------------+-----------+
| Formule BASIC  | Formule PREMIUM| Formule KING   |  Carte    |
| ...            | ...            | ...            |  salles   |
+----------------+----------------+----------------+-----------+
| Cours à la une     | Défi du jour (mascotte)   | Nutrition  |
+--------------------------------------------------------------+
```

**Connexion / Inscription**

```text
+--------------------------------------------------------------+
|                 [LOGO SUPER SPORT]                            |
|   +----------------------------------------------+            |
|   | Onglets : [Connexion] [Inscription]          |            |
|   | Champ : Email / Username                     |            |
|   | Champ : Mot de passe                         |            |
|   | [Se connecter]  /  [Créer mon compte]        |            |
|   | Mot de passe oublié ?                        |            |
|   +----------------------------------------------+            |
+--------------------------------------------------------------+
```

**Dashboard membre**

```text
+--------------------------------------------------------------+
| [LOGO]  Accueil Dashboard Coaching Cours Défis Suivi Nutrition | [Profil ▾] |
+--------------------------------------------------------------+
| Bonjour {prénom} | Abonnement : PREMIUM (actif jusqu'au ..)   |
+-------------------+----------------------+-------------------+
| Prochain cours    | Défi du jour         | Progression poids |
| [date][salle]     | [mascotte] [Valider] | [mini graphique]  |
+-------------------+----------------------+-------------------+
| Mes programmes    | Mes réservations     | Badges / XP        |
+-------------------+----------------------+-------------------+
```

**Planning et réservation des cours**

```text
+--------------------------------------------------------------+
| Planning des cours     Filtres : [Type ▾] [Salle ▾] [Présentiel/En ligne] |
+--------------------------------------------------------------+
| Horaire | Cours        | Type     | Coach  | Salle/En ligne | Places | Action |
| 09:00   | HIIT matin   | HIIT     | Sarah  | Salle 1        | 8/20   | [Réserver] |
| 10:30   | Yoga flow    | Yoga     | Marc   | En ligne       | 12/30  | [Réserver] |
| 18:00   | CrossFit     | CrossFit | Léa    | Salle 2        | 20/20  | [Complet]   |
+--------------------------------------------------------------+
```

**Salles et carte interactive**

```text
+--------------------------------------------------------------+
| Nos salles                                                   |
| +--------------------------------+  +----------------------+ |
| | Carte Leaflet (pins des 4      |  | Salle 1 - Centre     | |
| | salles fictives)              |  | Adresse, horaires    | |
| |                                |  | Équipements, cours   | |
| |                                |  | [Voir la page]       | |
| +--------------------------------+  +----------------------+ |
+--------------------------------------------------------------+
```

**Défis**

```text
+--------------------------------------------------------------+
| Défi du jour            [Mascotte vectorielle]               |
| Titre / Description / Exercices / Objectif                   |
| Progression : [=====     ]   [Valider le défi]              |
+--------------------------------------------------------------+
| Badges obtenus | Classement des membres (XP)                 |
+--------------------------------------------------------------+
```

**Suivi physique**

```text
+--------------------------------------------------------------+
| Suivi physique                                               |
| Poids [__] kg  Taille [__] cm  [Enregistrer]                |
| IMC estimé : 22,4  (indicatif, non médical)                 |
| [Graphique d'évolution du poids]                             |
| Objectif : [Perdre 3 kg ▾]   Historique des mesures          |
+--------------------------------------------------------------+
```

**Espace administration — utilisateurs**

```text
+--------------------------------------------------------------+
| Admin > Utilisateurs         [Rechercher] [+ Créer]          |
| Rôle : [Tous ▾]                                              |
| Table : Utilisateur | Rôle | Statut | Actions (Modifier/Désactiver) |
+--------------------------------------------------------------+
```

> Les mockups haute fidélité au format PNG (accueil, auth, dashboards admin/membre, users, abonnements, coaching, planning, réservation, salles, défis, suivi, nutrition, profil) sont livrés dans `mockups/pages/`.

---

## 7. Architecture

### 7.1 Style retenu

**Monolithe modulaire en architecture en couches (3 tiers), entièrement conteneurisé avec Docker (Docker Compose)** :

- **Tiers présentation — Frontend** : Angular 22 (SPA) organisée en `core/`, `features/`, `shared/`, avec Angular Material et un système CSS personnalisé.
- **Tiers API / logique métier — Backend** : FastAPI, découpé strictement en `routers → services → repositories`, avec `models`, `schemas`, `core`, `database`.
- **Tiers données** : PostgreSQL via SQLAlchemy 2.x.

### 7.2 Justification

| Critère | Justification |
|---------|---------------|
| Cohérence | L'architecture en couches est **imposée** par `AGENTS.md` §3 ; le style retenu y adhère directement |
| Simplicité | Une seule application backend à déployer, adaptée à une équipe réduite |
| Reproductibilité | Docker pour tout : environnements dev/test identiques (Angular, FastAPI, PostgreSQL) via Docker Compose |
| Séparation des responsabilités | Aucune logique métier ni SQL dans les routers ; accès data centralisé dans les repositories |
| Sécurité | Permissions et validations contrôlées dans les services, authentification dans `core` |
| Testabilité | Chaque couche est testable isolément (unitaires services, intégration repositories, fonctionnels endpoints) |
| Évolutivité | Monolithe **modulaire** par domaine (`auth`, `users`, `subscriptions`, `coaching`, …), extractible plus tard en services si besoin |
| Frontend | Architecture Angular modulaire par feature, composants réutilisables dans `shared`, services API centralisés dans `core` |

### 7.3 Schéma d'architecture

```mermaid
flowchart TB
  subgraph Docker["Docker / Docker Compose"]
    direction TB
    subgraph Client["Conteneur frontend — Navigateur (desktop / tablette / mobile)"]
      UI["Angular 22 — SPA<br/>core / features / shared<br/>Angular Material + CSS + SVG"]
    end

    subgraph API["Conteneur backend — FastAPI"]
      direction TB
      R["Routers — endpoints HTTP<br/>validation Pydantic, codes statut"]
      S["Services — logique métier<br/>règles RG, transactions"]
      REP["Repositories — accès données<br/>requêtes SQLAlchemy"]
      CORE["core — auth, sécurité, permissions, config"]
      MOD["models (SQLAlchemy) + schemas (Pydantic)"]
      R --> S --> REP --> MOD
      S --- CORE
    end

    subgraph DB["Conteneur base de données"]
      PG[("PostgreSQL")]
    end
  end

  EXT["Carte Leaflet (tuiles en ligne)<br/>Paiement simulé interne"]

  UI -->|"HTTP/JSON REST"| R
  REP --> PG
  UI -.-> EXT
  S -.-> EXT
```

### 7.4 Découpage des modules

| Couche | Modules / Répertoires |
|--------|-----------------------|
| Frontend features | `auth`, `dashboard`, `users`, `subscriptions`, `coaching`, `live-classes`, `gyms`, `bookings`, `challenges`, `health-tracking`, `nutrition`, `administration` |
| Backend routers/services/repositories | `users/auth`, `subscriptions/payments`, `coaching`, `classes/bookings`, `gyms`, `challenges`, `health`, `nutrition`, `dashboard` |
| Base de données | Entités : utilisateur, rôle, abonnement, transaction, salle, cours, coach, réservation, programme, séance, exercice, défi, participation, badge, mesure, objectif, contenu nutritionnel |

> Le détail (diagramme entité-association, schéma relationnel PNG, endpoints, permissions) est documenté dans `docs/`.

---

## 8. Product backlog

### 8.1 Epics

| Epic | Nom | Description |
|------|-----|-------------|
| E1 | Socle technique & design system | Mise en place Angular 22 / FastAPI / PostgreSQL, CI, design system, mockups |
| E2 | Comptes, authentification & permissions | Inscription, connexion, rôles, admin users, comptes démo |
| E3 | Salles & carte interactive | 4 salles fictives, pages publiques, carte Leaflet |
| E4 | Abonnements & paiement simulé | Formules, souscription, renouvellement, annulation, transactions fictives, droits par formule |
| E5 | Coaching virtuel | Programmes par niveau/type, détail, progression, médias SVG/vidéo |
| E6 | Cours collectifs & réservations | Planning, réservation/annulation, places, présentiel/en ligne, gestion coachs/cours |
| E7 | Défis, gamification & mascotte | Défis quotidiens, validation, XP, badges, classement, mascotte |
| E8 | Suivi physique & santé | Mesures, IMC, graphiques, objectifs, estimations |
| E9 | Espace personnel & dashboard | Dashboard membre, dashboard admin, historique d'activité |
| E10 | Nutrition | Conseil du jour, menus, recettes, hydratation, programmes |
| E11 | Qualité, sécurité & documentation | Tests complets, E2E, docs architecture/DB/API, audit permissions |

### 8.2 User stories, critères d'acceptation, priorité MoSCoW

Légende MoSCoW : **M** = Must, **S** = Should, **C** = Could, **W** = Won't (MVP).

| US | Epic | En tant que… je veux… afin de… | Critères d'acceptation | MoSCoW | MVP |
|----|------|-------------------------------|------------------------|--------|-----|
| US-01 | E1 | Mettre en place le socle front/back, Docker et la base | Projet Angular + FastAPI démarre via Docker Compose, PostgreSQL conteneurisé connecté, CI lance tests | M | Oui |
| US-02 | E1 | Avoir un design system et les mockups | Palette, typo, composants partagés, mockups PNG clés présents | M | Oui |
| US-03 | E2 | M'inscrire et me connecter | Compte créé, mot de passe haché, session/token, déconnexion, erreurs gérées | M | Oui |
| US-04 | E2 | Gérer mon profil | Modification informations, validation des champs, message succès | M | Oui |
| US-05 | E2 | Gérer les utilisateurs et rôles en admin | Liste/recherche, créer, modifier, désactiver, changer rôle ; accès ADMIN uniquement | M | Oui |
| US-06 | E2 | Réinitialiser mon mot de passe | Demande + jeton simulé + nouveau mot de passe ; ancien invalide | S | Non |
| US-07 | E2 | Disposer des 3 comptes de démo | `admin/admin`, `coach/coach`, `member/member` créés en dev avec rôles corrects | M | Oui |
| US-08 | E3 | Voir les 4 salles sur une carte | Carte Leaflet avec 4 pins, fiche résumé cliquable | M | Oui |
| US-09 | E3 | Consulter la page d'une salle | Nom, adresse, coordonnées, horaires, équipements, cours, coachs, capacité | M | Oui |
| US-10 | E4 | Consulter et comparer les formules | Tableau comparatif BASIC/PREMIUM/KING, avantages visibles | M | Oui |
| US-11 | E4 | Souscrire avec paiement simulé | Choix formule + durée, simulation acceptation/refus, abonnement actif si accepté, transaction historisée, aucune donnée bancaire réelle | M | Oui |
| US-12 | E4 | Renouveler ou annuler mon abonnement | Statuts mis à jour, historique conservé, règles d'accès respectées | M | Oui |
| US-13 | E4 | Voir l'historique de mes abonnements/transactions | Liste chronologique avec statuts | S | Non |
| US-14 | E4 | Restreindre l'accès selon ma formule | Fonctionnalités verrouillées/débloquées côté API selon formule active | M | Oui |
| US-15 | E5 | Parcourir les programmes de coaching | Filtres niveau/type, cartes avec description, durée, objectif | M | Oui |
| US-16 | E5 | Voir le détail d'un programme | Exercices, progression, 5 SVG légers ou 1 vidéo max | M | Oui |
| US-17 | E5 | Suivre ma progression dans un programme | Marquer une séance terminée, progression conservée | S | Non |
| US-18 | E5 | Gérer les programmes en admin/coach | CRUD programmes et séances, validation média | S | Non |
| US-19 | E6 | Consulter le planning des cours | Liste par date/horaire avec type, coach, salle ou en ligne, places restantes | M | Oui |
| US-20 | E6 | Réserver un cours | Réservation refusée si complet/doublon/passé ; place décrémentée ; historique | M | Oui |
| US-21 | E6 | Annuler ma réservation | Place libérée, statut annulé, historique | M | Oui |
| US-22 | E6 | Gérer cours, coachs et salles en admin | CRUD, distinction présentiel/en ligne, capacité | S | Non |
| US-23 | E6 | Distinguer présentiel et en ligne | Badge clair sur planning et détail | M | Oui |
| US-24 | E7 | Recevoir un défi quotidien | Défi du jour avec description, exercices, objectifs, mascotte | M | Oui |
| US-25 | E7 | Valider mon défi et gagner des récompenses | XP/badge attribués seulement après validation ; pas de double attribution | M | Oui |
| US-26 | E7 | Voir mon historique de défis et badges | Liste des défis validés, badges distincts | M | Oui |
| US-27 | E7 | Voir le classement des membres | Classement par XP décroissant | S | Non |
| US-28 | E7 | Gérer les défis en admin | Créer/planifier les défis quotidiens | S | Non |
| US-29 | E8 | Enregistrer mes mesures | Poids, taille valides (>0), date, historique | M | Oui |
| US-30 | E8 | Calculer et visualiser mon IMC et son évolution | IMC = poids/taille², graphique, mention indicative non médicale | M | Oui |
| US-31 | E8 | Estimer mes besoins et dépenses énergétiques | Estimation affichée avec mention indicative | S | Non |
| US-32 | E8 | Définir des objectifs sportifs | Objectif personnel, suivi, historique | S | Non |
| US-33 | E9 | Avoir un dashboard membre | Profil, abonnement actif, programmes, réservations, défi en cours, récompenses, évolution, historique | M | Oui |
| US-34 | E9 | Avoir un dashboard admin | Indicateurs utilisateurs/abonnements/réservations/cours | S | Non |
| US-35 | E10 | Voir le conseil nutritionnel du jour | Contenu quotidien + mention informative | M | Oui |
| US-36 | E10 | Consulter menus, recettes et infos nutritionnelles | Menus types, recettes, infos, hydratation | S | Non |
| US-37 | E10 | Gérer les contenus nutrition en admin | CRUD contenus | C | Non |
| US-38 | E11 | Sécuriser et tester l'ensemble | Tests unit/intégration/fonctionnels, E2E des 8 scénarios, docs | M | Oui |
| US-39 | E11 | Avoir la documentation technique | Architecture, ERD PNG, API, règles, auth/permissions | S | Non |
| US-40 | E1 | Voir l'accueil public | Hero, formules, salles, cours à la une, défi du jour | M | Oui |

### 8.3 Définition du MVP

Le MVP couvre les user stories **Must** :

**US-01, US-02, US-03, US-04, US-05, US-07, US-08, US-09, US-10, US-11, US-12, US-14, US-15, US-16, US-19, US-20, US-21, US-23, US-24, US-25, US-26, US-29, US-30, US-33, US-35, US-38, US-40.**

Un membre peut ainsi : s'inscrire, se connecter, souscrire un abonnement simulé selon une formule, consulter les salles sur carte, suivre des programmes, réserver/annuler des cours, valider un défi quotidien et suivre son poids/IMC, le tout depuis son dashboard. L'admin peut gérer comptes et rôles.

Les stories **Should/Could** (US-06, US-13, US-17, US-18, US-22, US-27, US-28, US-31, US-32, US-34, US-36, US-37, US-39) sont planifiées après le MVP ou en fin de projet.

---

## 9. Estimation

### 9.1 Méthode

- Unités : **story points** (suite de Fibonacci : 1, 2, 3, 5, 8, 13).
- Référence : 1 point ≈ 1 h de travail effectif pour un développeur junior encadré ; vélocité cible **20 pts / sprint** (Hypothèse).
- Pour les stories du MVP prioritaires, découpage en tâches techniques estimées en heures ; les autres sont estimées globalement en points.

### 9.2 Découpage en tâches des stories prioritaires

| US | Tâche | Est. (h) |
|----|-------|----------|
| **US-01** Socle (3 pts) | Init Angular 22 + Material + routes/layout | 2 |
| | Init FastAPI (uv), structure couches, Pydantic | 2 |
| | Dockerisation (Dockerfiles front/back, docker-compose, PostgreSQL) | 3 |
| | Config PostgreSQL + SQLAlchemy 2 + migrations | 2 |
| | CI (pytest + npm test) et scripts | 1 |
| **US-03** Auth (5 pts) | Modèle User + hachage mot de passe | 2 |
| | Endpoints inscription/connexion/déconnexion + JWT | 3 |
| | Guards + intercepteur + écrans login/inscription | 4 |
| | Tests unitaires services + fonctionnels endpoints | 2 |
| **US-05** Admin users (5 pts) | Repository/Service users + permissions ADMIN | 3 |
| | Endpoints CRUD + désactivation + changement rôle | 2 |
| | Écran admin users (liste, création, édition) | 4 |
| | Tests permissions + règles | 2 |
| **US-11** Souscription simulée (8 pts) | Modèles Abonnement + Transaction | 2 |
| | Service formules + règles d'accès par formule | 3 |
| | Service paiement simulé (acceptation/refus, validation démo) | 3 |
| | Endpoints + écran comparaison/souscription | 5 |
| | Tests règles (transitions, refus) | 2 |
| **US-19/US-20** Planning & réservation (8 pts) | Modèles Salle/Cours/Coach/Réservation | 2 |
| | Service disponibilité + règles RG07/RG08/RG09 | 4 |
| | Endpoints planning/réservation/annulation | 2 |
| | Écrans planning + réservation + filtres présentiel/en ligne | 5 |
| | Tests de concurrence/capacité | 2 |
| **US-24/US-25** Défis & validation (5 pts) | Modèles Défi/Participation/Badge/Récompense | 2 |
| | Service attribution quotidienne + validation/rewards | 3 |
| | Endpoints + écran défi du jour + mascotte SVG | 3 |
| | Tests RG13/RG14 | 2 |
| **US-29/US-30** Suivi & IMC (5 pts) | Modèle Mesure + Objectif, calcul IMC | 2 |
| | Endpoints mesures + historique + IMC | 2 |
| | Écran saisie + graphique évolution + mention indicative | 3 |
| | Tests calcul IMC et validation | 2 |

> Total heures des stories découpées : ~100 h ≈ 55 points détaillés.

### 9.3 Estimation en story points du reste du backlog

| US | Story | Points |
|----|-------|--------|
| US-02 | Design system & mockups | 5 |
| US-04 | Profil utilisateur | 3 |
| US-06 | Reset mot de passe (simulé) | 3 |
| US-07 | Comptes de démo | 1 |
| US-08 | Carte Leaflet des salles | 5 |
| US-09 | Page détail d'une salle | 3 |
| US-10 | Comparatif formules | 3 |
| US-12 | Renouvellement / annulation | 5 |
| US-13 | Historique abonnements/transactions | 3 |
| US-14 | Droits d'accès par formule | 5 |
| US-15 | Catalogue programmes | 3 |
| US-16 | Détail programme + médias | 5 |
| US-17 | Progression programme | 5 |
| US-18 | CRUD programmes admin/coach | 5 |
| US-21 | Annulation réservation | 2 |
| US-22 | Gestion cours/coachs/salles admin | 8 |
| US-23 | Badge présentiel/en ligne | 1 |
| US-26 | Historique défis/badges | 3 |
| US-27 | Classement membres | 3 |
| US-28 | Gestion défis admin | 5 |
| US-31 | Estimations énergétiques | 3 |
| US-32 | Objectifs sportifs | 3 |
| US-33 | Dashboard membre | 8 |
| US-34 | Dashboard admin | 5 |
| US-35 | Conseil nutrition du jour | 3 |
| US-36 | Menus, recettes, hydratation | 5 |
| US-37 | Gestion contenus nutrition | 3 |
| US-38 | Tests sécurité & E2E | 8 |
| US-39 | Documentation technique | 5 |
| US-40 | Accueil public | 5 |

**Total prévisionnel backlog : ~200 story points** (dont ~130 pts MVP).

### 9.4 Récapitulatif MVP (estimated)

| Bloc MVP | Points |
|----------|--------|
| Socle + design + accueil (US-01, 02, 40) | 13 |
| Auth + comptes + users admin + démo (US-03, 04, 05, 07) | 14 |
| Salles (US-08, 09) | 8 |
| Abonnements (US-10, 11, 12, 14) | 21 |
| Coaching (US-15, 16) | 8 |
| Cours (US-19, 20, 21, 23) | 13 |
| Défis (US-24, 25, 26) | 11 |
| Santé (US-29, 30) | 8 |
| Dashboard membre (US-33) | 8 |
| Nutrition (US-35) | 3 |
| Tests & E2E (US-38) | 8 |
| **Total MVP** | **≈ 115–130 pts** |

> Fourchette d'incertitude ±20 % ; ajustement après sprint 1 (vélocité réelle).

---

## 10. Plan des sprints

Sprints de **2 semaines**, vélocité cible **20 pts/sprint** (Hypothèse). 6 sprints = 12 semaines.

| Sprint | Durée | Objectif | Stories | Points |
|--------|-------|----------|---------|--------|
| **Sprint 0/1** | S1–S2 | **Socle technique Dockerisé, authentification et accueil public opérationnels** | US-01, US-02, US-03, US-07, US-40 | 14 |
| **Sprint 2** | S3–S4 | **Gestion des utilisateurs et salles consultables sur carte** | US-04, US-05, US-08, US-09 | 14 |
| **Sprint 3** | S5–S6 | **Abonnements avec paiement simulé et droits par formule** | US-10, US-11, US-12, US-14 | 21 |
| **Sprint 4** | S7–S8 | **Réservation de cours collectifs et coaching virtuel** | US-15, US-16, US-19, US-20, US-21, US-23 | 21 |
| **Sprint 5** | S9–S10 | **Défis quotidiens, suivi physique et dashboard membre** | US-24, US-25, US-26, US-29, US-30, US-33, US-35 | 25 (ajustable) |
| **Sprint 6** | S11–S12 | **Stories Should/Could, tests E2E et documentation** | US-06, US-13, US-17, US-27, US-31, US-32, US-34, US-36, US-38, US-39 | ~30 (selon vélocité) |

### 10.1 Jalons

| Jalon | Fin | Contenu livré |
|-------|-----|---------------|
| J1 — Socle | Sprint 1 | App démarre, auth de base, accueil, CI |
| J2 — MVP partiel | Sprint 3 | Utilisateurs, salles, abonnements simulés |
| J3 — **MVP complet** | Sprint 5 | Toutes les stories Must livrées et testées |
| J4 — Version finale | Sprint 6 | Should/Could, E2E (8 scénarios), docs, audits |

### 10.2 Risques et points de vigilance

| Risque | Impact | Mitigation |
|--------|--------|------------|
| Vélocité surestimée (équipe réduite) | Retard du MVP | Priorisation MoSCoW, report des Should/Could, revue fin Sprint 1 |
| Règles de droits par formule non validées (Q02) | Retravail abonnements | Valider Q02 avant Sprint 3 |
| Chargement des médias (SVG/vidéo) | Lenteur | SVG très légers, 1 vidéo max, lazy loading |
| Sécurité des permissions | Failles | Contrôle backend systématique + tests dédiés (US-38) |
| Carte Leaflet hors-ligne | Affichage dégradé | Fallback liste des salles si tuiles indisponibles |
| Conformité santé | Mauvais message | Mentions « estimation indicative » obligatoires dans l'UI |

---

*Fin du document — à mettre à jour après validation client des hypothèses (Q02, Q12, Q13, équipe/délais).*

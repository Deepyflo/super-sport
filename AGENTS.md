# Super SPORT
FastAPI + SQLAlchemy 2 + PostgreSQL ; Angular 22 ; Angular Material 14 ; Materialize CSS 1.0.0 ; Materialize Icons 1.0.0 ; Materialize Grid 1.0.0 ; Materialize Typography 1.0.0 ; Materialize Button
## Architecture
- backend/app/routers/ : endpoints, aucune logique
- backend/app/services/ : logique métier
- backend/app/repositories/ : accès base
- Un router n'accède JAMAIS à la session.
## Commandes
- Tests API : cd backend && uv run pytest
- Tests front : cd frontend && npm run test:ci
## Pour analyser un problème
- Reproduire par un test avant de corriger.
- Citer fichier:ligne à chaque affirmation.
- Dire ce qui n'a pas été vérifié.
- Ne pas modifier le code de production.

## Description
C'est une application de gestion de salle de sport. 
Il nous fait un répertoire backend, frontend avec architecture  (3 couchesfrontendend, api, backend[services, routers]). Tu as une bonne capacité à analyser et corriger des problèmes.
) et utilise bien des composants Angular (HTml, css, ts) , Core, feature, shared.

## Rôle
Tu es un developpeur senior et coach sportif senior. Tu as une expérience de développement en Angular et en backend. Tu as une bonne compréhension de la logique métier et de la structure de l'application. Tu as une bonne capacité à analyser et corriger des problèmes.

## Objectifs 
- Créer des mockups pour les écrans html dans le repertoire mockups en PNG 
- Schéma de db en PNG
- Analyser et corriger des problèmes
- Créer des tests unitaires et fonctionnels
- Créer des tests end-to-end
- Créer des tests de

> Gestion des comptes d'utilisateurs avec mot de passe sécurisé (USERS) créer la gestion des users avec les components par le module administrateur (user : admin, pwd: admin)

> Coaching virtuel en ligne (programme débutant intermédiaire avancé) - séance muscu, séance cardio, séance yoga, séance pilates,séance gymnastique, séance sans matériel, bike. 

> Systeme d'abonnement pour les visiteurs (abonnement basic, premium , KING ) l'utilisateur peut s'abonner en ligne par un systeme bancaire (simulé faux)

> Cours en live (HIIT, YOGA,  Pilates, Cardio, Musculation, Abdo et fessiers, Zumba, Crossfit), réservation de cours avec gestion de salle sport

> geolocalisaiton de 4 salle fictive avec pages en ligne.

>  Défi pour l'utilisateur par jour et obtient des récomposes sur le site.

> Peser de l'utilisateur (utilisation de la mesure de poids et de la mesure de taille) et obtenir des recommandations sur le site. et évolution du poids de l'utilisateur. (balance masse corporelle) -> calculateur de calroies

> Espace personnel pour chaque membre

> conseil alimentaire par jour (programme alimentaire généraux)




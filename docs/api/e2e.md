# Tests End-to-End

## Outil recommandé

**Playwright** (TypeScript, `@playwright/test`) est recommandé : compatible avec Angular 22 et la stack Node/npm déjà utilisée, il permet des scénarios navigateur sur l'application dockerisée (`http://localhost:8080`) et des assertions sur les réponses API. Alternative possible : **Cypress** ; les tests fonctionnels backend Pytest couvrent déjà les règles métier au niveau API.

Non installé par défaut afin de ne pas alourdir les dépendances ; installation suggérée :

```bash
cd frontend
npm install -D @playwright/test
npx playwright install chromium
```

## Prérequis

```bash
docker compose up --build
```

L'application est disponible sur `http://localhost:8080` avec les données de démonstration.

## Scénarios

1. **Connexion administrateur** — aller sur `/login`, cliquer sur « Admin » (remplit `admin/admin`), se connecter, vérifier l'arrivée sur `/app/dashboard` et la présence du lien « Gérer les utilisateurs ».
2. **Création d'un utilisateur** — en tant qu'ADMIN, ouvrir `/app/users`, créer `e2e_member` avec rôle MEMBER, vérifier l'apparition dans le tableau.
3. **Connexion membre** — se déconnecter, se connecter avec `member/member`, vérifier le tableau de bord et l'absence d'abonnement actif.
4. **Souscription à un abonnement** — ouvrir `/app/subscriptions`, choisir PREMIUM, payer avec `4242424242424242` (accepter) puis tester `4242424242420000` (refus simulé), vérifier l'abonnement actif et l'historique des transactions.
5. **Réservation d'un cours** — ouvrir `/app/classes`, réserver un cours avec places disponibles, vérifier la confirmation dans « Mes prochains cours ».
6. **Participation à un défi** — ouvrir `/app/challenges`, rejoindre le défi du jour, saisir la valeur cible, vérifier le passage « Validé » et le gain d'XP.
7. **Enregistrement du poids** — ouvrir `/app/health`, saisir un poids et éventuellement une taille, vérifier la mesure dans l'historique et la mise à jour de l'IMC / du graphique.
8. **Consultation du tableau de bord** — revenir sur `/app/dashboard`, vérifier la cohérence des indicateurs (XP, abonnement actif, dernière mesure, réservation à venir, défi du jour).
9. **Messagerie instantanée** — ouvrir `/app/messaging`, sélectionner un membre, envoyer un message et vérifier sa réception en temps réel dans une seconde session connectée avec l'autre compte (par exemple `member` et `ines`).

## Critères de succès

- Aucune erreur console bloquante.
- Les états loading/empty/error ne restent pas bloqués.
- Les données persistent après rechargement de la page (PostgreSQL + JWT en localStorage).

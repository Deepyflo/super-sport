# Règles métier

## Abonnements et droits d'accès

- Trois formules : **BASIC** (2 réservations/semaine, pas de cours en ligne, pas de coaching), **PREMIUM** (5 réservations/semaine, cours en ligne, coaching), **KING** (réservations illimitées, durée 90 jours, tous les programmes).
- Un utilisateur ne peut avoir qu'un seul abonnement actif à la fois ; la souscription est refusée s'il en existe déjà un (statut `ACTIVE` non expiré).
- Droits de coaching : programme `BEGINNER` accessible dès BASIC, `INTERMEDIATE` dès PREMIUM, `ADVANCED` réservé à KING. Le catalogue est public, le détail exige un abonnement adapté.
- Les cours en ligne ne sont réservables qu'avec une formule `has_online_classes` (PREMIUM/KING).
- Le quota de réservations hebdomadaires est contrôlé côté service à chaque réservation.

## Paiement simulé

- Aucun établissement bancaire réel n'est contacté ; aucun numéro de carte complet n'est stocké (seuls les 4 derniers chiffres sont conservés).
- Carte fictive se terminant par `0000` → paiement `DECLINED`, la souscription reste `PENDING` et la réponse contient `success: false` et `subscription: null`.
- Autre numéro fictif → paiement `SUCCESS`, abonnement `ACTIVE` calculé sur la durée de la formule.
- Toutes les transactions (acceptées ou refusées) restent dans l'historique `payments`.

## Cours collectifs et réservations

- Chaque cours possède une capacité ; les places restantes = `capacity - réservations CONFIRMED`.
- Un membre ne peut pas réserver deux fois le même cours ni un cours complet ou passé.
- L'annulation libère la place et passe la réservation en `CANCELLED` avec horodatage.
- Les cours en ligne (`is_online = true`) sont distingués des cours en présentiel rattachés à une salle.
- Seuls ADMIN et COACH peuvent créer des cours.

## Défis quotidiens

- Un défi par date ; un utilisateur ne peut rejoindre un même défi qu'une seule fois.
- La progression ne peut pas diminuer.
- La récompense (`xp_reward`, badge) n'est créditée **qu'une seule fois**, lorsque `progress_value >= target_value` ; l'utilisateur passe `COMPLETED`, reçoit l'XP et le niveau est recalculé.
- Avant d'atteindre l'objectif, `xp_awarded` reste à 0.

## Suivi physique et santé

- IMC = poids (kg) / taille² (m), arrondi à une décimale ; taille issue de la mesure ou du profil.
- Les besoins caloriques et la dépense énergétique sont des **estimations indicatives** (formule de Harris-Benedict simplifiée / activité modérée), jamais des diagnostics médicaux.
- Les objectifs peuvent être `ACTIVE`, `ACHIEVED` ou `ABANDONED` ; l'atteinte est enregistrée via la mise à jour de l'objectif.

## Nutrition

- Conseils, recettes et menus sont **informatifs** et ne remplacent pas un avis médical ou diététique.
- Les valeurs nutritionnelles des recettes sont indicatives.

## Messagerie instantanée

- Réservée aux utilisateurs authentifiés et actifs ; un membre ne peut pas s'envoyer de message à lui-même ni écrire à un compte désactivé/introuvable.
- Le corps du message est nettoyé des espaces superflus, limité à 2 000 caractères et ne peut pas être vide.
- Un utilisateur ne voit que les conversations auxquelles il participe ; marquer comme lu ne concerne que les messages qui lui sont adressés.
- Les nouveaux messages et accusés de lecture sont diffusés en temps réel par WebSocket aux deux participants ; le JWT est vérifié à la connexion.

## Authentification et sécurité

- Mots de passe hachés bcrypt ; jamais de stockage en clair ni de retour dans les schémas API.
- Jeton JWT Bearer (HS256, expiration 24 h par défaut).
- Compte désactivé (`is_active = false`) : connexion refusée et jeton invalidé.
- Inscription publique : rôle imposé `MEMBER`. Un utilisateur ne peut pas modifier son propre rôle ni se désactiver via l'administration.
- Un utilisateur ne peut annuler/renouveler que ses propres abonnements et consulter/modifier que ses propres données de santé et réservations.

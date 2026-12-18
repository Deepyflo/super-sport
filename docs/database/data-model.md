# Modèle de données

16 tables PostgreSQL/SQLAlchemy. Diagrammes : `erd.png` (entité-association) et `relational-schema.png` (schéma relationnel avec clés et cardinalités) — les PNG couvrent le modèle initial ; la table `messages` ajoutée pour la messagerie est détaillée ci-dessous.

## Utilisateurs et comptes

- **users** : `id` PK, `username` UQ, `email` UQ, `hashed_password`, `first_name`, `last_name`, `role` (ADMIN/COACH/MEMBER), `is_active`, `phone`, `birth_date`, `height_cm`, `fitness_goal`, `avatar_url`, `xp`, `created_at`.
- **plans** : `id` PK, `code` UQ (BASIC/PREMIUM/KING), `name`, `price_cents`, `description`, `features` (JSON), `max_bookings_per_week`, `has_coaching`, `has_online_classes`, `color`.
- **subscriptions** : `id` PK, `user_id` FK→users, `plan_id` FK→plans, `status` (ACTIVE/PENDING/CANCELLED/EXPIRED), `start_date`, `end_date`, `auto_renew`, `created_at`.
- **payments** : `id` PK, `subscription_id` FK→subscriptions, `user_id` FK→users, `amount_cents`, `currency`, `status` (SUCCESS/DECLINED), `reference` UQ, `card_last4`, `message`, `created_at`.

Cardinalités : `users (1)—(0..N) subscriptions`, `plans (1)—(0..N) subscriptions`, `subscriptions (1)—(0..N) payments`, `users (1)—(0..N) payments`.

## Coaching virtuel

- **programs** : `id` PK, `coach_id` FK→users (nullable), `title`, `slug` UQ, `description`, `level` (BEGINNER/INTERMEDIATE/ADVANCED), `session_type` (STRENGTH/CARDIO/YOGA/PILATES/GYMNASTICS/BODYWEIGHT/BIKE), `duration_min`, `objective`, `progression`, `video_url`, `images` (JSON, 5 max), `is_active`.
- **exercises** : `id` PK, `program_id` FK→programs, `name`, `description`, `sets`, `reps`, `duration_sec`, `rest_sec`, `position`.

Cardinalités : `users (0..1)—(0..N) programs` (coach), `programs (1)—(1..N) exercises`.

## Salles et cours collectifs

- **gyms** : `id` PK, `name`, `slug` UQ, `description`, `address`, `city`, `postal_code`, `latitude`, `longitude`, `opening_hours` (JSON), `equipment` (JSON), `capacity`, `image_url`, `phone`.
- **live_classes** : `id` PK, `title`, `class_type` (HIIT/YOGA/PILATES/CARDIO/STRENGTH/ABS_GLUTES/ZUMBA/CROSSFIT), `coach_id` FK→users, `gym_id` FK→gyms (nullable si en ligne), `is_online`, `start_at`, `duration_min`, `capacity`, `room`, `description`, `stream_url`.
- **bookings** : `id` PK, `user_id` FK→users, `live_class_id` FK→live_classes, `status` (CONFIRMED/CANCELLED), `created_at`, `cancelled_at`.

Cardinalités : `gyms (1)—(0..N) live_classes`, `users (0..1)—(0..N) live_classes` (coach), `users (1)—(0..N) bookings`, `live_classes (1)—(0..N) bookings`.

## Défis

- **challenges** : `id` PK, `title`, `description`, `exercise_description`, `target_value`, `unit`, `xp_reward`, `badge`, `difficulty` (EASY/MEDIUM/HARD), `challenge_date` UQ, `mascot_hint`.
- **challenge_participations** : `id` PK, `user_id` FK→users, `challenge_id` FK→challenges, `status` (IN_PROGRESS/COMPLETED), `progress_value`, `xp_awarded`, `completed_at`, `created_at`. Contrainte d'unicité `(user_id, challenge_id)`.

Cardinalités : `users (1)—(0..N) challenge_participations`, `challenges (1)—(0..N) challenge_participations`.

## Suivi physique

- **measurements** : `id` PK, `user_id` FK→users, `weight_kg`, `height_cm`, `bmi`, `body_fat_pct`, `notes`, `measured_at`.
- **goals** : `id` PK, `user_id` FK→users, `title`, `target_value`, `current_value`, `unit`, `deadline`, `status` (ACTIVE/ACHIEVED/ABANDONED), `created_at`.

Cardinalités : `users (1)—(0..N) measurements`, `users (1)—(0..N) goals`.

## Messagerie instantanée

- **messages** : `id` PK, `sender_id` FK→users, `recipient_id` FK→users, `body` (texte), `created_at`, `read_at` (nullable). Index composite `(sender_id, recipient_id, created_at)` pour l'historique des conversations.

Cardinalités : `users (1)—(0..N) messages` comme expéditeur et `users (1)—(0..N) messages` comme destinataire.

## Nutrition

- **nutrition_tips** : `id` PK, `title`, `content`, `category`, `icon`, `tip_date` UQ.
- **recipes** : `id` PK, `title`, `description`, `meal_type` (BREAKFAST/LUNCH/DINNER/SNACK), `calories`, `protein_g`, `carbs_g`, `fat_g`, `prep_min`, `ingredients` (JSON), `steps` (JSON), `image_url`.

Tables de référence indépendantes (pas de FK).

## Règles de suppression

- Suppression en cascade (`ON DELETE CASCADE`) pour les données rattachées à un utilisateur (abonnements, paiements, réservations, participations, mesures, objectifs, messages).
- `SET NULL` pour les références facultatives (`programs.coach_id`, `live_classes.coach_id`, `live_classes.gym_id`).
- `CASCADE` de `programs` vers `exercises`, de `subscriptions` vers `payments`, de `live_classes` vers `bookings`.

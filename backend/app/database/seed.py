"""Jeu de données de démonstration (idempotent)."""

from datetime import UTC, date, datetime, timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.challenge import Challenge, Difficulty
from app.models.coaching import Exercise, Program, ProgramLevel, SessionType
from app.models.gym import Gym
from app.models.health import Goal, GoalStatus, Measurement
from app.models.live_class import ClassType, LiveClass
from app.models.nutrition import NutritionTip, Recipe
from app.models.subscription import Plan, PlanCode
from app.models.user import User, UserRole

IMAGES = [f"/assets/coaching/exercise-{index}.svg" for index in range(1, 6)]


def _users(db: Session) -> dict[str, User]:
    existing = {user.username: user for user in db.scalars(select(User)).all()}
    if existing:
        return existing

    definitions = [
        ("admin", "admin@supersport.fr", "admin", "Alex", "Admin", UserRole.ADMIN, 1200),
        ("coach", "coach@supersport.fr", "coach", "Sofia", "Martin", UserRole.COACH, 800),
        ("member", "member@supersport.fr", "member", "Lucas", "Bernard", UserRole.MEMBER, 340),
        ("karim", "karim@supersport.fr", "coach123", "Karim", "Benali", UserRole.COACH, 650),
        ("lea", "lea@supersport.fr", "coach123", "Léa", "Petit", UserRole.COACH, 720),
        ("ines", "ines@supersport.fr", "member123", "Inès", "Roux", UserRole.MEMBER, 980),
        ("marc", "marc@supersport.fr", "member123", "Marc", "Dubois", UserRole.MEMBER, 560),
    ]
    users: dict[str, User] = {}
    for username, email, password, first_name, last_name, role, xp in definitions:
        user = User(
            username=username,
            email=email,
            hashed_password=hash_password(password),
            first_name=first_name,
            last_name=last_name,
            role=role,
            xp=xp,
            height_cm=178 if username == "member" else None,
            fitness_goal="Prendre du muscle" if username == "member" else None,
        )
        db.add(user)
        users[username] = user
    db.flush()
    return users


def _plans(db: Session) -> None:
    if db.scalar(select(func.count(Plan.id))):
        return
    db.add_all(
        [
            Plan(
                code=PlanCode.BASIC,
                name="BASIC",
                price_cents=2990,
                description="L'essentiel pour démarrer en salle",
                features=["Accès aux 4 salles", "2 réservations par semaine", "Programmes débutant", "Suivi du poids"],
                max_bookings_per_week=2,
                has_coaching=False,
                has_online_classes=False,
                color="#38bdf8",
            ),
            Plan(
                code=PlanCode.PREMIUM,
                name="PREMIUM",
                price_cents=4990,
                description="Le meilleur équilibre sport & coaching",
                features=["5 réservations par semaine", "Cours en ligne", "Coaching virtuel complet", "Défis et badges"],
                max_bookings_per_week=5,
                has_coaching=True,
                has_online_classes=True,
                color="#ff6b00",
            ),
            Plan(
                code=PlanCode.KING,
                name="KING",
                price_cents=8990,
                description="L'expérience Super SPORT sans limite",
                features=["Réservations illimitées", "Tous les programmes avancés", "Cours en ligne", "Badge KING & accès prioritaire"],
                max_bookings_per_week=999,
                has_coaching=True,
                has_online_classes=True,
                color="#facc15",
            ),
        ]
    )


def _gyms(db: Session) -> dict[str, Gym]:
    gyms = [
        Gym(
            name="Super SPORT République",
            slug="paris-republique",
            description="Notre salle historique au cœur de Paris, avec un plateau musculation de 400 m² et un studio de cours collectifs.",
            address="18 avenue de la République",
            city="Paris",
            postal_code="75011",
            latitude=48.8676,
            longitude=2.3631,
            opening_hours={"lun-ven": "06:00 - 23:00", "sam": "08:00 - 21:00", "dim": "09:00 - 19:00"},
            equipment=["Musculation", "Cardio", "CrossFit", "Studio yoga", "Sauna"],
            capacity=180,
            image_url="/assets/gyms/paris.svg",
            phone="01 44 55 66 77",
        ),
        Gym(
            name="Super SPORT Bastille",
            slug="paris-bastille",
            description="Une salle fictive du 11e arrondissement dédiée au cardio, à la musculation et aux cours collectifs.",
            address="24 boulevard Beaumarchais",
            city="Paris",
            postal_code="75011",
            latitude=48.8539,
            longitude=2.3687,
            opening_hours={"lun-ven": "06:30 - 23:00", "sam": "08:00 - 21:00", "dim": "09:00 - 19:00"},
            equipment=["Musculation", "Cardio", "HIIT", "Studio Pilates", "Casiers"],
            capacity=150,
            image_url="/assets/gyms/paris.svg",
            phone="01 45 67 78 89",
        ),
        Gym(
            name="Super SPORT Part-Dieu",
            slug="lyon-part-dieu",
            description="Un espace lumineux de 1 200 m² à deux pas de la gare, idéal pour les pauses actives.",
            address="5 rue de Bonnel",
            city="Lyon",
            postal_code="69003",
            latitude=45.7607,
            longitude=4.8595,
            opening_hours={"lun-ven": "06:30 - 22:30", "sam": "08:00 - 20:00", "dim": "09:00 - 18:00"},
            equipment=["Musculation", "Cardio", "Bike", "Pilates", "Vestiaires premium"],
            capacity=140,
            image_url="/assets/gyms/lyon.svg",
            phone="04 72 11 22 33",
        ),
        Gym(
            name="Super SPORT Vieux-Port",
            slug="marseille-vieux-port",
            description="Face au port, une salle tournée vers le cardio et les cours en plein air le week-end.",
            address="12 quai du Port",
            city="Marseille",
            postal_code="13002",
            latitude=43.2951,
            longitude=5.3743,
            opening_hours={"lun-ven": "06:00 - 22:00", "sam": "08:00 - 20:00", "dim": "09:00 - 17:00"},
            equipment=["Cardio", "HIIT", "Zumba", "Boxe", "Terrasse"],
            capacity=120,
            image_url="/assets/gyms/marseille.svg",
            phone="04 91 33 44 55",
        ),
        Gym(
            name="Super SPORT Grand Place",
            slug="lille-grand-place",
            description="Au centre de Lille, une salle conviviale avec un grand studio et un espace coaching.",
            address="8 place du Général de Gaulle",
            city="Lille",
            postal_code="59000",
            latitude=50.6365,
            longitude=3.0635,
            opening_hours={"lun-ven": "06:30 - 22:00", "sam": "08:00 - 20:00", "dim": "09:00 - 18:00"},
            equipment=["Musculation", "CrossFit", "Yoga", "Abdos-fessiers", "Espace détente"],
            capacity=100,
            image_url="/assets/gyms/lille.svg",
            phone="03 20 55 66 77",
        ),
    ]
    existing = {gym.slug: gym for gym in db.scalars(select(Gym)).all()}
    missing = [gym for gym in gyms if gym.slug not in existing]
    db.add_all(missing)
    db.flush()
    if missing:
        existing.update({gym.slug: gym for gym in missing})
    return existing


def _programs(db: Session, users: dict[str, User]) -> None:
    if db.scalar(select(func.count(Program.id))):
        return
    catalog = [
        {
            "title": "Full Body Force",
            "slug": "full-body-force",
            "coach": "coach",
            "level": ProgramLevel.BEGINNER,
            "session_type": SessionType.STRENGTH,
            "duration_min": 45,
            "objective": "Renforcer l'ensemble du corps",
            "description": "Un programme complet pour construire des bases solides en musculation, avec une progression sur 4 semaines.",
            "progression": "Semaine 1 : 3 séries légères. Semaine 2 : +2,5 kg. Semaine 3 : 4 séries. Semaine 4 : décharge active.",
            "exercises": [
                ("Squat gobelet", "4", "10", 0, 60),
                ("Développé haltères", "4", "10", 0, 60),
                ("Tirage horizontal", "3", "12", 0, 45),
                ("Fentes alternées", "3", "10/jambe", 0, 45),
                ("Gainage planche", "3", "45 s", 45, 30),
            ],
        },
        {
            "title": "Cardio Express 20",
            "slug": "cardio-express-20",
            "coach": "karim",
            "level": ProgramLevel.BEGINNER,
            "session_type": SessionType.CARDIO,
            "duration_min": 20,
            "objective": "Améliorer l'endurance cardiovasculaire",
            "description": "20 minutes efficaces pour faire monter le cœur et brûler des calories, sans matériel.",
            "progression": "Semaine 1 : 30 s effort / 30 s repos. Semaine 2 : 40/20. Semaine 3 : 45/15. Semaine 4 : séance continue.",
            "exercises": [
                ("Jumping jacks", "4", "40 s", 40, 20),
                ("Montées de genoux", "4", "40 s", 40, 20),
                ("Squats sautés", "3", "30 s", 30, 30),
                ("Mountain climbers", "3", "30 s", 30, 30),
                ("Marche rapide", "1", "3 min", 180, 0),
            ],
        },
        {
            "title": "Yoga du matin",
            "slug": "yoga-du-matin",
            "coach": "lea",
            "level": ProgramLevel.BEGINNER,
            "session_type": SessionType.YOGA,
            "duration_min": 30,
            "objective": "Mobilité et sérénité",
            "description": "Une routine douce pour réveiller le corps, ouvrir les hanches et retrouver de l'énergie.",
            "progression": "Ajoutez 5 minutes de respiration consciente chaque semaine et approfondissez les postures.",
            "exercises": [
                ("Salutation au soleil", "3", "1 cycle", 120, 20),
                ("Chien tête en bas", "3", "45 s", 45, 20),
                ("Guerrier II", "2", "45 s/côté", 90, 20),
                ("Posture de l'enfant", "1", "2 min", 120, 0),
                ("Respiration alternée", "1", "3 min", 180, 0),
            ],
        },
        {
            "title": "Pilates Core",
            "slug": "pilates-core",
            "coach": "lea",
            "level": ProgramLevel.INTERMEDIATE,
            "session_type": SessionType.PILATES,
            "duration_min": 40,
            "objective": "Renforcer la sangle abdominale",
            "description": "Un travail profond du centre du corps pour améliorer la posture et la stabilité.",
            "progression": "Semaine 1 : mouvements lents. Semaine 2 : ajout d'élastique. Semaine 3 : enchaînements. Semaine 4 : séance complète.",
            "exercises": [
                ("Hundred", "3", "30 s", 30, 20),
                ("Roll up", "3", "8", 0, 30),
                ("Single leg stretch", "3", "10/côté", 0, 20),
                ("Planche sur avant-bras", "3", "40 s", 40, 30),
                ("Étirement chat-vache", "1", "2 min", 120, 0),
            ],
        },
        {
            "title": "Gymnastique au sol",
            "slug": "gymnastique-au-sol",
            "coach": "coach",
            "level": ProgramLevel.INTERMEDIATE,
            "session_type": SessionType.GYMNASTICS,
            "duration_min": 35,
            "objective": "Coordination et souplesse",
            "description": "Des mouvements de gymnastique accessibles pour développer agilité, équilibre et contrôle corporel.",
            "progression": "Progressez des roulades aux appuis renversés, en sécurisant chaque étape.",
            "exercises": [
                ("Roulade avant", "3", "6", 0, 45),
                ("Équilibre unipodal", "3", "30 s/côté", 60, 30),
                ("Pont", "3", "20 s", 20, 40),
                ("ATR contre mur", "3", "20 s", 20, 45),
                ("Étirements complets", "1", "3 min", 180, 0),
            ],
        },
        {
            "title": "Sans matériel Total",
            "slug": "sans-materiel-total",
            "coach": "karim",
            "level": ProgramLevel.INTERMEDIATE,
            "session_type": SessionType.BODYWEIGHT,
            "duration_min": 30,
            "objective": "Force fonctionnelle à la maison",
            "description": "Un circuit au poids du corps pour travailler haut, bas du corps et gainage sans équipement.",
            "progression": "Semaine 1 : 3 tours. Semaine 2 : 4 tours. Semaine 3 : variantes difficiles. Semaine 4 : AMRAP 20 min.",
            "exercises": [
                ("Pompes", "4", "12", 0, 45),
                ("Squats", "4", "15", 0, 45),
                ("Fentes", "3", "12/jambe", 0, 40),
                ("Dips sur chaise", "3", "10", 0, 45),
                ("Gainage latéral", "3", "30 s/côté", 60, 30),
            ],
        },
        {
            "title": "Bike Power",
            "slug": "bike-power",
            "coach": "coach",
            "level": ProgramLevel.ADVANCED,
            "session_type": SessionType.BIKE,
            "duration_min": 50,
            "objective": "Puissance et endurance sur vélo",
            "description": "Une séance de cycling intense en intervalles pour repousser vos limites.",
            "progression": "Augmentez la résistance de 5 % chaque semaine et réduisez les récupérations de 10 s.",
            "exercises": [
                ("Échauffement progressif", "1", "8 min", 480, 0),
                ("Sprints assis", "6", "30 s", 30, 30),
                ("Montée en danseuse", "4", "45 s", 45, 30),
                ("Intervalles seuil", "5", "1 min", 60, 30),
                ("Retour au calme", "1", "5 min", 300, 0),
            ],
        },
    ]
    for item in catalog:
        program = Program(
            coach_id=users[item["coach"]].id,
            title=item["title"],
            slug=item["slug"],
            description=item["description"],
            level=item["level"],
            session_type=item["session_type"],
            duration_min=item["duration_min"],
            objective=item["objective"],
            progression=item["progression"],
            images=IMAGES,
            video_url=None,
        )
        db.add(program)
        db.flush()
        for position, (name, sets, reps, duration, rest) in enumerate(item["exercises"], start=1):
            db.add(
                Exercise(
                    program_id=program.id,
                    name=name,
                    description=f"Exécutez {name.lower()} en contrôlant la respiration.",
                    sets=int(sets),
                    reps=reps,
                    duration_sec=duration or None,
                    rest_sec=rest,
                    position=position,
                )
            )


def _classes(db: Session, users: dict[str, User], gyms: dict[str, Gym]) -> None:
    coaches = [users["coach"], users["karim"], users["lea"]]
    gym_slugs = list(gyms.keys())
    today = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
    if not db.scalar(select(func.count(LiveClass.id))):
        plan = [
            (ClassType.HIIT, "HIIT Brûle-graisses", False, 18, "Studio 1"),
            (ClassType.YOGA, "Yoga Flow", False, 15, "Studio yoga"),
            (ClassType.CROSSFIT, "CrossFit WOD", False, 16, "Box"),
            (ClassType.ZUMBA, "Zumba Party", False, 24, "Grand studio"),
            (ClassType.PILATES, "Pilates Mat", True, 30, "En ligne"),
            (ClassType.STRENGTH, "Musculation guidée", False, 12, "Plateau"),
            (ClassType.ABS_GLUTES, "Abdos & Fessiers", True, 40, "En ligne"),
            (ClassType.CARDIO, "Cardio Boxe", False, 20, "Studio 2"),
        ]
        index = 0
        for day in range(7):
            for slot, hour in enumerate((7, 12, 18)):
                class_type, title, online, capacity, room = plan[(index + slot) % len(plan)]
                start = today + timedelta(days=day, hours=hour)
                db.add(
                    LiveClass(
                        title=title,
                        class_type=class_type,
                        coach_id=coaches[index % len(coaches)].id,
                        gym_id=None if online else gyms[gym_slugs[index % len(gym_slugs)]].id,
                        is_online=online,
                        start_at=start,
                        duration_min=45,
                        capacity=capacity,
                        room=room,
                        description=f"{title} animé par un coach Super SPORT. Pensez à arriver 10 minutes en avance.",
                        stream_url="https://super-sport.example/live" if online else None,
                    )
                )
                index += 1

    bastille = gyms.get("paris-bastille")
    if bastille:
        existing_titles = set(
            db.scalars(select(LiveClass.title).where(LiveClass.gym_id == bastille.id)).all()
        )
        bastille_classes = [
            ("HIIT Bastille Express", ClassType.HIIT, 18, 18, "Studio HIIT"),
            ("Pilates Bastille", ClassType.PILATES, 12, 19, "Studio Pilates"),
        ]
        for title, class_type, capacity, hour, room in bastille_classes:
            if title not in existing_titles:
                db.add(
                    LiveClass(
                        title=title,
                        class_type=class_type,
                        coach_id=coaches[0].id,
                        gym_id=bastille.id,
                        is_online=False,
                        start_at=today + timedelta(days=2, hours=hour),
                        duration_min=45,
                        capacity=capacity,
                        room=room,
                        description=f"{title} animé par un coach Super SPORT à la salle Bastille.",
                        stream_url=None,
                    )
                )


def _challenges(db: Session) -> None:
    if db.scalar(select(func.count(Challenge.id))):
        return
    catalog = [
        ("Défi Pompes", "Enchaînez un maximum de pompes propres.", "Pompes complètes, dos droit, poitrine proche du sol.", 30, "reps", 60, "Bras de fer", Difficulty.MEDIUM),
        ("Défi Squats", "30 squats pour réveiller les jambes.", "Descendez jusqu'à ce que les cuisses soient parallèles au sol.", 30, "reps", 50, "Jambes d'acier", Difficulty.EASY),
        ("Défi Planche", "Tenez la planche le plus longtemps possible.", "Gainage actif, bassin aligné, respiration régulière.", 60, "sec", 70, "Gainage solide", Difficulty.MEDIUM),
        ("Défi Jumping Jacks", "100 jumping jacks pour le cardio.", "Restez sur l'avant des pieds, genoux légèrement fléchis.", 100, "reps", 80, "Cardio king", Difficulty.EASY),
        ("Défi Burpees", "20 burpees, chrono libre.", "Pompe complète puis saut vertical, gardez le rythme.", 20, "reps", 100, "Burpee hero", Difficulty.HARD),
        ("Défi Gainage latéral", "45 secondes de chaque côté.", "Hanches hautes, corps aligné, ne bloquez pas la respiration.", 45, "sec", 60, "Core de fer", Difficulty.MEDIUM),
    ]
    today = datetime.now(UTC).date()
    for offset in range(30):
        title, description, exercise, target, unit, xp, badge, difficulty = catalog[offset % len(catalog)]
        db.add(
            Challenge(
                title=f"{title} J+{offset}" if offset else title,
                description=description,
                exercise_description=exercise,
                target_value=target,
                unit=unit,
                xp_reward=xp,
                badge=badge,
                difficulty=difficulty,
                challenge_date=today + timedelta(days=offset),
                mascot_hint="Super Fox est prêt ! Chaque répétition compte.",
            )
        )


def _health(db: Session, users: dict[str, User]) -> None:
    if db.scalar(select(func.count(Measurement.id))):
        return
    member = users["member"]
    today = datetime.now(UTC)
    weights = [79.5, 79.0, 78.4, 78.6, 77.9, 77.5]
    for index, weight in enumerate(weights):
        db.add(
            Measurement(
                user_id=member.id,
                weight_kg=weight,
                height_cm=178,
                bmi=round(weight / (1.78**2), 1),
                body_fat_pct=18.5 - index * 0.2,
                notes="Mesure hebdomadaire",
                measured_at=today - timedelta(weeks=len(weights) - index - 1),
            )
        )
    db.add_all(
        [
            Goal(
                user_id=member.id,
                title="Atteindre 75 kg",
                target_value=75,
                current_value=77.5,
                unit="kg",
                deadline=today.date() + timedelta(days=90),
                status=GoalStatus.ACTIVE,
            ),
            Goal(
                user_id=member.id,
                title="Faire 50 pompes",
                target_value=50,
                current_value=22,
                unit="reps",
                deadline=today.date() + timedelta(days=60),
                status=GoalStatus.ACTIVE,
            ),
        ]
    )


def _nutrition(db: Session) -> None:
    if db.scalar(select(func.count(NutritionTip.id))):
        return
    tips = [
        ("Hydratation avant tout", "Buvez au moins 1,5 L d'eau par jour et 500 ml supplémentaires par heure d'effort.", "HYDRATATION", "water_drop"),
        ("Protéines à chaque repas", "Répartissez 20 à 30 g de protéines sur 3 repas pour favoriser la récupération.", "PROTEINES", "egg"),
        ("Le pouvoir des fibres", "Ajoutez légumes et légumineuses pour une satiété durable et une bonne digestion.", "FIBRES", "eco"),
        ("Glucides intelligents", "Privilégiez les glucides complexes (riz complet, avoine) autour des séances.", "ENERGIE", "bolt"),
        ("Bons gras, bons réflexes", "Huile d'olive, avocat, noix : des portions modérées pour le cœur et les hormones.", "LIPIDES", "spa"),
        ("Collation post-entraînement", "Associez protéines et glucides dans l'heure suivant l'effort pour bien récupérer.", "RECUPERATION", "fitness_center"),
        ("Mangez en conscience", "Prenez 20 minutes par repas, sans écran, pour mieux écouter votre faim.", "COMPORTEMENT", "self_improvement"),
    ]
    today = datetime.now(UTC).date()
    for index, (title, content, category, icon) in enumerate(tips):
        db.add(
            NutritionTip(
                title=title,
                content=content,
                category=category,
                icon=icon,
                tip_date=today - timedelta(days=len(tips) - index - 1),
            )
        )
    recipes = [
        ("Bowl poulet quinoa", "Un bowl complet riche en protéines et fibres.", "LUNCH", 620, 42, 58, 20, 20,
         ["150 g de quinoa cuit", "150 g de poulet grillé", "1/2 avocat", "Tomates cerises", "Jus de citron"],
         ["Cuire le quinoa.", "Griller le poulet.", "Assembler le bowl et assaisonner."]),
        ("Omelette aux légumes", "Petit-déjeuner protéiné prêt en 10 minutes.", "BREAKFAST", 380, 26, 12, 25, 10,
         ["3 œufs", "Poivron", "Épinards", "1 c. à café d'huile d'olive"],
         ["Battre les œufs.", "Faire revenir les légumes.", "Verser les œufs et cuire à feu doux."]),
        ("Saumon et patate douce", "Un dîner équilibré et réconfortant.", "DINNER", 560, 38, 45, 22, 30,
         ["150 g de saumon", "1 patate douce", "Brocoli", "Citron et herbes"],
         ["Rôtir la patate douce 25 min.", "Cuire le saumon 12 min.", "Servir avec le brocoli vapeur."]),
        ("Smoothie vert protéiné", "Une collation vitaminée après la séance.", "SNACK", 280, 20, 30, 8, 5,
         ["1 banane", "Épinards", "200 ml de lait d'amande", "1 c. à soupe de graines de chia"],
         ["Mixer tous les ingrédients.", "Ajouter des glaçons et servir."]),
        ("Salade lentilles feta", "Fibres, protéines végétales et fraîcheur.", "LUNCH", 480, 24, 48, 18, 15,
         ["150 g de lentilles cuites", "50 g de feta", "Concombre", "Menthe", "Huile d'olive"],
         ["Rincer les lentilles.", "Couper les légumes.", "Mélanger et assaisonner."]),
        ("Yaourt grec et fruits rouges", "Le dessert léger par excellence.", "SNACK", 220, 18, 22, 6, 5,
         ["150 g de yaourt grec", "100 g de fruits rouges", "1 c. à café de miel"],
         ["Verser le yaourt dans un bol.", "Ajouter les fruits et le miel."]),
    ]
    for title, description, meal_type, calories, protein, carbs, fat, prep, ingredients, steps in recipes:
        db.add(
            Recipe(
                title=title,
                description=description,
                meal_type=meal_type,
                calories=calories,
                protein_g=protein,
                carbs_g=carbs,
                fat_g=fat,
                prep_min=prep,
                ingredients=ingredients,
                steps=steps,
                image_url="/assets/nutrition/recipe.svg",
            )
        )


def seed_demo_data(db: Session) -> None:
    """Crée les données de démonstration si la base est vide."""
    users = _users(db)
    _plans(db)
    gyms = _gyms(db)
    _programs(db, users)
    _classes(db, users, gyms)
    _challenges(db)
    _health(db, users)
    _nutrition(db)
    db.commit()


if __name__ == "__main__":
    from app.database.session import SessionLocal

    with SessionLocal() as session:
        seed_demo_data(session)
    print("Données de démonstration créées.")

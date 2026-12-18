"""Schémas de base de données : ERD et schéma relationnel."""
from __future__ import annotations

from PIL import Image, ImageDraw

from common import (BG, BLUE, BORDER, F, GREEN, LINE, MUTED, NAVY, ORANGE,
                    ORANGE_DARK, ORANGE_LIGHT, PURPLE, SLATE, SOFT, T, TEAL,
                    WHITE, YELLOW, badge, new_page, rr, save)

# (table, couleur en-tête, couleur texte en-tête, [(clé, colonne, type)])
TABLES = {
    "users": (ORANGE, WHITE, [
        ("PK", "id", "int"), ("UQ", "username", "varchar(50)"), ("UQ", "email", "varchar(255)"),
        ("", "hashed_password", "varchar(255)"), ("", "first_name", "varchar(80)"),
        ("", "last_name", "varchar(80)"), ("", "role", "ADMIN|COACH|MEMBER"),
        ("", "is_active", "bool"), ("", "phone", "varchar(30)"), ("", "birth_date", "date"),
        ("", "height_cm", "float"), ("", "fitness_goal", "varchar(255)"), ("", "xp", "int"),
        ("", "created_at", "timestamptz"),
    ]),
    "plans": (ORANGE, WHITE, [
        ("PK", "id", "int"), ("UQ", "code", "BASIC|PREMIUM|KING"), ("", "name", "varchar(60)"),
        ("", "price_cents", "int"), ("", "description", "varchar(255)"), ("", "features", "json"),
        ("", "max_bookings_per_week", "int"), ("", "has_coaching", "bool"),
        ("", "has_online_classes", "bool"), ("", "color", "varchar(20)"),
    ]),
    "subscriptions": (ORANGE, WHITE, [
        ("PK", "id", "int"), ("FK", "user_id", "→ users.id"), ("FK", "plan_id", "→ plans.id"),
        ("", "status", "ACTIVE|PENDING|…"), ("", "start_date", "date"), ("", "end_date", "date"),
        ("", "auto_renew", "bool"), ("", "created_at", "timestamptz"),
    ]),
    "payments": (ORANGE, WHITE, [
        ("PK", "id", "int"), ("FK", "subscription_id", "→ subscriptions.id"),
        ("FK", "user_id", "→ users.id"), ("", "amount_cents", "int"), ("", "currency", "varchar(3)"),
        ("", "status", "SUCCESS|DECLINED"), ("UQ", "reference", "varchar(40)"),
        ("", "card_last4", "varchar(4)"), ("", "message", "varchar(255)"), ("", "created_at", "timestamptz"),
    ]),
    "programs": (PURPLE, WHITE, [
        ("PK", "id", "int"), ("FK", "coach_id", "→ users.id"), ("", "title", "varchar(150)"),
        ("UQ", "slug", "varchar(150)"), ("", "description", "text"), ("", "level", "BEGINNER|…"),
        ("", "session_type", "7 types"), ("", "duration_min", "int"), ("", "objective", "varchar(255)"),
        ("", "progression", "text"), ("", "video_url", "varchar(255)"), ("", "images", "json (5 max)"),
        ("", "is_active", "bool"),
    ]),
    "exercises": (PURPLE, WHITE, [
        ("PK", "id", "int"), ("FK", "program_id", "→ programs.id"), ("", "name", "varchar(120)"),
        ("", "description", "text"), ("", "sets", "int"), ("", "reps", "varchar(30)"),
        ("", "duration_sec", "int"), ("", "rest_sec", "int"), ("", "position", "int"),
    ]),
    "gyms": (BLUE, WHITE, [
        ("PK", "id", "int"), ("UQ", "slug", "varchar(120)"), ("", "name", "varchar(120)"),
        ("", "description", "text"), ("", "address", "varchar(255)"), ("", "city", "varchar(120)"),
        ("", "postal_code", "varchar(20)"), ("", "latitude", "float"), ("", "longitude", "float"),
        ("", "opening_hours", "json"), ("", "equipment", "json"), ("", "capacity", "int"),
        ("", "image_url", "varchar(255)"), ("", "phone", "varchar(30)"),
    ]),
    "live_classes": (BLUE, WHITE, [
        ("PK", "id", "int"), ("", "title", "varchar(150)"), ("", "class_type", "8 types"),
        ("FK", "coach_id", "→ users.id"), ("FK", "gym_id", "→ gyms.id"), ("", "is_online", "bool"),
        ("", "start_at", "timestamptz"), ("", "duration_min", "int"), ("", "capacity", "int"),
        ("", "room", "varchar(80)"), ("", "description", "text"), ("", "stream_url", "varchar(255)"),
    ]),
    "bookings": (BLUE, WHITE, [
        ("PK", "id", "int"), ("FK", "user_id", "→ users.id"), ("FK", "live_class_id", "→ live_classes.id"),
        ("", "status", "CONFIRMED|CANCELLED"), ("", "created_at", "timestamptz"),
        ("", "cancelled_at", "timestamptz"),
    ]),
    "challenges": (YELLOW, NAVY, [
        ("PK", "id", "int"), ("", "title", "varchar(150)"), ("", "description", "text"),
        ("", "exercise_description", "text"), ("", "target_value", "int"), ("", "unit", "varchar(30)"),
        ("", "xp_reward", "int"), ("", "badge", "varchar(80)"), ("", "difficulty", "EASY|MEDIUM|HARD"),
        ("UQ", "challenge_date", "date"), ("", "mascot_hint", "varchar(255)"),
    ]),
    "challenge_participations": (YELLOW, NAVY, [
        ("PK", "id", "int"), ("FK", "user_id", "→ users.id"), ("FK", "challenge_id", "→ challenges.id"),
        ("", "status", "IN_PROGRESS|COMPLETED"), ("", "progress_value", "int"),
        ("", "xp_awarded", "int"), ("", "completed_at", "timestamptz"), ("", "created_at", "timestamptz"),
    ]),
    "measurements": (GREEN, WHITE, [
        ("PK", "id", "int"), ("FK", "user_id", "→ users.id"), ("", "weight_kg", "float"),
        ("", "height_cm", "float"), ("", "bmi", "float"), ("", "body_fat_pct", "float"),
        ("", "notes", "text"), ("", "measured_at", "timestamptz"),
    ]),
    "goals": (GREEN, WHITE, [
        ("PK", "id", "int"), ("FK", "user_id", "→ users.id"), ("", "title", "varchar(150)"),
        ("", "target_value", "float"), ("", "current_value", "float"), ("", "unit", "varchar(30)"),
        ("", "deadline", "date"), ("", "status", "ACTIVE|ACHIEVED|ABANDONED"), ("", "created_at", "timestamptz"),
    ]),
    "nutrition_tips": (TEAL, WHITE, [
        ("PK", "id", "int"), ("", "title", "varchar(150)"), ("", "content", "text"),
        ("", "category", "varchar(50)"), ("", "icon", "varchar(50)"), ("UQ", "tip_date", "date"),
    ]),
    "recipes": (TEAL, WHITE, [
        ("PK", "id", "int"), ("", "title", "varchar(150)"), ("", "description", "text"),
        ("", "meal_type", "BREAKFAST|LUNCH|…"), ("", "calories", "int"), ("", "protein_g", "int"),
        ("", "carbs_g", "int"), ("", "fat_g", "int"), ("", "prep_min", "int"),
        ("", "ingredients", "json"), ("", "steps", "json"), ("", "image_url", "varchar(255)"),
    ]),
}


# ============================ ERD ============================
def erd() -> None:
    W, H = 2040, 1640
    img, d = new_page(W, H)
    d.rectangle((0, 0, W, 82), fill=NAVY)
    T(d, 40, 16, "Super SPORT — Diagramme Entité-Association (ERD)", 28, WHITE, "bold")
    T(d, 40, 52, "15 tables · clés primaires (PK), clés étrangères (FK) et cardinalités (1 — N)", 14, "#cbd5e1")
    dy = 82

    boxes = {
        "users": (60, 80, 400, 400),
        "challenges": (560, 80, 900, 290),
        "plans": (1060, 80, 1400, 260),
        "payments": (1580, 80, 1960, 285),
        "programs": (60, 545, 400, 770),
        "exercises": (560, 545, 900, 730),
        "subscriptions": (1060, 500, 1400, 705),
        "gyms": (60, 960, 400, 1190),
        "live_classes": (560, 900, 920, 1135),
        "bookings": (1060, 900, 1400, 1075),
        "challenge_participations": (1580, 900, 1960, 1115),
        "measurements": (60, 1280, 400, 1460),
        "goals": (560, 1280, 900, 1460),
        "nutrition_tips": (1060, 1280, 1400, 1460),
        "recipes": (1580, 1280, 1960, 1490),
    }

    def P(x, y, ox=0, oy=0):
        return (x + ox, y + oy + dy)

    # relations : (points relatifs, position étiquette 1, position étiquette N)
    relations = [
        ([(400, 200), (480, 200), (480, 510), (1060, 510)], (410, 190), (1042, 498)),
        ([(200, 80), (200, 40), (1800, 40), (1800, 80)], (212, 78), (1806, 76)),
        ([(230, 400), (230, 545)], (242, 410), (242, 520)),
        ([(400, 360), (485, 360), (485, 1010), (560, 1010)], (406, 346), (538, 996)),
        ([(400, 320), (1000, 320), (1000, 960), (1060, 960)], (406, 306), (1038, 946)),
        ([(240, 80), (240, 25), (2010, 25), (2010, 950), (1960, 950)], (246, 62), (1972, 924)),
        ([(60, 360), (25, 360), (25, 1370), (60, 1370)], (66, 368), (66, 1344)),
        ([(280, 400), (540, 400), (540, 1370), (560, 1370)], (292, 388), (544, 1344)),
        ([(1230, 260), (1230, 500)], (1244, 272), (1244, 474)),
        ([(1400, 580), (1500, 580), (1500, 160), (1580, 160)], (1410, 566), (1562, 146)),
        ([(400, 640), (560, 640)], (410, 626), (538, 626)),
        ([(400, 1040), (560, 1040)], (410, 1026), (538, 1026)),
        ([(920, 1000), (1060, 1000)], (930, 986), (1040, 986)),
        ([(900, 200), (990, 200), (990, 1150), (1770, 1150), (1770, 1115)],
         (908, 252), (1752, 1122)),
    ]
    for pts, p1, pn in relations:
        d.line([(x, y + dy) for x, y in pts], fill=SLATE, width=2, joint="curve")
        for (lx, ly), label in ((p1, "1"), (pn, "N")):
            cx, cy = lx, ly + dy
            rr(d, (cx - 11, cy - 10, cx + 11, cy + 10), 6, fill=NAVY if label == "1" else ORANGE)
            d.text((cx, cy - 1), label, font=F(11, "bold"), fill=WHITE, anchor="mm")

    # boîtes entités
    key_display = {
        "users": ["id", "username", "email", "hashed_password", "first_name / last_name", "role", "is_active", "xp"],
        "plans": ["id", "code", "name", "price_cents", "max_bookings_per_week", "has_coaching", "has_online_classes"],
        "subscriptions": ["id", "user_id", "plan_id", "status", "start_date → end_date", "auto_renew"],
        "payments": ["id", "subscription_id", "user_id", "amount_cents / currency", "status", "reference", "card_last4"],
        "programs": ["id", "coach_id", "title / slug", "level", "session_type", "duration_min", "objective", "images (json)"],
        "exercises": ["id", "program_id", "name", "sets / reps", "duration_sec / rest_sec", "position"],
        "gyms": ["id", "slug / name", "address / city", "latitude / longitude", "opening_hours (json)", "equipment (json)", "capacity"],
        "live_classes": ["id", "title", "class_type", "coach_id", "gym_id", "is_online", "start_at", "capacity / room"],
        "bookings": ["id", "user_id", "live_class_id", "status", "cancelled_at"],
        "challenges": ["id", "title", "target_value / unit", "xp_reward / badge", "difficulty", "challenge_date", "mascot_hint"],
        "challenge_participations": ["id", "user_id", "challenge_id", "status", "progress_value", "xp_awarded", "completed_at"],
        "measurements": ["id", "user_id", "weight_kg / height_cm", "bmi", "body_fat_pct", "measured_at"],
        "goals": ["id", "user_id", "title", "target_value / current_value", "unit / deadline", "status"],
        "nutrition_tips": ["id", "title", "content", "category / icon", "tip_date"],
        "recipes": ["id", "title", "meal_type", "calories / protein_g", "carbs_g / fat_g", "ingredients (json)", "steps (json)"],
    }
    for name, (x0, y0, x1, y1) in boxes.items():
        color, fg, _ = TABLES[name]
        x0, y0, x1, y1 = x0, y0 + dy, x1, y1 + dy
        rr(d, (x0 + 2, y0 + 3, x1 + 2, y1 + 3), 14, fill="#dfe6ee")
        rr(d, (x0, y0, x1, y1), 14, fill=WHITE, outline=BORDER)
        rr(d, (x0, y0, x1, y0 + 38), 14, fill=color)
        d.rectangle((x0, y0 + 24, x1, y0 + 38), fill=color)
        T(d, x0 + 14, y0 + 10, name, 15, fg, "bold")
        T(d, x1 - 12, y0 + 12, "TABLE", 9, fg, "bold", anchor="ra")
        yy = y0 + 48
        for col in key_display[name]:
            is_pk = col == "id"
            is_fk = col.endswith("_id") and col != "id"
            if is_pk:
                badge(d, x0 + 12, yy, "PK", YELLOW, NAVY, 9, 16, 5)
                T(d, x0 + 46, yy + 1, col, 12, NAVY, "bold")
            elif is_fk:
                badge(d, x0 + 12, yy, "FK", BLUE, WHITE, 9, 16, 5)
                T(d, x0 + 46, yy + 1, col, 12, NAVY, "semibold")
            else:
                d.ellipse((x0 + 20, yy + 5, x0 + 28, yy + 13), fill="#cbd5e1")
                T(d, x0 + 46, yy + 1, col, 12, "#334155")
            yy += 21

    T(d, 40, H - 34, "Légende : PK = clé primaire · FK = clé étrangère · 1 = côté parent · N = côté enfant · "
                    "Les tables nutrition sont indépendantes.", 13, SLATE)
    save(img, "docs/database/erd.png")


# ============================ SCHÉMA RELATIONNEL ============================
def relational_schema() -> None:
    W, H = 2120, 1920
    img, d = new_page(W, H)
    d.rectangle((0, 0, W, 110), fill=NAVY)
    T(d, 50, 24, "Super SPORT — Schéma relationnel", 32, WHITE, "bold")
    T(d, 50, 68, "15 relations · clés primaires (PK), clés étrangères (FK), contraintes d'unicité (UQ) et types", 15, "#cbd5e1")

    order = ["users", "plans", "subscriptions", "payments", "programs", "exercises", "gyms",
             "live_classes", "bookings", "challenges", "challenge_participations",
             "measurements", "goals", "nutrition_tips", "recipes"]
    col_w, card_h, gap = 650, 310, 26
    x_starts = [50, 50 + col_w + 35, 50 + 2 * (col_w + 35)]
    for idx, name in enumerate(order):
        col = idx // 5
        row = idx % 5
        x0 = x_starts[col]
        y0 = 145 + row * (card_h + gap)
        x1, y1 = x0 + col_w, y0 + card_h
        color, fg, cols = TABLES[name]
        rr(d, (x0 + 2, y0 + 3, x1 + 2, y1 + 3), 16, fill="#dfe6ee")
        rr(d, (x0, y0, x1, y1), 16, fill=WHITE, outline=BORDER)
        rr(d, (x0, y0, x1, y0 + 44), 16, fill=color)
        d.rectangle((x0, y0 + 26, x1, y0 + 44), fill=color)
        T(d, x0 + 18, y0 + 11, name, 18, fg, "bold")
        T(d, x1 - 16, y0 + 14, f"{len(cols)} colonnes", 12, fg, "semibold", anchor="ra")
        yy = y0 + 54
        max_cols = 14 if name in ("users", "gyms") else 13
        for key, colname, ctype in cols[:max_cols]:
            if key:
                kbg = YELLOW if key == "PK" else (BLUE if key == "FK" else "#fde68a")
                kfg = NAVY if key != "FK" else WHITE
                badge(d, x0 + 16, yy, key, kbg, kfg, 9, 16, 5)
            else:
                d.ellipse((x0 + 22, yy + 5, x0 + 30, yy + 13), fill="#cbd5e1")
            T(d, x0 + 54, yy + 1, colname, 13, NAVY, "bold" if key == "PK" else "semibold")
            T(d, x1 - 16, yy + 2, ctype if ctype != "→" else "", 11, SLATE, anchor="ra")
            # afficher la cible FK à la place du type si cible
            if "→" in ctype:
                T(d, x1 - 16, yy + 1, ctype, 12, BLUE, "semibold", anchor="ra")
            yy += 17

    # bandeau cardinalités
    fy = H - 148
    rr(d, (50, fy, W - 50, H - 32), 16, fill=ORANGE_LIGHT, outline="#fed7aa")
    T(d, 72, fy + 16, "Cardinalités principales", 16, ORANGE_DARK, "bold")
    lines = [
        "users (1) — (0..N) subscriptions · plans (1) — (0..N) subscriptions · subscriptions (1) — (0..N) payments · users (1) — (0..N) payments",
        "users (0..1) — (0..N) programs (coach) · programs (1) — (1..N) exercises · users (0..1) — (0..N) live_classes (coach) · gyms (1) — (0..N) live_classes",
        "live_classes (1) — (0..N) bookings · users (1) — (0..N) bookings · challenges (1) — (0..N) challenge_participations · users (1) — (0..N) challenge_participations",
        "users (1) — (0..N) measurements · users (1) — (0..N) goals · nutrition_tips et recipes : tables de référence indépendantes",
    ]
    for i, line in enumerate(lines):
        T(d, 72, fy + 46 + i * 21, line, 12.5, "#7c2d12")
    save(img, "docs/database/relational-schema.png")

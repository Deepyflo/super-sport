"""Maquettes : coaching, planning, réservation, salles."""
from __future__ import annotations

from common import (BG, BLUE, BLUE_LIGHT, BORDER, F, GREEN, GREEN_LIGHT, MUTED,
                    NAVY, NAVY2, ORANGE, ORANGE_DARK, ORANGE_LIGHT, PURPLE,
                    PURPLE_LIGHT, RED, RED_LIGHT, SLATE, SOFT, T, WHITE, YELLOW,
                    app_shell, badge, button, card, field, icon_circle, logo,
                    new_page, paragraph, progress, rr, save)

PROGRAMS = [
    ("Full Body Débutant", "Débutant", "Musculation", "30 min", "Renforcement général", "Cardio", "#16a34a", "#dcfce7", ORANGE),
    ("Cardio Express", "Débutant", "Cardio", "25 min", "Endurance et énergie", "Cardio", "#16a34a", "#dcfce7", BLUE),
    ("Yoga Flow Matinal", "Débutant", "Yoga", "30 min", "Souplesse et respiration", "Cardio", "#16a34a", "#dcfce7", "#0d9488"),
    ("Renfo Intermédiaire", "Intermédiaire", "Musculation", "45 min", "Force et tonicité", "Cardio", ORANGE, ORANGE_LIGHT, ORANGE),
    ("Pilates Gainage", "Intermédiaire", "Pilates", "40 min", "Sangles abdominales", "Cardio", ORANGE, ORANGE_LIGHT, PURPLE),
    ("HIIT Avancé", "Avancé", "Cardio", "35 min", "Explosivité et cardio", "Cardio", RED, RED_LIGHT, RED),
]


def draw_map(d, box, pins, attribution=True, small=False):
    x0, y0, x1, y1 = box
    rr(d, box, 14, fill="#e8eef2", outline=BORDER)
    w, h = x1 - x0, y1 - y0

    def R(ax, ay, bx, by, fill, out=None, r=6):
        rx0, ry0 = x0 + ax * w, y0 + ay * h
        rx1, ry1 = x0 + bx * w, y0 + by * h
        rr(d, (rx0, ry0, rx1, ry1), r, fill=fill, outline=out)

    # parcs et eau
    R(0.06, 0.10, 0.26, 0.34, "#cfe8d5", r=10)
    R(0.70, 0.62, 0.93, 0.86, "#cfe8d5", r=10)
    d.polygon([(x0 + 0.0 * w, y0 + 0.68 * h), (x0 + 0.35 * w, y0 + 0.43 * h),
               (x0 + 0.40 * w, y0 + 0.47 * h), (x0 + 0.05 * w, y0 + 0.76 * h)], fill="#bfdbfe")
    # îlots
    blocks = [(0.30, 0.10, 0.44, 0.28), (0.48, 0.10, 0.66, 0.28), (0.74, 0.08, 0.92, 0.26),
              (0.08, 0.40, 0.24, 0.58), (0.30, 0.36, 0.46, 0.56), (0.52, 0.32, 0.68, 0.52),
              (0.74, 0.34, 0.92, 0.54), (0.48, 0.62, 0.64, 0.84), (0.08, 0.82, 0.28, 0.94)]
    for b in blocks:
        R(*b, "#dbe4ec", "#cbd5e1", 5)
    # routes
    for yy in (0.33, 0.60, 0.88):
        d.line((x0, y0 + yy * h, x1, y0 + yy * h), fill=WHITE, width=9 if not small else 6)
    for xx in (0.27, 0.47, 0.70):
        d.line((x0 + xx * w, y0, x0 + xx * w, y1), fill=WHITE, width=8 if not small else 5)
    d.line((x0 + 0.04 * w, y0 + 0.02 * h, x0 + 0.96 * w, y0 + 0.96 * h), fill="#f8fafc", width=4)
    # repères
    for fx, fy, label, active in pins:
        px, py = x0 + fx * w, y0 + fy * h
        d.ellipse((px - 16, py + 12, px + 8, py + 24), fill="#cbd5e1")
        color = NAVY if active else ORANGE
        r = 16 if active else 14
        d.ellipse((px - r, py - r, px + r, py + r), fill=color, outline=WHITE, width=3)
        d.polygon([(px - 7, py + r - 3), (px + 7, py + r - 3), (px, py + r + 11)], fill=color)
        T(d, px, py - 1, label, 10 if not small else 9, WHITE, "bold", anchor="mm")
        if active:
            tw = int(d.textlength(label, font=F(11, "bold"))) + 22
            rr(d, (px - tw / 2, py - 48, px + tw / 2, py - 24), 8, fill=WHITE, outline=BORDER)
            T(d, px, py - 37, label, 11, NAVY, "bold", anchor="mm")
    if attribution:
        T(d, x1 - 12, y1 - 14, "© OpenStreetMap", 10, SLATE, anchor="ra")


def _chip(d, x, y, label, active=False, bg=ORANGE, h=30):
    w = int(d.textlength(label, font=F(12, "bold"))) + 28
    rr(d, (x, y, x + w, y + h), h // 2, fill=NAVY if active else WHITE, outline=None if active else BORDER)
    T(d, x + w / 2, y + h / 2 - 1, label, 12, WHITE if active else NAVY, "bold", anchor="mm")
    return w


def coaching() -> None:
    img, d, c = app_shell("coaching", "Programmes sportifs en ligne",
                          "Musculation, cardio, yoga, pilates, gymnastique, sans matériel ou bike : trouvez la séance qui vous correspond.",
                          "COACHING VIRTUEL", role="MEMBER", height=1040)
    x, w = c["x"], c["w"]
    y = c["y"]
    rr(d, (x, y, x + w, y + 44), 12, fill=BLUE_LIGHT)
    T(d, x + 18, y + 22, "Accès selon votre formule : Débutant inclus dès BASIC · Intermédiaire dès PREMIUM · Avancé avec KING.", 12.5, "#1e40af", "semibold", anchor="lm")
    fy = y + 58
    card(d, (x, fy, x + w, fy + 128), fill=WHITE)
    T(d, x + 20, fy + 14, "NIVEAU", 10.5, SLATE, "bold")
    cx = x + 20
    for lab, act in [("Tous", True), ("Débutant", False), ("Intermédiaire", False), ("Avancé", False)]:
        cx += _chip(d, cx, fy + 34, lab, act) + 8
    T(d, x + 20, fy + 76, "TYPE DE SÉANCE", 10.5, SLATE, "bold")
    cx = x + 20
    for i, lab in enumerate(["Tous", "Musculation", "Cardio", "Yoga", "Pilates", "Sans matériel", "Bike"]):
        cx += _chip(d, cx, fy + 96, lab, i == 0, ORANGE, 26) + 8

    gy = fy + 148
    cw = (w - 2 * 16) / 3
    for i, (name, level, stype, dur, objective, _, lbg, lfg, accent) in enumerate(PROGRAMS):
        col, row = i % 3, i // 3
        px = x + col * (cw + 16)
        py = gy + row * 274
        card(d, (px, py, px + cw, py + 258), fill=WHITE, outline=BORDER)
        rr(d, (px + 1, py + 1, px + cw - 1, py + 92), 17, fill=lfg)
        d.rectangle((px + 1, py + 50, px + cw - 1, py + 92), fill=lfg)
        # illustration vectorielle simple
        d.ellipse((px + cw - 108, py + 14, px + cw - 42, py + 80), fill=accent)
        d.ellipse((px + cw - 96, py + 26, px + cw - 54, py + 68), fill=WHITE)
        d.line((px + cw - 86, py + 47, px + cw - 64, py + 47), fill=accent, width=6)
        d.line((px + cw - 75, py + 36, px + cw - 75, py + 58), fill=accent, width=6)
        badge(d, px + 14, py + 14, level, lbg, WHITE, 10, 22, 9)
        badge(d, px + 14, py + 56, stype, WHITE, NAVY, 10, 22, 9)
        T(d, px + 18, py + 108, name, 17.5, NAVY, "bold")
        T(d, px + 18, py + 136, f"{stype} · {dur}", 12, SLATE, "semibold")
        paragraph(d, px + 18, py + 158, "Séance guidée étape par étape, avec échauffement, exercices et récupération.", cw - 36, 12, SLATE, lh=17)
        T(d, px + 18, py + 204, "Objectif : " + objective, 12, ORANGE_DARK, "bold")
        button(d, px + 18, py + 220, 150, "Découvrir le programme", "outline", 30, 11)
    save(img, "mockups/pages/08-coaching-virtuel.png")


def program_detail() -> None:
    img, d, c = app_shell("coaching", "Détail du programme",
                          "Illustrations, progression et exercices de la séance.",
                          "COACHING VIRTUEL", role="MEMBER", height=1080)
    x, w = c["x"], c["w"]
    y = c["y"]
    T(d, x, y - 4, "←  Tous les programmes", 13, ORANGE_DARK, "bold")
    hy = y + 24
    rr(d, (x, hy, x + w, hy + 196), 18, fill=NAVY)
    d.ellipse((x + w - 220, hy - 30, x + w + 40, hy + 226), fill=NAVY2)
    bx = x + 26
    for lab, bg, fg in [("Intermédiaire", ORANGE, WHITE), ("Musculation", "#334155", WHITE), ("45 min", "#334155", WHITE)]:
        bx += badge(d, bx, hy + 22, lab, bg, fg, 11, 24, 10) + 8
    T(d, x + 26, hy + 62, "Renfo Intermédiaire — Full Body", 30, WHITE, "bold")
    paragraph(d, x + 26, hy + 106, "Un programme complet pour développer la force et la tonicité musculaire, "
              "adapté aux pratiquants déjà à l'aise avec les bases.", 760, 14, "#cbd5e1", lh=21)
    T(d, x + 26, hy + 164, "◆ Objectif : Force et tonicité", 13, YELLOW, "bold")

    gy = hy + 216
    lw = 520
    card(d, (x, gy, x + lw, gy + 500))
    T(d, x + 22, gy + 20, "Illustrations de la séance", 17, NAVY, "bold")
    tw = (lw - 44 - 2 * 12) / 3
    colors = [(ORANGE_LIGHT, ORANGE), (BLUE_LIGHT, BLUE), (GREEN_LIGHT, GREEN), (PURPLE_LIGHT, PURPLE), ("#fef9c3", "#a16207")]
    for i in range(5):
        col, row = i % 3, i // 3
        ix = x + 22 + col * (tw + 12)
        iy = gy + 58 + row * 114
        rr(d, (ix, iy, ix + tw, iy + 100), 12, fill=colors[i][0], outline=BORDER)
        cx, cy = ix + tw / 2, iy + 44
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=colors[i][1])
        d.rectangle((cx - 30, cy - 4, cx - 16, cy + 4), fill=WHITE)
        d.rectangle((cx + 16, cy - 4, cx + 30, cy + 4), fill=WHITE)
        d.line((cx - 12, cy, cx + 12, cy), fill=WHITE, width=5)
        T(d, ix + tw / 2, iy + 82, f"Exercice {i + 1}", 11, SLATE, "semibold", anchor="mm")
    rr(d, (x + 22, gy + 300, x + lw - 22, gy + 356), 10, fill=SOFT)
    T(d, x + 38, gy + 318, "Vidéo de démonstration", 12, NAVY, "bold")
    T(d, x + 38, gy + 336, "1 vidéo maximum par séance · 5 illustrations vectorielles légères", 11, SLATE)
    T(d, x + 22, gy + 376, "Progression", 14, NAVY, "bold")
    paragraph(d, x + 22, gy + 400, "Semaines 1-2 : 3 séries par exercice, repos 60 s. Semaines 3-4 : +2 répétitions ou +5 % de charge. "
              "Écoutez vos sensations et échauffez-vous 10 minutes avant chaque séance.", lw - 44, 12.5, SLATE, lh=19)

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, gy, rx + rw, gy + 500))
    T(d, rx + 22, gy + 20, "Exercices (5)", 17, NAVY, "bold")
    exos = [
        ("Squat gobelet", "3 séries · 12 reps · repos 60 s"),
        ("Développé couché haltères", "4 séries · 10 reps · repos 75 s"),
        ("Fentes marchées", "3 séries · 12 reps · repos 60 s"),
        ("Rowing buste penché", "3 séries · 12 reps · repos 60 s"),
        ("Gainage planche", "3 séries · 45 s · repos 45 s"),
    ]
    ey = gy + 64
    for i, (name, detail) in enumerate(exos):
        rr(d, (rx + 20, ey, rx + rw - 20, ey + 68), 12, fill="#f8fafc", outline=BORDER)
        d.ellipse((rx + 34, ey + 18, rx + 66, ey + 50), fill=NAVY)
        T(d, rx + 50, ey + 33, str(i + 1), 13, YELLOW, "bold", anchor="mm")
        T(d, rx + 80, ey + 14, name, 14.5, NAVY, "bold")
        T(d, rx + 80, ey + 38, detail, 12, SLATE, "semibold")
        ey += 78
    T(d, rx + 22, gy + 462, "Échauffement 10 min · Retour au calme 5 min", 12, MUTED)
    save(img, "mockups/pages/09-programme-detail.png")


def planning() -> None:
    img, d, c = app_shell("classes", "Planning des cours en direct",
                          "Cours en salle ou diffusés en ligne : réservez votre place selon votre formule d'abonnement.",
                          "COURS COLLECTIFS", role="MEMBER", height=1130)
    x, w = c["x"], c["w"]
    y = c["y"]
    card(d, (x, y, x + w, y + 78), fill=WHITE)
    field(d, x + 18, y + 8, 300, "Type de cours", "Tous les cours", False, 38, 13)
    field(d, x + 338, y + 8, 300, "Mode", "Présentiel et en ligne", False, 38, 13)
    field(d, x + 658, y + 8, 300, "Salle", "Toutes les salles", False, 38, 13)
    T(d, x + w - 20, y + 48, "21 cours cette semaine", 12.5, SLATE, "semibold", anchor="ra")

    def class_card(cx, cy, hour, dur, title, coach, place, online, booked, spots, cap, state):
        rr(d, (cx, cy, cx + 556, cy + 140), 16, fill=WHITE, outline=BORDER)
        rr(d, (cx + 16, cy + 18, cx + 92, cy + 122), 12, fill="#f8fafc", outline=BORDER)
        T(d, cx + 54, cy + 54, hour, 18, NAVY, "bold", anchor="mm")
        T(d, cx + 54, cy + 82, dur, 11.5, SLATE, "semibold", anchor="mm")
        bx = cx + 108
        bx += badge(d, bx, cy + 16, place, BLUE_LIGHT if online else ORANGE_LIGHT, BLUE if online else ORANGE_DARK, 10, 22, 8) + 6
        badge(d, bx, cy + 16, state[2], NAVY, WHITE, 10, 22, 8)
        T(d, cx + 108, cy + 48, title, 17, NAVY, "bold")
        T(d, cx + 108, cy + 74, coach, 12, SLATE, "semibold")
        T(d, cx + 108, cy + 112, f"{booked} / {cap} inscrits · {spots} place(s) restante(s)", 11.5, RED if spots == 0 else SLATE, "semibold")
        style, label = state[0], state[1]
        if state[3]:
            button(d, cx + 424, cy + 86, 116, label, "danger", 36, 12)
        else:
            button(d, cx + 424, cy + 86, 116, label, "primary" if style == "primary" else "outline", 36, 12)

    T(d, x + 12, y + 100, "Lundi 21 décembre", 17, NAVY, "bold")
    d.rectangle((x, y + 100, x + 4, y + 122), fill=ORANGE)
    cy = y + 132
    class_card(x, cy, "18:30", "45 min", "HIIT Brûle-graisse", "Coach Karim · Salle 1", "Paris République", False, 12, 8, 556, ("primary", "Réserver", "HIIT", False))
    class_card(x + 572, cy, "19:15", "40 min", "Yoga Flow en ligne", "Coach Léa · Studio live", "En ligne", True, 9, 6, 556, ("primary", "Réserver", "YOGA", False))
    class_card(x, cy + 152, "20:00", "45 min", "CrossFit WOD", "Coach Karim · Box", "Lyon Part-Dieu", False, 24, 0, 556, ("outline", "Complet", "CROSSFIT", False))
    class_card(x + 572, cy + 152, "18:00", "30 min", "Pilates Gainage", "Coach Léa · Studio 2", "Lille Grand Place", False, 14, 6, 556, ("primary", "Annuler ma place", "PILATES", True))

    T(d, x + 12, cy + 318, "Mardi 22 décembre", 17, NAVY, "bold")
    d.rectangle((x, cy + 318, x + 4, cy + 340), fill=ORANGE)
    cy2 = cy + 350
    class_card(x, cy2, "12:15", "30 min", "Cardio Express", "Coach Léa · Studio 1", "Marseille Vieux-Port", False, 11, 9, 556, ("primary", "Réserver", "CARDIO", False))
    class_card(x + 572, cy2, "18:45", "50 min", "Zumba Party", "Coach Léa · Salle miroir", "Paris République", False, 16, 4, 556, ("primary", "Réserver", "ZUMBA", False))

    by = cy2 + 160
    bw = (w - 20) / 2
    card(d, (x, by, x + bw, by + 150))
    T(d, x + 20, by + 16, "Mes prochains cours", 15.5, NAVY, "bold")
    for i, (t, meta, stat) in enumerate([("HIIT Brûle-graisse", "Lun. 21 déc. · 18:30 · Paris République", "Confirmée"), ("Pilates Gainage", "Lun. 21 déc. · 18:00 · Lille Grand Place", "Annulée")]):
        ry = by + 50 + i * 42
        T(d, x + 20, ry, t, 13, NAVY, "bold")
        T(d, x + 20, ry + 17, meta, 11, SLATE)
        badge(d, x + bw - 104, ry + 2, stat, GREEN_LIGHT if stat == "Confirmée" else RED_LIGHT, GREEN if stat == "Confirmée" else RED, 9, 20, 7)
    rx = x + bw + 20
    card(d, (rx, by, rx + bw, by + 150))
    T(d, rx + 20, by + 16, "Historique des réservations", 15.5, NAVY, "bold")
    for i, (t, meta, stat) in enumerate([("Yoga Flow en ligne", "15 déc. · 19:15 · En ligne", "Terminée"), ("Abdos & fessiers", "10 déc. · 18:00 · Lyon Part-Dieu", "Terminée")]):
        ry = by + 50 + i * 42
        T(d, rx + 20, ry, t, 13, NAVY, "bold")
        T(d, rx + 20, ry + 17, meta, 11, SLATE)
        badge(d, rx + bw - 104, ry + 2, stat, SOFT, SLATE, 9, 20, 7)
    save(img, "mockups/pages/10-planning-cours.png")


def booking() -> None:
    img, d, c = app_shell("classes", "Réservation d'un cours",
                          "Votre place est confirmée : retrouvez les détails et gérez votre réservation.",
                          "COURS COLLECTIFS", role="MEMBER")
    x, w = c["x"], c["w"]
    y = c["y"]
    lw = 720
    card(d, (x, y, x + lw, y + 560))
    badge(d, x + 24, y + 22, "RÉSERVATION CONFIRMÉE", GREEN_LIGHT, GREEN, 11, 24, 10)
    T(d, x + 24, y + 58, "HIIT Brûle-graisse", 27, NAVY, "bold")
    T(d, x + 24, y + 98, "Cours collectif en présentiel · Salle 1", 13.5, SLATE, "semibold")
    info = [("Date", "Lundi 21 décembre 2026"), ("Horaire", "18:30 · 45 minutes"), ("Coach", "Karim Benali"), ("Salle", "Paris République")]
    for i, (lab, val) in enumerate(info):
        col, row = i % 2, i // 2
        ix = x + 24 + col * 340
        iy = y + 132 + row * 62
        T(d, ix, iy, lab.upper(), 10, SLATE, "bold")
        T(d, ix, iy + 18, val, 14.5, NAVY, "bold")
    draw_map(d, (x + 24, y + 264, x + lw - 24, y + 374), [(0.42, 0.46, "Paris République", True)], small=True, attribution=False)
    T(d, x + 24, y + 392, "Remplissage du cours", 12, SLATE, "semibold")
    T(d, x + lw - 24, y + 392, "12 / 20 inscrits · 8 places restantes", 12, NAVY, "bold", anchor="ra")
    progress(d, x + 24, y + 416, lw - 48, 10, 0.60)
    rr(d, (x + 24, y + 444, x + lw - 24, y + 492), 12, fill=GREEN_LIGHT)
    T(d, x + 40, y + 468, "Votre place est réservée. Annulation gratuite possible depuis « Mes prochains cours ».", 12.5, "#166534", "semibold", anchor="lm")
    button(d, x + 24, y + 506, 220, "Voir le planning", "primary", 42, 13)
    button(d, x + 258, y + 506, 200, "Annuler ma réservation", "danger", 42, 13)

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, y, rx + rw, y + 250))
    T(d, rx + 20, y + 20, "Mes prochains cours", 17, NAVY, "bold")
    for i, (title, meta, stat, bg, fg) in enumerate([
        ("HIIT Brûle-graisse", "Lun. 21 déc. · 18:30", "Confirmée", GREEN_LIGHT, GREEN),
        ("Yoga Flow en ligne", "Mer. 23 déc. · 19:15", "Confirmée", GREEN_LIGHT, GREEN),
        ("Pilates Gainage", "Sam. 26 déc. · 10:00", "En attente", ORANGE_LIGHT, ORANGE_DARK),
    ]):
        iy = y + 58 + i * 60
        rr(d, (rx + 16, iy, rx + rw - 16, iy + 50), 10, fill="#f8fafc", outline=BORDER)
        T(d, rx + 28, iy + 9, title, 12.5, NAVY, "bold")
        T(d, rx + 28, iy + 28, meta, 10.5, SLATE)
        badge(d, rx + rw - 96, iy + 14, stat, bg, fg, 8, 20, 6)

    ry = y + 270
    card(d, (rx, ry, rx + rw, ry + 290))
    T(d, rx + 20, ry + 20, "Règles de réservation", 17, NAVY, "bold")
    rules = [
        "Un abonnement actif est requis pour réserver.",
        "Quota : BASIC 2/semaine, PREMIUM 5/semaine, KING illimité.",
        "Les cours en ligne nécessitent PREMIUM ou KING.",
        "Une place réservée ne peut pas être prise deux fois.",
        "L'annulation libère immédiatement la place.",
    ]
    for i, rule in enumerate(rules):
        yy = ry + 62 + i * 42
        d.ellipse((rx + 22, yy + 5, rx + 30, yy + 13), fill=ORANGE)
        paragraph(d, rx + 40, yy, rule, rw - 64, 12, "#334155", "semibold", lh=17)

    hy = y + 580
    card(d, (x, hy, x + w, hy + 154))
    T(d, x + 20, hy + 16, "Historique des réservations", 15.5, NAVY, "bold")
    rows = [("Yoga Flow en ligne", "15 déc. 2026 · 19:15", "En ligne", "Terminée"), ("Abdos & fessiers", "10 déc. 2026 · 18:00", "Lyon Part-Dieu", "Terminée"), ("CrossFit WOD", "08 déc. 2026 · 20:00", "Paris République", "Annulée")]
    for i, (title, date, place, stat) in enumerate(rows):
        iy = hy + 52 + i * 32
        T(d, x + 20, iy, title, 12.5, NAVY, "bold")
        T(d, x + 240, iy, date, 11.5, SLATE)
        T(d, x + 470, iy, place, 11.5, SLATE)
        badge(d, x + w - 120, iy - 3, stat, GREEN_LIGHT if stat == "Terminée" else RED_LIGHT, GREEN if stat == "Terminée" else RED, 9, 20, 8)
        d.line((x + 20, iy + 22, x + w - 20, iy + 22), fill="#f1f5f9")
    save(img, "mockups/pages/11-reservation.png")


GYMS = [
    ("Paris République", "Paris", "12 avenue de la République, 75011 Paris", 48.8674, 2.3634, 120, 0.40, 0.42, True),
    ("Lyon Part-Dieu", "Lyon", "24 rue Garibaldi, 69003 Lyon", 45.7605, 4.8592, 90, 0.62, 0.66, False),
    ("Marseille Vieux-Port", "Marseille", "8 quai du Port, 13002 Marseille", 43.2965, 5.3698, 80, 0.34, 0.78, False),
    ("Lille Grand Place", "Lille", "5 place du Général-de-Gaulle, 59000 Lille", 50.6366, 3.0635, 100, 0.56, 0.22, False),
]


def gyms() -> None:
    img, d, c = app_shell("gyms", "Quatre salles Super SPORT en France",
                          "Explorez la carte interactive, cliquez sur un repère et découvrez équipements, horaires et cours.",
                          "NOS SALLES", role="MEMBER", height=1060)
    x, w = c["x"], c["w"]
    y = c["y"]
    mw = 700
    card(d, (x, y, x + mw, y + 660), fill=WHITE)
    draw_map(d, (x + 10, y + 10, x + mw - 10, y + 650),
             [(fx, fy, name.split()[0], act) for name, _, _, _, _, _, fx, fy, act in GYMS])
    bx = x + 24
    for label in ["Paris République", "Lyon Part-Dieu", "Marseille Vieux-Port", "Lille Grand Place"]:
        bx += _chip(d, bx, y + 682, label, label == "Paris République", ORANGE, 30) + 8

    rx = x + mw + 20
    rw = w - mw - 20
    g = GYMS[0]
    card(d, (rx, y, rx + rw, y + 250), outline=ORANGE)
    badge(d, rx + 18, y + 16, "PARIS", ORANGE, WHITE, 10, 22, 9)
    T(d, rx + 18, y + 48, g[0], 20, NAVY, "bold")
    paragraph(d, rx + 18, y + 80, "Notre salle historique au cœur du 11e : plateau musculation, espace cardio, "
              "studio collectif et coaching personnalisé.", rw - 36, 12.5, SLATE, lh=18)
    T(d, rx + 18, y + 140, "12 avenue de la République, 75011 Paris", 12, NAVY, "semibold")
    T(d, rx + 18, y + 160, "01 84 00 00 01 · Capacité max : 120 personnes", 11.5, SLATE)
    bx = rx + 18
    for eq in ["Musculation", "Cardio", "Studio", "Coaching"]:
        bx += badge(d, bx, y + 180, eq, BLUE_LIGHT, BLUE, 9.5, 22, 8) + 5
    button(d, rx + 18, y + 208, rw - 36, "Voir la page de la salle", "primary", 34, 12.5)

    ly = y + 268
    T(d, rx, ly - 2, "Toutes les salles", 13, SLATE, "bold")
    ly += 20
    for i, (name, city, addr, _, _, cap, fx, fy, act) in enumerate(GYMS):
        iy = ly + i * 94
        rr(d, (rx, iy, rx + rw, iy + 82), 14, fill=WHITE, outline=ORANGE if act else BORDER)
        rr(d, (rx + 10, iy + 12, rx + 82, iy + 70), 10, fill=NAVY if not act else ORANGE)
        T(d, rx + 46, iy + 40, city[:3].upper(), 15, YELLOW if not act else WHITE, "bold", anchor="mm")
        T(d, rx + 94, iy + 14, name, 13.5, NAVY, "bold")
        T(d, rx + 94, iy + 34, addr[:34], 10.5, SLATE)
        T(d, rx + 94, iy + 54, f"Capacité {cap} · 2 coachs", 10.5, SLATE, "semibold")
        T(d, rx + rw - 14, iy + 40, "→", 18, ORANGE, "bold", anchor="rm")
    save(img, "mockups/pages/12-salles-carte.png")


def gym_detail() -> None:
    img, d, c = app_shell("gyms", "Paris République",
                          "La fiche complète de votre salle : horaires, équipements, coachs et cours à venir.",
                          "PAGE SALLE", role="MEMBER", height=1180)
    x, w = c["x"], c["w"]
    y = c["y"]
    T(d, x, y - 4, "←  Toutes les salles", 13, ORANGE_DARK, "bold")
    hy = y + 22
    card(d, (x, hy, x + w, hy + 240), fill=WHITE)
    # façade vectorielle
    rr(d, (x + 1, hy + 1, x + 470, hy + 239), 17, fill=NAVY)
    d.rectangle((x + 1, hy + 180, x + 470, hy + 239), fill="#1e293b")
    d.ellipse((x + 350, hy + 28, x + 410, hy + 88), fill=YELLOW)
    for bx, bw, bh, col in [(x + 70, 74, 126, ORANGE), (x + 154, 96, 148, "#334155"), (x + 260, 70, 120, ORANGE), (x + 340, 58, 100, "#334155")]:
        d.rectangle((bx, hy + 196 - bh, bx + bw, hy + 196), fill=col)
        for k in range(2):
            d.rectangle((bx + 14, hy + 196 - bh + 20 + k * 36, bx + bw - 14, hy + 196 - bh + 40 + k * 36), fill="#94a3b8")
    T(d, x + 26, hy + 24, "SUPER SPORT", 17, WHITE, "bold")
    T(d, x + 26, hy + 48, "PARIS RÉPUBLIQUE", 12, "#fdba74", "bold")
    T(d, x + 26, hy + 206, "12 avenue de la République · 75011 Paris", 12, "#cbd5e1")
    bx = x + 496
    badge(d, bx, hy + 24, "PARIS", ORANGE, WHITE, 11, 24, 10)
    T(d, bx, hy + 60, "Paris République", 29, NAVY, "bold")
    paragraph(d, bx, hy + 106, "Notre salle historique au cœur du 11e arrondissement : plateau de musculation complet, "
              "espace cardio, studio collectif et espaces de coaching personnalisé.", 600, 14, SLATE, lh=21)
    button(d, bx, hy + 178, 190, "Voir le planning", "primary", 40, 13)
    button(d, bx + 206, hy + 178, 190, "Choisir une formule", "outline", 40, 13)

    gy = hy + 262
    lw = 540
    card(d, (x, gy, x + lw, gy + 196))
    T(d, x + 22, gy + 18, "Informations pratiques", 17, NAVY, "bold")
    infos = ["12 avenue de la République, 75011 Paris", "01 84 00 00 01", "Capacité maximale : 120 personnes", "Coordonnées : 48.8674, 2.3634"]
    for i, line in enumerate(infos):
        iy = gy + 56 + i * 30
        d.ellipse((x + 24, iy + 6, x + 32, iy + 14), fill=ORANGE)
        T(d, x + 46, iy, line, 13, "#334155", "semibold")
    card(d, (x, gy + 214, x + lw, gy + 462))
    T(d, x + 22, gy + 232, "Horaires d'ouverture", 17, NAVY, "bold")
    hours = [("Lundi – Vendredi", "06:00 – 23:00"), ("Samedi", "08:00 – 21:00"), ("Dimanche", "09:00 – 18:00")]
    for i, (day, h) in enumerate(hours):
        iy = gy + 274 + i * 42
        T(d, x + 22, iy, day, 13, NAVY, "bold")
        T(d, x + lw - 22, iy, h, 13, SLATE, "semibold", anchor="ra")
        d.line((x + 22, iy + 26, x + lw - 22, iy + 26), fill="#f1f5f9")
    card(d, (x, gy + 480, x + lw, gy + 608))
    T(d, x + 22, gy + 498, "Équipements", 17, NAVY, "bold")
    bx = x + 22
    by = gy + 538
    for eq in ["Musculation", "Cardio", "Studio collectif", "Espace coaching", "Vestiaires", "Sauna"]:
        wb = int(d.textlength(eq, font=F(10.5, "bold"))) + 20
        if bx + wb > x + lw - 22:
            bx = x + 22
            by += 34
        bx += badge(d, bx, by, eq, BLUE_LIGHT, BLUE, 10.5, 26, 10) + 8
    T(d, x + 22, by + 44, "Matériel entretenu quotidiennement · accès PMR", 11.5, MUTED)

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, gy, rx + rw, gy + 236))
    draw_map(d, (rx + 10, gy + 10, rx + rw - 10, gy + 226), [(0.5, 0.46, "Paris République", True)], small=True)
    card(d, (rx, gy + 254, rx + rw, gy + 366), fill=NAVY)
    T(d, rx + 20, gy + 272, "Coachs associés", 16, WHITE, "bold")
    bx = rx + 20
    for name in ["Karim Benali", "Léa Dubois", "Coach musculation"]:
        bx += badge(d, bx, gy + 312, name, "#334155", WHITE, 10.5, 26, 10) + 8
    card(d, (rx, gy + 384, rx + rw, gy + 608))
    T(d, rx + 20, gy + 402, "Cours à venir dans cette salle", 16, NAVY, "bold")
    classes = [("HIIT Brûle-graisse", "Lun. 21 déc. · 18:30 · Karim · Salle 1", "HIIT"), ("Zumba Party", "Lun. 21 déc. · 18:45 · Léa · Salle miroir", "ZUMBA"), ("CrossFit WOD", "Mar. 22 déc. · 20:00 · Karim · Box", "CROSSFIT")]
    for i, (title, meta, tag) in enumerate(classes):
        iy = gy + 442 + i * 52
        badge(d, rx + 20, iy + 4, tag, ORANGE_LIGHT, ORANGE_DARK, 9, 22, 8)
        T(d, rx + 100, iy, title, 13, NAVY, "bold")
        T(d, rx + 100, iy + 18, meta, 11, SLATE)
        d.line((rx + 20, iy + 42, rx + rw - 20, iy + 42), fill="#f1f5f9")
    save(img, "mockups/pages/13-salle-detail.png")

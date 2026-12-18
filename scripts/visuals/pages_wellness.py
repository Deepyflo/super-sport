"""Maquettes : défis, suivi physique, nutrition."""
from __future__ import annotations

from common import (BG, BLUE, BLUE_LIGHT, BORDER, F, GREEN, GREEN_LIGHT, MUTED,
                    NAVY, NAVY2, ORANGE, ORANGE_DARK, ORANGE_LIGHT, PURPLE,
                    PURPLE_LIGHT, RED, RED_LIGHT, SLATE, SOFT, T, TEAL, WHITE,
                    YELLOW, app_shell, badge, button, card, field, fox,
                    icon_circle, paragraph, progress, rr, save)

WEIGHTS = [78.4, 77.1, 76.2, 74.9, 73.5, 72.0]
DATES = ["12 oct.", "30 oct.", "13 nov.", "27 nov.", "11 déc.", "18 déc."]


def challenges() -> None:
    img, d, c = app_shell("challenges", "Le défi du jour avec Super Fox",
                          "Relevez un défi quotidien, validez vos objectifs et gagnez XP, badges et places au classement.",
                          "DÉFIS SPORTIFS", role="MEMBER", height=1024, action="★ 340 XP", action_style="ghost")
    x, w = c["x"], c["w"]
    y = c["y"]
    lw = 730
    rr(d, (x, y, x + lw, y + 400), 18, fill=NAVY)
    d.ellipse((x + lw - 190, y - 30, x + lw + 60, y + 220), fill=NAVY2)
    bx = x + 24
    for lab, bg, fg in [("Défi du 18 déc. 2026", "#334155", WHITE), ("Moyen", ORANGE, WHITE), ("+80 XP", YELLOW, NAVY)]:
        bx += badge(d, bx, y + 22, lab, bg, fg, 10.5, 24, 10) + 7
    T(d, x + 24, y + 62, "100 squats pour bien démarrer", 25, WHITE, "bold")
    paragraph(d, x + 24, y + 100, "Relevez le défi du jour : 100 squats au poids du corps, en séries régulières. "
              "La récompense n'est créditée qu'une fois l'objectif validé.", 520, 13.5, "#cbd5e1", lh=20)
    fox(d, x + lw - 82, y + 130, 1.15)
    rr(d, (x + 24, y + 158, x + 560, y + 226), 12, fill="#1e293b")
    T(d, x + 40, y + 170, "OBJECTIF", 10, "#94a3b8", "bold")
    T(d, x + 40, y + 190, "100 reps", 24, YELLOW, "bold")
    badge(d, x + 190, y + 186, "Badge : Squat Master", "#334155", WHITE, 10.5, 24, 10)
    progress(d, x + 24, y + 250, 530, 10, 0.60, bg="#334155", fg=ORANGE)
    T(d, x + 24, y + 268, "60 / 100 reps · en cours", 12, "#cbd5e1", "semibold")
    T(d, x + 554, y + 268, "60 %", 13, YELLOW, "bold", anchor="ra")
    # saisie progression
    rr(d, (x + 24, y + 306, x + 244, y + 352), 10, fill="#1e293b", outline="#475569")
    T(d, x + 40, y + 329, "Votre progression (reps) : 60", 13, WHITE, "semibold", anchor="lm")
    button(d, x + 258, y + 306, 210, "Valider ma progression", "primary", 46, 13)
    T(d, x + 24, y + 368, "La progression ne peut pas diminuer. Récompense attribuée uniquement si l'objectif est atteint.", 11.5, "#94a3b8")

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, y, rx + rw, y + 400))
    T(d, rx + 20, y + 20, "Classement des membres", 17, NAVY, "bold")
    T(d, rx + 20, y + 44, "XP cumulés · défis & badges", 11.5, SLATE)
    board = [("Alex Admin", "Niveau 4 · 5 badges", 1740, False), ("Inès Martin", "Niveau 3 · 3 badges", 920, False),
             ("Karim Benali", "Niveau 3 · 2 badges", 880, False), ("Lucas Bernard", "Niveau 2 · 1 badge", 340, True),
             ("Léa Dubois", "Niveau 2 · 1 badge", 300, False)]
    ry = y + 72
    for i, (name, sub, xp, me) in enumerate(board):
        if me:
            rr(d, (rx + 14, ry, rx + rw - 14, ry + 54), 12, fill=ORANGE_LIGHT, outline="#fed7aa")
        d.ellipse((rx + 24, ry + 12, rx + 54, ry + 42), fill=NAVY if i < 3 else "#e2e8f0")
        T(d, rx + 39, ry + 27, str(i + 1), 13, YELLOW if i < 3 else NAVY, "bold", anchor="mm")
        T(d, rx + 66, ry + 9, name, 13.5, NAVY, "bold")
        T(d, rx + 66, ry + 28, sub, 10.5, SLATE)
        T(d, rx + rw - 20, ry + 27, f"{xp} XP", 13, ORANGE_DARK, "bold", anchor="rm")
        ry += 60

    hy = y + 422
    card(d, (x, hy, x + w, hy + 262))
    T(d, x + 20, hy + 20, "Historique de mes défis", 17, NAVY, "bold")
    cols = [("DÉFI", 20), ("DATE", 330), ("PROGRESSION", 480), ("STATUT", 700), ("RÉCOMPENSE", 850)]
    for lab, off in cols:
        T(d, x + off, hy + 58, lab, 10.5, SLATE, "bold")
    d.line((x + 20, hy + 82, x + w - 20, hy + 82), fill=BORDER)
    rows = [
        ("100 squats pour bien démarrer", "18 déc. 2026", "60 / 100 reps", "En cours", "", False),
        ("Planche 3 minutes", "17 déc. 2026", "3 / 3 min", "Validé", "+60 XP · Planche Master", True),
        ("50 burpees", "16 déc. 2026", "50 / 50 reps", "Validé", "+100 XP · Burpee King", True),
    ]
    ry = hy + 96
    for title, date, prog, status, reward, done in rows:
        T(d, x + 20, ry + 10, title, 13.5, NAVY, "bold")
        T(d, x + 330, ry + 10, date, 12, SLATE)
        T(d, x + 480, ry + 10, prog, 12, NAVY, "semibold")
        if done:
            badge(d, x + 700, ry + 6, status, GREEN_LIGHT, GREEN, 10, 24, 9)
            T(d, x + 850, ry + 10, reward, 12, ORANGE_DARK, "bold")
        else:
            badge(d, x + 700, ry + 6, status, ORANGE_LIGHT, ORANGE_DARK, 10, 24, 9)
            T(d, x + 850, ry + 10, "—", 12, MUTED)
        d.line((x + 20, ry + 46, x + w - 20, ry + 46), fill="#f1f5f9")
        ry += 52
    save(img, "mockups/pages/14-defis-quotidiens.png")


def health() -> None:
    img, d, c = app_shell("health", "Votre évolution sportive",
                          "Enregistrez vos mesures, suivez votre IMC et vos objectifs. Les calculs sont des estimations indicatives.",
                          "SUIVI PHYSIQUE", role="MEMBER", height=1160)
    x, w = c["x"], c["w"]
    y = c["y"]
    cw = (w - 3 * 16) / 4
    stats = [("72,0 kg", "Poids actuel · Taille 1,78 m", "kg", ORANGE_LIGHT, ORANGE),
             ("22,7", "IMC · Corpulence normale", "IMC", BLUE_LIGHT, BLUE),
             ("2 480 kcal", "Besoin estimé / jour", "kcal", GREEN_LIGHT, GREEN),
             ("2 150 kcal", "Dépense estimée / jour", "D", ORANGE_LIGHT, ORANGE)]
    for i, (v, lab, ico, bg, fg) in enumerate(stats):
        sx = x + i * (cw + 16)
        card(d, (sx, y, sx + cw, y + 104))
        icon_circle(d, sx + 42, y + 52, 23, ico, bg, fg, 12)
        T(d, sx + 78, y + 28, v, 19, NAVY, "bold")
        T(d, sx + 78, y + 58, lab, 11.5, SLATE, "semibold")

    rr(d, (x, y + 118, x + w, y + 160), 10, fill=BLUE_LIGHT)
    T(d, x + 18, y + 139, "i  IMC = poids (kg) / taille² (m). Estimations indicatives — ne constituent pas un diagnostic médical.", 12.5, "#1e40af", "semibold", anchor="lm")

    my = y + 176
    lw = 520
    card(d, (x, my, x + lw, my + 304))
    T(d, x + 22, my + 18, "Enregistrer une mesure", 17, NAVY, "bold")
    hw = (lw - 44 - 14) / 2
    field(d, x + 22, my + 56, hw, "Poids (kg)", "72,0")
    field(d, x + 36 + hw, my + 56, hw, "Taille (cm)", "178")
    field(d, x + 22, my + 138, hw, "Masse grasse (%)", "18,5")
    field(d, x + 36 + hw, my + 138, hw, "Note", "À jeun le matin")
    button(d, x + 22, my + 226, 232, "Enregistrer la mesure", "primary", 46, 13.5)

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, my, rx + rw, my + 304))
    T(d, rx + 22, my + 18, "Évolution du poids", 17, NAVY, "bold")
    badge(d, rx + rw - 154, my + 18, "−6,4 kg depuis oct.", GREEN_LIGHT, GREEN, 10, 24, 9)
    cx0, cx1, cy0, cy1 = rx + 58, rx + rw - 28, my + 64, my + 250
    for i, val in enumerate([78, 76, 74, 72]):
        gy = cy0 + i * (cy1 - cy0) / 3
        d.line((cx0, gy, cx1, gy), fill="#f1f5f9")
        T(d, rx + 20, gy, str(val), 10.5, SLATE, anchor="lm")
    wmin, wmax = 71.0, 79.0
    pts = [(cx0 + i * (cx1 - cx0) / (len(WEIGHTS) - 1), cy1 - ((v - wmin) / (wmax - wmin)) * (cy1 - cy0)) for i, v in enumerate(WEIGHTS)]
    area = pts + [(cx1, cy1), (cx0, cy1)]
    d.polygon(area, fill="#ffedd5")
    d.line(pts, fill=ORANGE, width=4, joint="curve")
    for (px, py), val in zip(pts, WEIGHTS):
        d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=WHITE, outline=ORANGE, width=3)
        T(d, px, py - 20, f"{val}".replace(".", ","), 10.5, NAVY, "bold", anchor="mm")
    for i, (px, lab) in enumerate([(pts[0][0], DATES[0]), (pts[-1][0], DATES[-1])]):
        T(d, px, my + 270, lab, 11, SLATE, "semibold", anchor="lm" if i == 0 else "rm")

    by = my + 326
    lw2 = 690
    card(d, (x, by, x + lw2, by + 344))
    T(d, x + 20, by + 18, "Historique des mesures", 17, NAVY, "bold")
    cols = [("DATE", 20), ("POIDS", 180), ("IMC", 290), ("MASSE GRASSE", 380), ("NOTE", 520)]
    for lab, off in cols:
        T(d, x + off, by + 56, lab, 10.5, SLATE, "bold")
    d.line((x + 20, by + 78, x + lw2 - 20, by + 78), fill=BORDER)
    rows = [("18 déc. 2026", "72,0 kg", "22,7", "18,5 %", "À jeun"), ("11 déc. 2026", "73,5 kg", "23,2", "18,9 %", "Après sport"),
            ("27 nov. 2026", "74,9 kg", "23,6", "19,4 %", "—"), ("13 nov. 2026", "76,2 kg", "24,0", "20,1 %", "—"), ("30 oct. 2026", "77,1 kg", "24,3", "20,6 %", "—")]
    ry = by + 94
    for date, weight, bmi, fat, note in rows:
        T(d, x + 20, ry, date, 12, SLATE)
        T(d, x + 180, ry, weight, 13, NAVY, "bold")
        badge(d, x + 290, ry - 3, bmi, GREEN_LIGHT, GREEN, 10, 22, 8)
        T(d, x + 380, ry, fat, 12, "#334155", "semibold")
        T(d, x + 520, ry, note, 12, SLATE)
        d.line((x + 20, ry + 24, x + lw2 - 20, ry + 24), fill="#f1f5f9")
        ry += 46

    gx = x + lw2 + 20
    gw = w - lw2 - 20
    card(d, (gx, by, gx + gw, by + 344))
    T(d, gx + 20, by + 18, "Mes objectifs", 17, NAVY, "bold")
    field(d, gx + 20, by + 54, 166, "Nouvel objectif", "Atteindre 75 kg")
    field(d, gx + 198, by + 54, 92, "Cible", "75")
    button(d, gx + 300, by + 74, 86, "Ajouter", "primary", 40, 12)
    goals = [("Atteindre 75 kg", "75 / 75 kg", 1.0, "Atteint", GREEN_LIGHT, GREEN),
             ("Faire 10 tractions", "6 / 10 reps", 0.6, "En cours", ORANGE_LIGHT, ORANGE_DARK),
             ("Courir 10 km", "4 / 10 km", 0.4, "En cours", ORANGE_LIGHT, ORANGE_DARK)]
    gy = by + 138
    for title, val, pct, stat, bg, fg in goals:
        rr(d, (gx + 20, gy, gx + gw - 20, gy + 56), 12, fill="#f8fafc", outline=BORDER)
        T(d, gx + 34, gy + 10, title, 12.5, NAVY, "bold")
        badge(d, gx + gw - 94, gy + 8, stat, bg, fg, 8.5, 20, 7)
        progress(d, gx + 34, gy + 32, gw - 68, 7, pct, fg=GREEN if pct == 1.0 else ORANGE)
        T(d, gx + 34, gy + 43, val, 10, SLATE, "semibold")
        gy += 64
    save(img, "mockups/pages/15-suivi-physique.png")


def _plate(d, cx, cy, r, colors):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=BORDER, width=3)
    d.ellipse((cx - r * 0.7, cy - r * 0.7, cx + r * 0.7, cy + r * 0.7), fill="#f8fafc")
    for i, (dx, dy, rr_, col) in enumerate(colors):
        d.ellipse((cx + dx * r - rr_ * r, cy + dy * r - rr_ * r, cx + dx * r + rr_ * r, cy + dy * r + rr_ * r), fill=col)


def nutrition() -> None:
    img, d, c = app_shell("nutrition", "Conseils nutrition du jour",
                          "Des repères simples, des recettes équilibrées et des astuces d'hydratation pour accompagner vos entraînements.",
                          "NUTRITION", role="MEMBER", height=1170)
    x, w = c["x"], c["w"]
    y = c["y"]
    rr(d, (x, y, x + w, y + 42), 10, fill=BLUE_LIGHT)
    T(d, x + 18, y + 22, "i  Ces conseils sont informatifs et ne remplacent pas un suivi médical ou diététique personnalisé.", 12.5, "#1e40af", "semibold", anchor="lm")

    ty = y + 58
    tw = 716
    rr(d, (x, ty, x + tw, ty + 204), 18, fill=NAVY)
    d.ellipse((x + tw - 150, ty - 40, x + tw + 40, ty + 150), fill=NAVY2)
    bx = x + 24
    bx += badge(d, bx, ty + 20, "CONSEIL DU JOUR · 18 DÉC. 2026", YELLOW, NAVY, 10, 24, 9) + 8
    badge(d, bx, ty + 20, "PROTÉINES", "#334155", WHITE, 10, 24, 9)
    icon_circle(d, x + tw - 70, ty + 92, 30, "P", ORANGE, WHITE, 18)
    T(d, x + 24, ty + 60, "Misez sur les protéines à chaque repas", 23, WHITE, "bold")
    paragraph(d, x + 24, ty + 102, "Œufs, poissons, légumineuses ou produits laitiers : répartir les protéines sur "
              "la journée aide à préserver et construire la masse musculaire, en complément de vos séances.",
              tw - 160, 13.5, "#cbd5e1", lh=21)
    T(d, x + 24, ty + 170, "Conseil Super Fox · à adapter à vos besoins", 11.5, YELLOW, "semibold")

    hx = x + tw + 20
    hw = w - tw - 20
    card(d, (hx, ty, hx + hw, ty + 204))
    T(d, hx + 20, ty + 18, "Hydratation", 18, NAVY, "bold")
    paragraph(d, hx + 20, ty + 50, "Buvez environ 1,5 à 2 L d'eau par jour, davantage autour de vos séances.", hw - 110, 12.5, SLATE, lh=18)
    fox(d, hx + hw - 48, ty + 72, 0.62)
    bx = hx + 20
    for i in range(8):
        filled = i < 6
        d.ellipse((bx, ty + 122, bx + 26, ty + 148), fill=BLUE_LIGHT if filled else SOFT, outline=BLUE if filled else BORDER)
        T(d, bx + 13, ty + 134, "●", 10, BLUE if filled else MUTED, "bold", anchor="mm")
        bx += 34
    T(d, hx + 20, ty + 164, "6 / 8 verres · objectif 2 L", 11.5, NAVY, "bold")

    ry = ty + 226
    T(d, x, ry, "Recettes équilibrées", 21, NAVY, "bold")
    T(d, x, ry + 30, "Des idées de repas simples avec leurs valeurs nutritionnelles indicatives.", 13, SLATE)
    rr(d, (x + w - 200, ry + 8, x + w, ry + 48), 10, fill=WHITE, outline=BORDER)
    T(d, x + w - 12, ry + 28, "Tous les repas ▾", 12.5, NAVY, "semibold", anchor="rm")

    cards = [
        ("Bol poulet, quinoa & avocat", "Déjeuner", "Protéines complètes et glucides de qualité pour récupérer après la séance.", "620", "42 g", "58 g", "22 g", "20 min", "#fef3c7", [(0.0, 0.0, 0.26, "#f59e0b"), (-0.32, -0.2, 0.2, "#65a30d"), (0.3, 0.22, 0.16, "#16a34a"), (0.12, -0.32, 0.12, "#fca5a5")]),
        ("Smoothie vert protéiné", "Petit-déjeuner", "Épinards, banane, lait d'amande et graines : énergie et fraîcheur au réveil.", "310", "18 g", "42 g", "9 g", "5 min", "#dcfce7", [(-0.1, 0.05, 0.32, "#22c55e"), (0.25, -0.2, 0.16, "#fde047"), (0.2, 0.24, 0.13, "#a3e635")]),
        ("Saumon grillé & légumes rôtis", "Dîner", "Riche en oméga-3, accompagné de légumes de saison rôtis au four.", "540", "38 g", "28 g", "30 g", "25 min", "#dbeafe", [(0.0, 0.02, 0.28, "#fb923c"), (-0.32, -0.18, 0.16, "#22c55e"), (0.28, 0.24, 0.16, "#ef4444"), (-0.2, 0.28, 0.12, "#facc15")]),
    ]
    cw = (w - 2 * 16) / 3
    cy = ry + 64
    for i, (title, meal, desc, kcal, pro, carb, fat, prep, bg, foods) in enumerate(cards):
        cx = x + i * (cw + 16)
        card(d, (cx, cy, cx + cw, cy + 296), fill=WHITE)
        rr(d, (cx + 1, cy + 1, cx + cw - 1, cy + 94), 17, fill=bg)
        d.rectangle((cx + 1, cy + 50, cx + cw - 1, cy + 94), fill=bg)
        _plate(d, cx + cw - 62, cy + 46, 36, foods)
        badge(d, cx + 14, cy + 14, meal, ORANGE, WHITE, 10, 22, 9)
        T(d, cx + 18, cy + 108, title, 16.5, NAVY, "bold")
        paragraph(d, cx + 18, cy + 134, desc, cw - 36, 11.5, SLATE, lh=17)
        for j, (val, lab) in enumerate([(kcal, "kcal"), (pro, "protéines"), (carb, "glucides"), (fat, "lipides")]):
            mx = cx + 18 + j * 82
            T(d, mx, cy + 188, val, 13.5, NAVY, "bold")
            T(d, mx, cy + 207, lab, 9.5, SLATE, "semibold")
        T(d, cx + 18, cy + 238, f"Préparation : {prep}", 11.5, SLATE, "semibold")
        T(d, cx + 18, cy + 266, "Voir la recette →", 12, ORANGE_DARK, "bold")
        if i == 0:
            button(d, cx + cw - 132, cy + 208, 114, "Détails", "outline", 30, 11)

    ly = cy + 318
    card(d, (x, ly, x + w, ly + 204))
    T(d, x + 20, ly + 16, "Tous les conseils", 17, NAVY, "bold")
    tips = [
        ("P", "Ne sautez pas le petit-déjeuner", "Un repas équilibré avant midi soutient l'énergie et limite les fringales."),
        ("H", "L'eau avant les boissons sucrées", "Privilégiez l'eau, le thé ou le café non sucré pour étancher la soif."),
        ("F", "Fibres à chaque repas", "Fruits, légumes et céréales complètes favorisent la satiété et la digestion."),
        ("R", "Récupération après l'effort", "Associez protéines et glucides dans l'heure qui suit une séance intense."),
    ]
    tw2 = (w - 40) / 2
    for i, (ico, title, text) in enumerate(tips):
        col, row = i % 2, i // 2
        ix = x + 20 + col * (tw2 + 8)
        iy = ly + 52 + row * 72
        rr(d, (ix, iy, ix + tw2 - 8, iy + 62), 12, fill="#f8fafc", outline=BORDER)
        icon_circle(d, ix + 32, iy + 31, 17, ico, GREEN_LIGHT, GREEN, 11)
        T(d, ix + 60, iy + 10, title, 12.5, NAVY, "bold")
        paragraph(d, ix + 60, iy + 29, text, tw2 - 84, 10.5, SLATE, lh=15)
    save(img, "mockups/pages/16-nutrition.png")

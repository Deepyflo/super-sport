"""Maquettes : tableaux de bord, utilisateurs, abonnements, profil."""
from __future__ import annotations

from common import (BG, BLUE, BLUE_LIGHT, BORDER, F, GREEN, GREEN_LIGHT, MUTED,
                    NAVY, NAVY2, ORANGE, ORANGE_DARK, ORANGE_LIGHT, PURPLE,
                    PURPLE_LIGHT, RED, RED_LIGHT, SLATE, SOFT, T, WHITE, YELLOW, app_shell,
                    avatar, badge, button, card, field, fox, icon_circle,
                    new_page, paragraph, progress, rr, save, toggle)

PLANS = [
    ("BASIC", "29,00 €", "2 réservations / semaine", "Programmes Débutant", "Cours en ligne non inclus", "Coaching limité", ORANGE),
    ("PREMIUM", "49,00 €", "5 réservations / semaine", "Programmes Intermédiaires", "Cours en ligne inclus", "Coaching virtuel inclus", "#f97316"),
    ("KING", "79,00 €", "Réservations illimitées", "Tous les programmes (Avancé)", "Cours en ligne inclus", "Coaching complet · 90 jours", NAVY),
]


def _stat(d, x, y, w, value, label, icon, bg=ORANGE_LIGHT, fg=ORANGE):
    card(d, (x, y, x + w, y + 112))
    icon_circle(d, x + 44, y + 56, 24, icon, bg, fg, 14)
    T(d, x + 82, y + 30, value, 19, NAVY, "bold")
    T(d, x + 82, y + 60, label, 12.5, SLATE, "semibold")


def dashboard_admin() -> None:
    img, d, c = app_shell("dashboard", "Tableau de bord administrateur",
                          "Vue d'ensemble de l'activité Super SPORT : membres, salles, cours et formules.",
                          "ADMINISTRATION", role="ADMIN", action="Gérer les utilisateurs")
    x, w = c["x"], c["w"]
    y = c["y"]
    cw = (w - 3 * 16) / 4
    stats = [
        ("1 740 XP", "Niveau 4 · Admin", "XP", ORANGE_LIGHT, ORANGE),
        ("12", "Abonnements vendus", "€", BLUE_LIGHT, BLUE),
        ("7", "Membres & coachs actifs", "OK", GREEN_LIGHT, GREEN),
        ("4", "Salles ouvertes", "4", PURPLE_LIGHT, PURPLE),
    ]
    for i, (v, l, ico, bg, fg) in enumerate(stats):
        _stat(d, x + i * (cw + 16), y, cw, v, l, ico, bg, fg)

    # défi du jour / gestion
    y2 = y + 132
    lw = 690
    card(d, (x, y2, x + lw, y2 + 278))
    badge(d, x + 24, y2 + 22, "DÉFI DU JOUR", ORANGE_LIGHT, ORANGE_DARK, 11, 24, 10)
    T(d, x + 24, y2 + 58, "100 squats pour bien démarrer", 23, NAVY, "bold")
    paragraph(d, x + 24, y2 + 96, "Relevez le défi quotidien avec Super Fox : 100 squats au poids du corps, "
              "en séries régulières. +80 XP et un badge à la clé.", lw - 48, 14, SLATE, lh=21)
    progress(d, x + 24, y2 + 160, lw - 48, 10, 0.60)
    T(d, x + 24, y2 + 178, "60 / 100 reps", 13, SLATE, "semibold")
    T(d, x + lw - 24, y2 + 178, "60 %", 13, ORANGE_DARK, "bold", anchor="ra")
    button(d, x + 24, y2 + 214, 170, "Voir le défi", "primary", 40, 13)
    button(d, x + 208, y2 + 214, 170, "Créer un cours", "outline", 40, 13)

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, y2, rx + rw, y2 + 278))
    T(d, rx + 24, y2 + 22, "Cours du jour", 18, NAVY, "bold")
    T(d, rx + rw - 24, y2 + 26, "Planning →", 12, ORANGE_DARK, "bold", anchor="ra")
    rows = [
        ("18:30", "HIIT Brûle-graisse", "Karim · Paris République", "12/20", BLUE_LIGHT, BLUE),
        ("19:15", "Yoga Flow en ligne", "Léa · En ligne", "9/15", PURPLE_LIGHT, PURPLE),
        ("20:00", "CrossFit WOD", "Karim · Lyon Part-Dieu", "COMPLET", RED, RED),
    ]
    yy = y2 + 64
    for hour, name, sub, places, bg, fg in rows:
        rr(d, (rx + 20, yy, rx + rw - 20, yy + 58), 12, fill="#f8fafc", outline=BORDER)
        T(d, rx + 34, yy + 28, hour, 15, NAVY, "bold", anchor="lm")
        T(d, rx + 92, yy + 12, name, 13.5, NAVY, "bold")
        T(d, rx + 92, yy + 33, sub, 11.5, SLATE)
        badge(d, rx + rw - 88, yy + 18, places, bg, fg, 10, 22, 8)
        yy += 66

    # conseils du renard
    y3 = y2 + 298
    rr(d, (x, y3, x + w, y3 + 142), 18, fill=NAVY)
    fox(d, x + 74, y3 + 62, 0.86)
    T(d, x + 160, y3 + 20, "Les conseils de Super Fox", 18, WHITE, "bold")
    tips = [
        "Publiez le planning de la semaine chaque lundi pour maximiser les réservations.",
        "Relancez les membres sans abonnement actif : la formule PREMIUM est la plus populaire.",
    ]
    for i, tip in enumerate(tips):
        d.ellipse((x + 162, y3 + 62 + i * 30, x + 170, y3 + 70 + i * 30), fill=YELLOW)
        T(d, x + 182, y3 + 58 + i * 30, tip, 13.5, "#e2e8f0")

    # accès rapides
    y4 = y3 + 162
    T(d, x, y4, "Accès rapides", 16, NAVY, "bold")
    links = ["Utilisateurs", "Planning des cours", "Abonnements", "Salles", "Défis", "Suivi physique"]
    lw2 = (w - 5 * 12) / 6
    for i, lab in enumerate(links):
        lx = x + i * (lw2 + 12)
        rr(d, (lx, y4 + 30, lx + lw2, y4 + 86), 12, fill=WHITE, outline=BORDER)
        d.ellipse((lx + 14, y4 + 48, lx + 30, y4 + 64), fill=ORANGE_LIGHT)
        T(d, lx + 40, y4 + 58, lab, 11.5, NAVY, "bold", anchor="lm")
    save(img, "mockups/pages/04-dashboard-admin.png")


def dashboard_member() -> None:
    img, d, c = app_shell("dashboard", "Bonjour Lucas 👋",
                          "Voici votre tableau de bord Super SPORT. Chaque effort compte !",
                          "ESPACE PERSONNEL", role="MEMBER")
    x, w = c["x"], c["w"]
    y = c["y"]
    cw = (w - 3 * 16) / 4
    stats = [
        ("340 XP", "Niveau 2", "XP", ORANGE_LIGHT, ORANGE),
        ("Aucun", "Abonnement actif", "0", BLUE_LIGHT, BLUE),
        ("72,0 kg", "IMC 22,7 · dernière mesure", "IMC", GREEN_LIGHT, GREEN),
        ("3", "Réservations au total", "3", PURPLE_LIGHT, PURPLE),
    ]
    for i, (v, l, ico, bg, fg) in enumerate(stats):
        _stat(d, x + i * (cw + 16), y, cw, v, l, ico, bg, fg)

    y2 = y + 132
    lw = 690
    card(d, (x, y2, x + lw, y2 + 278))
    badge(d, x + 24, y2 + 22, "DÉFI DU JOUR", ORANGE_LIGHT, ORANGE_DARK, 11, 24, 10)
    T(d, x + 24, y2 + 58, "100 squats pour bien démarrer", 23, NAVY, "bold")
    paragraph(d, x + 24, y2 + 96, "Objectif : 100 reps. Relevez le défi avec Super Fox et gagnez "
              "+80 XP ainsi que le badge « Squat Master ».", lw - 48, 14, SLATE, lh=21)
    progress(d, x + 24, y2 + 160, lw - 48, 10, 0.60)
    T(d, x + 24, y2 + 178, "60 / 100 reps", 13, SLATE, "semibold")
    T(d, x + lw - 24, y2 + 178, "60 %", 13, ORANGE_DARK, "bold", anchor="ra")
    button(d, x + 24, y2 + 214, 200, "Continuer le défi", "primary", 40, 13)
    T(d, x + 240, y2 + 234, "Récompense attribuée uniquement à la validation", 11.5, MUTED)

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, y2, rx + rw, y2 + 278))
    badge(d, rx + 24, y2 + 22, "PROCHAINE RÉSERVATION", BLUE_LIGHT, BLUE, 10, 22, 9)
    T(d, rx + 24, y2 + 58, "HIIT Brûle-graisse", 20, NAVY, "bold")
    T(d, rx + 24, y2 + 92, "Lundi 21 décembre · 18:30", 14, SLATE, "semibold")
    T(d, rx + 24, y2 + 116, "Coach Karim · Paris République · 45 min", 13, SLATE)
    badge(d, rx + 24, y2 + 146, "Confirmée", GREEN_LIGHT, GREEN, 11, 24, 10)
    button(d, rx + 24, y2 + 196, 180, "Gérer mes cours", "outline", 40, 13)
    button(d, rx + 220, y2 + 196, 160, "Réserver un cours", "primary", 40, 13)

    y3 = y2 + 298
    rr(d, (x, y3, x + w, y3 + 142), 18, fill=NAVY)
    fox(d, x + 74, y3 + 62, 0.86)
    T(d, x + 160, y3 + 20, "Les conseils de Super Fox", 18, WHITE, "bold")
    tips = [
        "Hydratez-vous avant, pendant et après chaque séance : environ 500 ml par heure d'effort.",
        "Pensez à souscrire un abonnement PREMIUM pour débloquer les cours en ligne et le coaching.",
    ]
    for i, tip in enumerate(tips):
        d.ellipse((x + 162, y3 + 62 + i * 30, x + 170, y3 + 70 + i * 30), fill=YELLOW)
        T(d, x + 182, y3 + 58 + i * 30, tip, 13.5, "#e2e8f0")

    y4 = y3 + 162
    T(d, x, y4, "Accès rapides", 16, NAVY, "bold")
    links = ["Réserver un cours", "Voir les programmes", "Défi du jour", "Ajouter une mesure", "Conseil nutrition", "Trouver une salle"]
    lw2 = (w - 5 * 12) / 6
    for i, lab in enumerate(links):
        lx = x + i * (lw2 + 12)
        rr(d, (lx, y4 + 30, lx + lw2, y4 + 86), 12, fill=WHITE, outline=BORDER)
        d.ellipse((lx + 14, y4 + 48, lx + 30, y4 + 64), fill=ORANGE_LIGHT)
        T(d, lx + 40, y4 + 58, lab, 11.5, NAVY, "bold", anchor="lm")
    save(img, "mockups/pages/05-dashboard-membre.png")


def users_admin() -> None:
    img, d, c = app_shell("users", "Gestion des utilisateurs",
                          "Créez des comptes, attribuez les rôles ADMIN, COACH ou MEMBER et activez ou désactivez les accès.",
                          "ADMINISTRATION", role="ADMIN", action="Ajouter un utilisateur")
    x, w = c["x"], c["w"]
    y = c["y"]
    card(d, (x, y, x + w, y + 78), fill=WHITE)
    field(d, x + 18, y + 8, 420, "Rechercher", "Nom, e-mail…", True, 38, 13)
    field(d, x + 458, y + 8, 230, "Rôle", "Tous les rôles", False, 38, 13)
    button(d, x + 706, y + 28, 110, "Filtrer", "primary", 38, 13)
    T(d, x + w - 20, y + 48, "7 utilisateurs · 6 actifs", 13, SLATE, "semibold", anchor="ra")

    ty = y + 98
    card(d, (x, ty, x + w, ty + 640), fill=WHITE)
    cols = [("UTILISATEUR", 24), ("E-MAIL", 300), ("RÔLE", 592), ("XP", 752), ("ACTIF", 834), ("INSCRIT LE", 1000)]
    for label, off in cols:
        T(d, x + off, ty + 24, label, 11, SLATE, "bold")
    d.line((x + 1, ty + 54, x + w - 1, ty + 54), fill=BORDER)
    users = [
        ("AA", "Alex Admin", "@admin", "admin@supersport.fr", "ADMIN", 1740, True, "01/01/2026", YELLOW, NAVY),
        ("KB", "Karim Benali", "@coach", "coach@supersport.fr", "COACH", 980, True, "02/01/2026", ORANGE_LIGHT, ORANGE_DARK),
        ("LB", "Lucas Bernard", "@member", "member@supersport.fr", "MEMBER", 340, True, "03/01/2026", BLUE_LIGHT, BLUE),
        ("IM", "Inès Martin", "@ines", "ines@supersport.fr", "MEMBER", 520, True, "04/01/2026", BLUE_LIGHT, BLUE),
        ("MP", "Marc Petit", "@marc", "marc@supersport.fr", "MEMBER", 210, True, "05/01/2026", BLUE_LIGHT, BLUE),
        ("LD", "Léa Dubois", "@lea", "lea@supersport.fr", "COACH", 760, True, "06/01/2026", ORANGE_LIGHT, ORANGE_DARK),
        ("SM", "Sophie Moreau", "@sophie", "sophie@supersport.fr", "MEMBER", 0, False, "07/01/2026", "#f1f5f9", SLATE),
    ]
    ry = ty + 66
    for init, name, uname, mail, role, xp, active, date, rbg, rfg in users:
        a_bg, a_fg = (YELLOW, NAVY) if role == "ADMIN" else ((ORANGE, WHITE) if role == "COACH" else (NAVY, WHITE))
        avatar(d, x + 44, ry + 28, 20, init, a_bg, a_fg, 12)
        T(d, x + 76, ry + 14, name, 14, NAVY, "bold")
        T(d, x + 76, ry + 34, uname, 11.5, SLATE)
        T(d, x + 300, ry + 28, mail, 13, "#334155", anchor="lm")
        badge(d, x + 592, ry + 15, role, rbg, rfg, 10, 24, 9)
        T(d, x + 752, ry + 28, str(xp), 14, NAVY, "bold", anchor="lm")
        toggle(d, x + 834, ry + 16, active)
        T(d, x + 900, ry + 28, "Actif" if active else "Désactivé", 12, GREEN if active else SLATE, "semibold", anchor="lm")
        T(d, x + 1000, ry + 28, date, 12.5, SLATE, anchor="lm")
        d.line((x + 1, ry + 56, x + w - 1, ry + 56), fill="#f1f5f9")
        ry += 78
    T(d, x + 24, ty + 628, "Les administrateurs ne peuvent pas se désactiver ni modifier leur propre rôle.", 12, MUTED)
    save(img, "mockups/pages/06-utilisateurs.png")


def subscriptions() -> None:
    img, d, c = app_shell("subscriptions", "Votre formule Super SPORT",
                          "Comparez les formules, souscrivez et gérez votre abonnement. Le paiement est entièrement simulé.",
                          "ABONNEMENTS", role="MEMBER", height=1260)
    x, w = c["x"], c["w"]
    y = c["y"]
    # bandeau abonnement actif
    card(d, (x, y, x + w, y + 96), fill=WHITE)
    badge(d, x + 24, y + 18, "AUCUN ABONNEMENT ACTIF", SOFT, SLATE, 11, 24, 10)
    T(d, x + 24, y + 50, "Choisissez une formule ci-dessous", 20, NAVY, "bold")
    T(d, x + 24, y + 76, "Un abonnement actif est nécessaire pour réserver des cours et accéder aux programmes.", 12.5, SLATE)
    icon_circle(d, x + w - 52, y + 48, 26, "★", ORANGE_LIGHT, ORANGE, 18)

    py = y + 116
    card(d, (x, py, x + w, py + 198), outline=ORANGE)
    d.rectangle((x, py + 16, x + 4, py + 182), fill=ORANGE)
    T(d, x + 24, py + 20, "Souscrire à la formule PREMIUM", 19, NAVY, "bold")
    rr(d, (x + 24, py + 56, x + w - 24, py + 96), 10, fill=ORANGE_LIGHT)
    T(d, x + 38, py + 76, "Paiement bancaire simulé : aucune donnée réelle collectée. Carte se terminant par 0000 = refus simulé.", 12.5, "#7c2d12", "semibold", anchor="lm")
    field(d, x + 24, py + 108, 420, "Numéro de carte fictif", "4242 4242 4242 4242", False, 42, 14)
    T(d, x + 470, py + 128, "Montant simulé", 11.5, SLATE, "semibold")
    T(d, x + 470, py + 146, "49,00 € / mois", 20, NAVY, "bold")
    toggle(d, x + 642, py + 136, True)
    T(d, x + 696, py + 148, "Renouvellement auto", 12.5, SLATE, "semibold", anchor="lm")
    button(d, x + w - 236, py + 122, 212, "Payer (simulation)", "primary", 46, 14)

    # formules
    T(d, x, py + 226, "Comparer les formules", 21, NAVY, "bold")
    pc = (w - 2 * 16) / 3
    plan_y = py + 266
    for i, (name, price, f1, f2, f3, f4, color) in enumerate(PLANS):
        px = x + i * (pc + 16)
        card(d, (px, plan_y, px + pc, plan_y + 300), outline=ORANGE if name == "PREMIUM" else BORDER)
        d.rectangle((px + 1, plan_y, px + pc - 1, plan_y + 6), fill=color)
        T(d, px + 20, plan_y + 24, name, 19, NAVY, "bold")
        if name == "PREMIUM":
            badge(d, px + pc - 108, plan_y + 22, "POPULAIRE", ORANGE, WHITE, 10, 22, 9)
        if name == "BASIC":
            badge(d, px + pc - 82, plan_y + 22, "ACTUEL", SOFT, SLATE, 10, 22, 9)
        T(d, px + 20, plan_y + 62, price, 28, NAVY, "bold")
        T(d, px + 114, plan_y + 76, "/ mois", 13, SLATE)
        paragraph(d, px + 20, plan_y + 100, "Formule " + name + " pour progresser à votre rythme.", pc - 40, 12.5, SLATE, lh=18)
        for j, feat in enumerate([f1, f2, f3, f4]):
            fy = plan_y + 146 + j * 25
            d.ellipse((px + 22, fy + 5, px + 30, fy + 13), fill=GREEN)
            T(d, px + 40, fy, feat, 12.5, "#334155", "semibold")
        button(d, px + 20, plan_y + 248, pc - 40, "Choisir " + name, "primary" if name == "PREMIUM" else "outline", 38, 13)

    # historique
    hy = plan_y + 330
    hw = (w - 20) / 2
    card(d, (x, hy, x + hw, hy + 230))
    T(d, x + 20, hy + 20, "Historique des abonnements", 16, NAVY, "bold")
    hx_cols = [(x + 20, "FORMULE"), (x + 130, "STATUT"), (x + 250, "PÉRIODE"), (x + 392, "ACTION")]
    for cx, lab in hx_cols:
        T(d, cx, hy + 58, lab, 10.5, SLATE, "bold")
    rows = [
        ("PREMIUM", "ACTIF", "#dcfce7", GREEN, "01/12 → 31/12", ""),
        ("BASIC", "ANNULÉ", "#fee2e2", RED, "01/10 → 31/10", "Renouveler"),
        ("BASIC", "EXPIRÉ", "#f1f5f9", SLATE, "01/09 → 30/09", "Renouveler"),
    ]
    ry = hy + 82
    for name, status, bg, fg, period, act in rows:
        T(d, x + 20, ry, name, 13, NAVY, "bold")
        badge(d, x + 130, ry - 4, status, bg, fg, 9, 22, 8)
        T(d, x + 250, ry, period, 12, SLATE)
        if act:
            button(d, x + 390, ry - 8, 88, act, "outline", 28, 11)
        d.line((x + 20, ry + 26, x + hw - 20, ry + 26), fill="#f1f5f9")
        ry += 44
    rx = x + hw + 20
    card(d, (rx, hy, rx + hw, hy + 230))
    T(d, rx + 20, hy + 20, "Transactions fictives", 16, NAVY, "bold")
    for cx, lab in [(rx + 20, "RÉFÉRENCE"), (rx + 140, "MONTANT"), (rx + 236, "CARTE"), (rx + 332, "STATUT"), (rx + 430, "DATE")]:
        T(d, cx, hy + 58, lab, 10.5, SLATE, "bold")
    pays = [
        ("PAY-8F2A1C", "49,00 €", "•••• 4242", "SUCCESS", "01/12/26"),
        ("PAY-7B1D0E", "49,00 €", "•••• 0000", "DECLINED", "30/11/26"),
        ("PAY-6A9C3D", "29,00 €", "•••• 4242", "SUCCESS", "30/09/26"),
    ]
    ry = hy + 82
    for ref, amt, cardn, status, date in pays:
        T(d, rx + 20, ry, ref, 12, NAVY, "semibold")
        T(d, rx + 140, ry, amt, 12, NAVY, "bold")
        T(d, rx + 236, ry, cardn, 11.5, SLATE)
        if status == "SUCCESS":
            badge(d, rx + 332, ry - 4, status, GREEN_LIGHT, GREEN, 9, 22, 8)
        else:
            badge(d, rx + 332, ry - 4, status, RED_LIGHT, RED, 9, 22, 8)
        T(d, rx + 430, ry, date, 11.5, SLATE)
        d.line((rx + 20, ry + 26, rx + hw - 20, ry + 26), fill="#f1f5f9")
        ry += 44
    save(img, "mockups/pages/07-abonnements.png")


def profile() -> None:
    img, d, c = app_shell("profile", "Informations personnelles",
                          "Mettez à jour vos informations et votre mot de passe en toute sécurité.",
                          "MON PROFIL", role="MEMBER")
    x, w = c["x"], c["w"]
    y = c["y"]
    rr(d, (x, y, x + w, y + 132), 18, fill=NAVY)
    d.ellipse((x + 30, y + 26, x + 110, y + 106), fill=ORANGE)
    T(d, x + 70, y + 64, "LB", 26, WHITE, "bold", anchor="mm")
    T(d, x + 132, y + 26, "Lucas Bernard", 24, WHITE, "bold")
    T(d, x + 132, y + 60, "member · member@supersport.fr", 13, "#cbd5e1")
    bx = x + 132
    for label, bg, fg in [("MEMBER", YELLOW, NAVY), ("340 XP · NIVEAU 2", "#334155", WHITE), ("MEMBRE DEPUIS LE 03/01/2026", "#334155", WHITE)]:
        bx += badge(d, bx, y + 86, label, bg, fg, 10, 22, 9) + 8

    fy = y + 154
    lw = 676
    card(d, (x, fy, x + lw, fy + 570))
    T(d, x + 24, fy + 22, "Modifier mes informations", 18, NAVY, "bold")
    hw = (lw - 48 - 16) / 2
    field(d, x + 24, fy + 64, hw, "Prénom", "Lucas")
    field(d, x + 40 + hw, fy + 64, hw, "Nom", "Bernard")
    field(d, x + 24, fy + 148, 320, "Adresse e-mail", "member@supersport.fr")
    field(d, x + 360, fy + 148, hw - 0, "Téléphone", "06 12 34 56 78")
    field(d, x + 24, fy + 232, hw, "Date de naissance", "12/05/1998")
    field(d, x + 40 + hw, fy + 232, hw, "Taille (cm)", "178")
    T(d, x + 40 + hw + hw + 24, fy + 306, "Utilisée pour le calcul de l'IMC", 11, MUTED)
    field(d, x + 24, fy + 316, lw - 48, "Objectif sportif", "Prendre du muscle et courir un 10 km")
    button(d, x + 24, fy + 410, 240, "Enregistrer les modifications", "primary", 46, 13)
    T(d, x + 24, fy + 478, "Vos informations sont utilisées uniquement pour personnaliser votre expérience Super SPORT.", 12, MUTED)

    rx = x + lw + 20
    rw = w - lw - 20
    card(d, (rx, fy, rx + rw, fy + 282))
    T(d, rx + 24, fy + 22, "Changer mon mot de passe", 18, NAVY, "bold")
    field(d, rx + 24, fy + 64, rw - 48, "Mot de passe actuel", "••••••••")
    field(d, rx + 24, fy + 142, rw - 48, "Nouveau mot de passe", "6 caractères minimum", True)
    button(d, rx + 24, fy + 214, 190, "Modifier le mot de passe", "primary", 44, 12.5)

    sy = fy + 302
    card(d, (rx, sy, rx + rw, sy + 200))
    T(d, rx + 24, sy + 22, "Sécurité", 18, NAVY, "bold")
    icon_circle(d, rx + 46, sy + 82, 20, "OK", GREEN_LIGHT, GREEN, 11)
    paragraph(d, rx + 82, sy + 62, "Votre mot de passe est haché avec bcrypt et n'est jamais conservé en clair. "
              "Votre session expire automatiquement au bout de 24 heures.", rw - 112, 13, SLATE, lh=20)
    badge(d, rx + 24, sy + 146, "JWT HS256 · EXPIRATION 24 H", SOFT, SLATE, 10, 24, 9)
    save(img, "mockups/pages/17-profil.png")

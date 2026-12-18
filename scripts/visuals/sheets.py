"""Planches Design System et composants partagés."""
from __future__ import annotations

from common import (BG, BLUE, BLUE_LIGHT, BORDER, F, GREEN, GREEN_LIGHT, MUTED,
                    NAVY, NAVY2, ORANGE, ORANGE_DARK, ORANGE_LIGHT, PURPLE,
                    PURPLE_LIGHT, RED, RED_LIGHT, SLATE, SOFT, T, TEAL, WHITE,
                    YELLOW, avatar, badge, button, card, field, fox, icon_circle,
                    logo, new_page, paragraph, progress, rr, save, toggle)


def design_system() -> None:
    W, H = 1440, 1160
    img, d = new_page(W, H)
    d.rectangle((0, 0, W, 104), fill=NAVY)
    logo(d, 60, 30, 1.0, dark=True)
    T(d, 300, 30, "Design System", 28, WHITE, "bold")
    T(d, 300, 66, "Couleurs, typographie, composants d'interface et états — Angular Material 22 + CSS Super SPORT", 13, "#cbd5e1")

    # Couleurs
    card(d, (60, 130, 1380, 330))
    T(d, 84, 150, "Palette de couleurs", 19, NAVY, "bold")
    swatches = [("Navy", "#0f172a", NAVY, "Titres, sidebar"), ("Orange", "#ff6b00", ORANGE, "Actions primaires"),
                ("Orange dark", "#ea580c", ORANGE_DARK, "Survol, accents"), ("Jaune", "#facc15", YELLOW, "XP, récompenses"),
                ("Fond", "#f8fafc", BG, "Arrière-plan"), ("Bordure", "#e2e8f0", BORDER, "Cartes, séparateurs"),
                ("Texte secondaire", "#64748b", SLATE, "Descriptions"), ("Succès", "#16a34a", GREEN, "Validé, actif")]
    sw = (1272 - 7 * 10) / 8
    for i, (name, hexa, color, usage) in enumerate(swatches):
        sx = 84 + i * (sw + 10)
        rr(d, (sx, 190, sx + sw, 272), 12, fill=color, outline=BORDER)
        T(d, sx, 284, name, 12.5, NAVY, "bold")
        T(d, sx, 302, f"{hexa} · {usage}", 9.5, SLATE)

    # Typographie
    card(d, (60, 352, 710, 650))
    T(d, 84, 372, "Typographie", 19, NAVY, "bold")
    T(d, 84, 412, "Titre principal — 31 px Bold", 31, NAVY, "bold")
    T(d, 84, 462, "Titre de carte — 20 px Bold", 20, NAVY, "bold")
    T(d, 84, 498, "Sous-titre — 15 px Semibold", 15, NAVY, "semibold")
    paragraph(d, 84, 530, "Texte courant — Segoe UI / Inter / Roboto, 14 px, interligne 1,45. "
              "Les textes secondaires utilisent la couleur ardoise.", 590, 14, SLATE, lh=21)
    T(d, 84, 602, "SURTITRE / BADGE — 11 px Bold, letter-spacing", 11, ORANGE_DARK, "bold")
    T(d, 84, 624, "Légende — 12 px Regular", 12, MUTED)

    # Boutons et badges
    card(d, (732, 352, 1380, 650))
    T(d, 756, 372, "Boutons & badges", 19, NAVY, "bold")
    button(d, 756, 412, 150, "Action primaire", "primary", 44, 13)
    button(d, 920, 412, 130, "Secondaire", "outline", 44, 13)
    button(d, 1064, 412, 116, "Sombre", "dark", 44, 13)
    button(d, 1194, 412, 120, "Danger", "danger", 44, 13)
    button(d, 756, 468, 130, "Discret", "ghost", 38, 13)
    button(d, 900, 468, 130, "Jaune XP", "yellow", 38, 13)
    T(d, 756, 532, "Badges de statut", 12, SLATE, "bold")
    bx = 756
    for label, bg, fg in [("ACTIF", GREEN_LIGHT, GREEN), ("EN COURS", ORANGE_LIGHT, ORANGE_DARK), ("ANNULÉ", RED_LIGHT, RED),
                          ("ADMIN", YELLOW, NAVY), ("COACH", ORANGE, WHITE), ("MEMBER", NAVY, WHITE), ("PREMIUM", BLUE_LIGHT, BLUE)]:
        bx += badge(d, bx, 558, label, bg, fg, 10.5, 26, 10) + 8
    T(d, 756, 612, "Rayons : cartes 16-18 px · boutons 10 px · badges 999 px · ombre douce", 11.5, MUTED)

    # Formulaires
    card(d, (60, 672, 710, 924))
    T(d, 84, 692, "Formulaires", 19, NAVY, "bold")
    hw = (626 - 16) / 2
    field(d, 84, 730, hw, "Nom d'utilisateur", "lucasb")
    field(d, 84 + hw + 16, 730, hw, "Rôle", "MEMBER")
    field(d, 84, 812, 300, "Recherche", "Nom, e-mail…", True)
    toggle(d, 420, 846, True)
    T(d, 474, 858, "Actif", 12.5, SLATE, "semibold", anchor="lm")
    toggle(d, 570, 846, False)
    T(d, 624, 858, "Off", 12.5, SLATE, "semibold", anchor="lm")

    # Feedback
    card(d, (732, 672, 1380, 924))
    T(d, 756, 692, "Feedback & progression", 19, NAVY, "bold")
    for i, (txt, bg, fg, ico) in enumerate([("Succès — Paiement simulé accepté, abonnement actif.", GREEN_LIGHT, "#166534", "OK"),
                                             ("Info — Paiement fictif, aucune donnée réelle collectée.", BLUE_LIGHT, "#1e40af", "i"),
                                             ("Erreur — Carte refusée (simulation).", RED_LIGHT, "#991b1b", "!")]):
        iy = 728 + i * 40
        rr(d, (756, iy, 1356, iy + 32), 9, fill=bg)
        T(d, 770, iy + 16, ico, 11, fg, "bold", anchor="lm")
        T(d, 796, iy + 16, txt, 12, fg, "semibold", anchor="lm")
    T(d, 756, 862, "Progression", 11, SLATE, "bold")
    progress(d, 850, 860, 280, 10, 0.60)
    T(d, 1150, 862, "60 %", 12, ORANGE_DARK, "bold")
    progress(d, 850, 884, 280, 10, 1.0, fg=GREEN)
    T(d, 1150, 886, "100 %", 12, GREEN, "bold")

    # Cartes & tableau
    card(d, (60, 946, 1380, 1132))
    T(d, 84, 966, "Cartes, états et tableau", 19, NAVY, "bold")
    sx = 84
    for title, sub, ico, bg, fg in [("340 XP", "Niveau 2", "XP", ORANGE_LIGHT, ORANGE), ("22,7", "IMC · normale", "IMC", BLUE_LIGHT, BLUE),
                                    ("Aucun", "Abonnement actif", "0", PURPLE_LIGHT, PURPLE)]:
        rr(d, (sx, 1006, sx + 246, 1106), 14, fill="#f8fafc", outline=BORDER)
        icon_circle(d, sx + 42, 1056, 22, ico, bg, fg, 12)
        T(d, sx + 78, 1032, title, 18, NAVY, "bold")
        T(d, sx + 78, 1062, sub, 12, SLATE, "semibold")
        sx += 264
    rr(d, (sx, 1006, 1356, 1106), 14, fill=NAVY)
    d.ellipse((sx + 24, 1034, sx + 68, 1078), fill=WHITE)
    d.arc((sx + 24, 1034, sx + 68, 1078), -90, 180, fill=ORANGE, width=5)
    T(d, sx + 90, 1030, "Chargement / Vide / Erreur", 14, WHITE, "bold")
    T(d, sx + 90, 1054, "Composant app-state : icône, texte, bouton Réessayer", 11.5, "#cbd5e1")
    save(img, "mockups/design-system/design-system.png")


def components() -> None:
    W, H = 1440, 1040
    img, d = new_page(W, H)
    d.rectangle((0, 0, W, 104), fill=NAVY)
    logo(d, 60, 30, 1.0, dark=True)
    T(d, 300, 30, "Composants partagés", 28, WHITE, "bold")
    T(d, 300, 66, "Marque, mascotte, états, badges, notifications et repères cartographiques", 13, "#cbd5e1")

    # Logo
    card(d, (60, 130, 710, 390))
    T(d, 84, 150, "Logo & identité", 19, NAVY, "bold")
    logo(d, 90, 206, 1.6)
    T(d, 90, 288, "Version claire", 11.5, SLATE, "semibold")
    rr(d, (90, 316, 680, 372), 12, fill=NAVY)
    logo(d, 112, 322, 1.0, dark=True)
    T(d, 590, 344, "Version sombre", 11.5, "#cbd5e1", "semibold", anchor="mm")

    # Mascotte
    card(d, (732, 130, 1380, 390))
    T(d, 756, 150, "Mascotte Super Fox", 19, NAVY, "bold")
    for i, (size, label) in enumerate([(0.85, "48 px"), (1.15, "80 px"), (1.55, "120 px")]):
        cx = 820 + i * 150
        fox(d, cx, 262, size)
        T(d, cx, 358, label, 11, SLATE, "semibold", anchor="mm")
    paragraph(d, 1180, 196, "Renard orange et navy, dessiné en SVG vectoriel léger. Utilisé sur le tableau de bord, les défis et la nutrition.", 180, 11.5, SLATE, lh=17)

    # États
    card(d, (60, 412, 710, 690))
    T(d, 84, 432, "États d'interface (app-state)", 19, NAVY, "bold")
    for i, (title, sub, mode) in enumerate([("Chargement…", "Récupération des données", "load"), ("Aucun résultat", "Aucun cours avec ces filtres", "empty"), ("Erreur de chargement", "Impossible de joindre l'API", "error")]):
        bx = 84 + i * 204
        rr(d, (bx, 472, bx + 190, 662), 14, fill="#f8fafc", outline=BORDER)
        cx, cy = bx + 95, 526
        if mode == "load":
            d.arc((cx - 22, cy - 22, cx + 22, cy + 22), -90, 210, fill=ORANGE, width=5)
            d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=WHITE)
        elif mode == "empty":
            d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=SOFT)
            T(d, cx, cy, "—", 18, MUTED, "bold", anchor="mm")
        else:
            d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=RED_LIGHT)
            T(d, cx, cy, "!", 20, RED, "bold", anchor="mm")
        T(d, cx, 572, title, 13.5, NAVY, "bold", anchor="mm")
        T(d, cx, 596, sub, 10.5, SLATE, anchor="mm")
        if mode == "error":
            button(d, bx + 44, 618, 102, "Réessayer", "outline", 28, 11)

    # Notifications & progression
    card(d, (732, 412, 1380, 690))
    T(d, 756, 432, "Notifications & progression", 19, NAVY, "bold")
    rr(d, (756, 472, 1080, 518), 12, fill=NAVY)
    d.ellipse((770, 486, 788, 504), fill=GREEN)
    T(d, 800, 494, "Place réservée pour « HIIT » !", 12, WHITE, "semibold", anchor="lm")
    T(d, 1060, 494, "OK", 11, YELLOW, "bold", anchor="rm")
    T(d, 1100, 494, "Snackbar (3,5 s)", 11, SLATE, "semibold", anchor="lm")
    T(d, 756, 548, "Défi du jour — 60 / 100 reps", 12, NAVY, "bold")
    progress(d, 756, 572, 540, 12, 0.60)
    T(d, 756, 596, "Objectif atteint — +80 XP", 12, GREEN, "bold")
    progress(d, 756, 620, 540, 12, 1.0, fg=GREEN)
    T(d, 756, 650, "La récompense n'est versée qu'après validation complète de l'objectif.", 11, MUTED)

    # Repères carte + cartes
    card(d, (60, 712, 710, 1000))
    T(d, 84, 732, "Repères cartographiques Leaflet", 19, NAVY, "bold")
    rr(d, (84, 772, 686, 972), 14, fill="#e8eef2", outline=BORDER)
    for yy in (830, 900):
        d.line((84, yy, 686, yy), fill=WHITE, width=7)
    for xx in (220, 380, 540):
        d.line((xx, 772, xx, 972), fill=WHITE, width=6)
    for i, (px, py, active, label) in enumerate([(190, 850, False, "Lyon"), (350, 880, True, "Paris République"), (520, 820, False, "Lille")]):
        color = NAVY if active else ORANGE
        d.ellipse((px - 15, py - 15, px + 15, py + 15), fill=color, outline=WHITE, width=3)
        d.polygon([(px - 7, py + 12), (px + 7, py + 12), (px, py + 25)], fill=color)
        T(d, px, py - 1, "SS", 9, WHITE, "bold", anchor="mm")
        if active:
            tw = int(d.textlength(label, font=F(11, "bold"))) + 22
            rr(d, (px - tw / 2, py - 52, px + tw / 2, py - 28), 8, fill=WHITE, outline=BORDER)
            T(d, px, py - 40, label, 11, NAVY, "bold", anchor="mm")

    card(d, (732, 712, 1380, 1000))
    T(d, 756, 732, "Avatars, pastilles et tuiles", 19, NAVY, "bold")
    for i, (init, bg, fg) in enumerate([("AA", YELLOW, NAVY), ("KB", ORANGE, WHITE), ("LB", NAVY, WHITE), ("IM", BLUE, WHITE), ("LD", GREEN, WHITE)]):
        avatar(d, 792 + i * 66, 800, 24, init, bg, fg, 15)
    T(d, 756, 848, "Tuiles d'accès rapide", 12, SLATE, "bold")
    for i, lab in enumerate(["Réserver un cours", "Défi du jour", "Ajouter une mesure"]):
        tx = 756 + i * 196
        rr(d, (tx, 874, tx + 184, 944), 12, fill="#f8fafc", outline=BORDER)
        d.ellipse((tx + 14, 900, tx + 34, 920), fill=ORANGE_LIGHT)
        T(d, tx + 44, 910, lab, 11.5, NAVY, "bold", anchor="lm")
        T(d, tx + 160, 910, "→", 14, ORANGE, "bold", anchor="rm")
    bx = 756
    for label, bg, fg in [("Débutant", GREEN, WHITE), ("Intermédiaire", ORANGE, WHITE), ("Avancé", RED, WHITE), ("En ligne", BLUE_LIGHT, BLUE)]:
        bx += badge(d, bx, 960 + 0, label, bg, fg, 10, 24, 10) + 6
    save(img, "mockups/components/composants-ui.png")

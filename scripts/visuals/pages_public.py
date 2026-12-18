"""Maquettes publiques : accueil, connexion, inscription."""
from __future__ import annotations

from common import (BG, BLUE, BLUE_LIGHT, BORDER, F, GREEN, GREEN_LIGHT, MUTED,
                    NAVY, NAVY2, ORANGE, ORANGE_DARK, ORANGE_LIGHT, PURPLE,
                    PURPLE_LIGHT, RED, SLATE, SOFT, T, WHITE, YELLOW, badge,
                    button, card, field, fox, logo, new_page, paragraph, rr,
                    save)


def landing() -> None:
    W, H = 1440, 1380
    img, d = new_page(W, H)
    # barre de navigation
    d.rectangle((0, 0, W, 78), fill=WHITE)
    d.line((0, 78, W, 78), fill=BORDER)
    logo(d, 72, 18, 0.95)
    for i, item in enumerate(["Fonctionnalités", "Formules", "Salles", "Coaching"]):
        T(d, 520 + i * 128, 39, item, 14, NAVY, "semibold", anchor="lm")
    button(d, 1068, 20, 122, "Connexion", "outline", 40, 13)
    button(d, 1204, 20, 164, "Essayer gratuitement", "primary", 40, 13)

    # hero
    rr(d, (72, 108, 1368, 552), 26, fill=NAVY)
    d.ellipse((930, 140, 1330, 540), fill=NAVY2)
    d.ellipse((1000, 190, 1280, 470), fill="#7c2d12")
    d.ellipse((1040, 220, 1240, 420), fill=ORANGE)
    d.ellipse((900, 430, 960, 490), fill=YELLOW)
    badge(d, 120, 148, "NOUVEAU · Défis quotidiens avec Super Fox", YELLOW, NAVY, 12, 28, 14)
    T(d, 120, 198, "Votre salle, votre rythme,", 46, WHITE, "bold")
    T(d, 120, 254, "votre meilleur vous.", 46, ORANGE, "bold")
    paragraph(d, 120, 326, "Coaching virtuel, cours collectifs en direct, 4 salles en France, défis "
              "quotidiens et suivi personnalisé : Super SPORT vous accompagne à chaque séance.",
              620, 16, "#cbd5e1", lh=25)
    button(d, 120, 404, 200, "Commencer maintenant", "primary", 46, 14)
    button(d, 336, 404, 190, "Découvrir les formules", "outline-dark", 46, 14)
    for i, (val, lab) in enumerate([("4", "salles en France"), ("8", "types de cours"), ("7", "programmes en ligne")]):
        x = 120 + i * 185
        T(d, x, 486, val, 28, YELLOW, "bold")
        T(d, x + 28, 496, lab, 13, "#e2e8f0", "semibold")
    fox(d, 1140, 360, 1.95)

    # fonctionnalités
    T(d, 72, 598, "Tout pour progresser, où que vous soyez", 30, NAVY, "bold")
    T(d, 72, 642, "Une plateforme complète pour les membres, les coachs et les administrateurs.", 15, SLATE)
    features = [
        ("C", "Coaching virtuel", "Programmes musculation, cardio, yoga, pilates, sans matériel ou bike, par niveau.", ORANGE_LIGHT, ORANGE),
        (">", "Cours collectifs en direct", "HIIT, Zumba, CrossFit, abdos & fessiers : en salle ou en ligne, réservez votre place.", BLUE_LIGHT, BLUE),
        ("4", "4 salles géolocalisées", "Paris, Lyon, Marseille et Lille : carte interactive, horaires et équipements.", GREEN_LIGHT, GREEN),
        ("*", "Défis & récompenses", "Défis quotidiens validés par Super Fox, XP, badges et classement des membres.", PURPLE_LIGHT, PURPLE),
        ("+", "Suivi physique", "Poids, IMC, évolution et objectifs personnels avec graphiques clairs.", "#fef9c3", "#a16207"),
        ("N", "Conseils nutrition", "Conseil du jour, hydratation et recettes équilibrées pour accompagner vos efforts.", "#ccfbf1", "#0f766e"),
    ]
    cw = (1296 - 2 * 20) / 3
    for i, (ico, title, txt, bg, fg) in enumerate(features):
        col, row = i % 3, i // 3
        x = 72 + col * (cw + 20)
        y = 690 + row * 148
        card(d, (x, y, x + cw, y + 128))
        d.ellipse((x + 20, y + 22, x + 68, y + 70), fill=bg)
        T(d, x + 44, y + 46, ico, 18, fg, "bold", anchor="mm")
        T(d, x + 84, y + 26, title, 17, NAVY, "bold")
        paragraph(d, x + 84, y + 54, txt, cw - 104, 13, SLATE, lh=19)

    # formules
    T(d, 72, 1022, "Des formules adaptées à votre rythme", 28, NAVY, "bold")
    T(d, 72, 1064, "Sans engagement, paiement simulé pour la démonstration.", 14, SLATE)
    plans = [
        ("BASIC", "29,00 €", "2 réservations / semaine · programmes Débutant", ORANGE, False),
        ("PREMIUM", "49,00 €", "5 réservations / semaine · cours en ligne · coaching", "#f97316", True),
        ("KING", "79,00 €", "Réservations illimitées · tous les programmes · 90 jours", NAVY, False),
    ]
    pw = (1296 - 2 * 20) / 3
    for i, (name, price, desc, color, pop) in enumerate(plans):
        x = 72 + i * (pw + 20)
        y = 1108
        card(d, (x, y, x + pw, y + 176), outline=ORANGE if pop else BORDER)
        d.rectangle((x, y, x + pw, y + 6), fill=color)
        T(d, x + 24, y + 24, name, 18, NAVY, "bold")
        if pop:
            badge(d, x + pw - 118, y + 22, "POPULAIRE", ORANGE, WHITE, 10, 22, 9)
        T(d, x + 24, y + 58, price, 28, NAVY, "bold")
        T(d, x + 118, y + 72, "/ mois", 13, SLATE)
        paragraph(d, x + 24, y + 102, desc, pw - 48, 12.5, SLATE, lh=18)
        button(d, x + 24, y + 126, pw - 48, f"Choisir {name}", "primary" if pop else "outline", 36, 13)

    # pied de page
    d.rectangle((0, H - 66, W, H), fill=NAVY)
    T(d, 72, H - 44, "SUPER SPORT", 15, WHITE, "bold")
    T(d, 72, H - 24, "Votre salle, votre rythme — démonstration Docker", 11, "#94a3b8")
    T(d, W - 72, H - 35, "Accueil · Connexion · Inscription · Mentions", 12, "#cbd5e1", anchor="ra")
    save(img, "mockups/pages/01-accueil.png")


def _auth_layout(title: str, subtitle: str, badge_text: str):
    W, H = 1440, 1024
    img, d = new_page(W, H, )
    d.rectangle((0, 0, 540, H), fill=NAVY)
    d.ellipse((-120, 560, 360, 1040), fill=NAVY2)
    d.ellipse((300, -90, 660, 270), fill="#1e293b")
    d.ellipse((70, 320, 420, 670), fill="#7c2d12")
    logo(d, 52, 44, 0.95, dark=True)
    fox(d, 270, 440, 2.45)
    T(d, 60, 676, "Chaque effort compte.", 32, WHITE, "bold")
    paragraph(d, 60, 724, "Retrouvez vos programmes, vos cours et vos défis dans un seul espace, "
              "conçu pour vous garder motivé chaque jour.", 420, 15, "#cbd5e1", lh=23)
    T(d, 60, 942, "Paris · Lyon · Marseille · Lille", 13, YELLOW, "semibold")
    x, w = 690, 600
    badge(d, x, 84, badge_text, ORANGE, WHITE, 11, 24, 11)
    T(d, x, 122, title, 33, NAVY, "bold")
    T(d, x, 170, subtitle, 15, SLATE)
    return img, d, x, w


def login() -> None:
    img, d, x, w = _auth_layout("Bon retour !", "Connectez-vous pour accéder à votre espace Super SPORT.", "CONNEXION")
    field(d, x, 220, w, "Nom d'utilisateur", "admin")
    field(d, x, 300, w, "Mot de passe", "••••••••")
    T(d, x + w, 382, "Mot de passe oublié ?", 13, ORANGE_DARK, "semibold", anchor="ra")
    button(d, x, 412, w, "Se connecter", "primary", 48, 15)
    d.line((x, 492, x + 200, 492), fill=BORDER)
    T(d, x + w / 2, 492, "Comptes de démonstration", 13, SLATE, "semibold", anchor="mm")
    d.line((x + 400, 492, x + w, 492), fill=BORDER)
    demos = [("ADMIN", "admin / admin"), ("COACH", "coach / coach"), ("MEMBER", "member / member")]
    for i, (role, cred) in enumerate(demos):
        bx = x + i * 204
        rr(d, (bx, 518, bx + 192, 580), 12, fill="#f8fafc", outline=BORDER)
        T(d, bx + 16, 530, role, 12, ORANGE_DARK, "bold")
        T(d, bx + 16, 550, cred, 12, NAVY, "semibold")
    rr(d, (x, 610, x + w, 686), 12, fill=ORANGE_LIGHT, outline="#fed7aa")
    T(d, x + 18, 626, "Démonstration", 13, ORANGE_DARK, "bold")
    paragraph(d, x + 18, 646, "Cliquez sur un compte pour pré-remplir les identifiants. "
              "Ces accès sont réservés au développement.", w - 36, 12.5, "#7c2d12", lh=18)
    T(d, x + w / 2, 732, "Pas encore de compte ?", 14, SLATE, anchor="ra")
    T(d, x + w / 2 + 6, 732, "Créer un compte", 14, ORANGE_DARK, "bold")
    T(d, x, 986, "En vous connectant, vous acceptez les conditions d'utilisation de la démonstration.", 12, MUTED)
    save(img, "mockups/pages/02-connexion.png")


def register() -> None:
    img, d, x, w = _auth_layout("Créer un compte", "Rejoignez la communauté Super SPORT en quelques secondes.", "INSCRIPTION")
    hw = (w - 16) / 2
    field(d, x, 212, hw, "Prénom", "Lucas")
    field(d, x + hw + 16, 212, hw, "Nom", "Bernard")
    field(d, x, 292, hw, "Nom d'utilisateur", "lucasb")
    field(d, x + hw + 16, 292, hw, "Adresse e-mail", "lucas@exemple.fr")
    field(d, x, 372, hw, "Mot de passe", "••••••••")
    field(d, x + hw + 16, 372, hw, "Confirmer", "••••••••")
    rr(d, (x, 458, x + 18, 476), 5, fill=ORANGE)
    T(d, x + 28, 459, "J'accepte les conditions d'utilisation et la politique de confidentialité.", 12.5, SLATE)
    button(d, x, 498, w, "Créer mon compte", "primary", 48, 15)
    d.line((x, 576, x + 180, 576), fill=BORDER)
    T(d, x + w / 2, 576, "Essayer avec un compte démo", 13, SLATE, "semibold", anchor="mm")
    d.line((x + 420, 576, x + w, 576), fill=BORDER)
    demos = [("ADMIN", "admin / admin"), ("COACH", "coach / coach"), ("MEMBER", "member / member")]
    for i, (role, cred) in enumerate(demos):
        bx = x + i * 204
        rr(d, (bx, 602, bx + 192, 660), 12, fill="#f8fafc", outline=BORDER)
        T(d, bx + 16, 612, role, 12, ORANGE_DARK, "bold")
        T(d, bx + 16, 631, cred, 12, NAVY, "semibold")
    T(d, x + w / 2, 708, "Déjà membre ?", 14, SLATE, anchor="ra")
    T(d, x + w / 2 + 6, 708, "Se connecter", 14, ORANGE_DARK, "bold")
    T(d, x, 986, "Les nouveaux comptes sont créés avec le rôle MEMBER.", 12, MUTED)
    save(img, "mockups/pages/03-inscription.png")

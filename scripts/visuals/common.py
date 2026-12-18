"""Helpers de dessin partagés pour les maquettes et schémas PNG."""
from __future__ import annotations

import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT_DIR = r"C:\Windows\Fonts"

NAVY = "#0f172a"
NAVY2 = "#1e293b"
ORANGE = "#ff6b00"
ORANGE_DARK = "#ea580c"
ORANGE_LIGHT = "#fff7ed"
YELLOW = "#facc15"
BG = "#f8fafc"
WHITE = "#ffffff"
BORDER = "#e2e8f0"
SLATE = "#64748b"
MUTED = "#94a3b8"
GREEN = "#16a34a"
GREEN_LIGHT = "#dcfce7"
BLUE = "#2563eb"
BLUE_LIGHT = "#dbeafe"
RED = "#dc2626"
RED_LIGHT = "#fee2e2"
PURPLE = "#7c3aed"
PURPLE_LIGHT = "#ede9fe"
TEAL = "#0d9488"
SOFT = "#f1f5f9"
LINE = "#94a3b8"

_FONTS: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def F(size: int, weight: str = "regular") -> ImageFont.FreeTypeFont:
    key = (weight, size)
    if key in _FONTS:
        return _FONTS[key]
    names = {
        "regular": "segoeui.ttf",
        "bold": "segoeuib.ttf",
        "semibold": "seguisb.ttf",
        "light": "segoeuil.ttf",
        "mono": "consola.ttf",
    }
    path = os.path.join(FONT_DIR, names.get(weight, "segoeui.ttf"))
    if not os.path.exists(path):
        path = os.path.join(FONT_DIR, "arial.ttf")
    try:
        f = ImageFont.truetype(path, size)
    except OSError:
        f = ImageFont.load_default()
    _FONTS[key] = f
    return f


def T(d: ImageDraw.ImageDraw, x: float, y: float, s: str, size: int = 15,
      color: str = NAVY, weight: str = "regular", anchor: str = "la") -> None:
    d.text((x, y), s, font=F(size, weight), fill=color, anchor=anchor)


def rr(d: ImageDraw.ImageDraw, box, r: int = 14, fill=WHITE, outline=None, width: int = 1) -> None:
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def card(d: ImageDraw.ImageDraw, box, fill: str = WHITE, outline: str = BORDER, r: int = 18) -> None:
    x0, y0, x1, y1 = box
    rr(d, (x0 + 1, y0 + 3, x1 + 1, y1 + 3), r, fill="#e9eef4")
    rr(d, box, r, fill=fill, outline=outline, width=1)


def paragraph(d: ImageDraw.ImageDraw, x: float, y: float, s: str, maxw: float,
              size: int = 15, color: str = SLATE, weight: str = "regular",
              lh: int | None = None) -> float:
    f = F(size, weight)
    lh = lh or int(size * 1.45)
    lines: list[str] = []
    for para in s.split("\n"):
        cur = ""
        for word in para.split():
            test = (cur + " " + word).strip()
            if d.textlength(test, font=f) <= maxw or not cur:
                cur = test
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    for line in lines:
        d.text((x, y), line, font=f, fill=color)
        y += lh
    return y


def badge(d: ImageDraw.ImageDraw, x: float, y: float, label: str, bg: str = ORANGE,
          fg: str = WHITE, size: int = 12, h: int = 26, pad: int = 12) -> int:
    f = F(size, "bold")
    w = int(d.textlength(label, font=f)) + pad * 2
    rr(d, (x, y, x + w, y + h), h // 2, fill=bg)
    d.text((x + w / 2, y + h / 2 - 1), label, font=f, fill=fg, anchor="mm")
    return w


def button(d: ImageDraw.ImageDraw, x: float, y: float, w: float, label: str,
           style: str = "primary", h: int = 42, size: int = 14) -> None:
    styles = {
        "primary": (ORANGE, WHITE, None),
        "dark": (NAVY, WHITE, None),
        "yellow": (YELLOW, NAVY, None),
        "outline": (WHITE, NAVY, BORDER),
        "outline-dark": (NAVY2, WHITE, "#334155"),
        "ghost": (ORANGE_LIGHT, ORANGE_DARK, None),
        "danger": (WHITE, RED, "#fecaca"),
    }
    bg, fg, bd = styles.get(style, styles["primary"])
    rr(d, (x, y, x + w, y + h), 10, fill=bg, outline=bd, width=1)
    d.text((x + w / 2, y + h / 2 - 1), label, font=F(size, "bold"), fill=fg, anchor="mm")


def field(d: ImageDraw.ImageDraw, x: float, y: float, w: float, label: str, value: str = "",
          placeholder: bool = False, h: int = 44, size: int = 14) -> float:
    T(d, x, y, label, 12, SLATE, "semibold")
    by = y + 20
    rr(d, (x, by, x + w, by + h), 10, fill="#f8fafc", outline=BORDER)
    T(d, x + 14, by + h / 2, value, size, MUTED if placeholder else NAVY,
      "regular" if placeholder else "semibold", anchor="lm")
    return by + h


def progress(d: ImageDraw.ImageDraw, x: float, y: float, w: float, h: float, pct: float,
             bg: str = "#e2e8f0", fg: str = ORANGE) -> None:
    rr(d, (x, y, x + w, y + h), h // 2, fill=bg)
    fw = max(h, int(w * max(0.0, min(1.0, pct))))
    rr(d, (x, y, x + fw, y + h), h // 2, fill=fg)


def icon_circle(d: ImageDraw.ImageDraw, cx: float, cy: float, r: float, label: str,
                bg: str = ORANGE_LIGHT, fg: str = ORANGE, size: int = 16) -> None:
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    d.text((cx, cy - 1), label, font=F(size, "bold"), fill=fg, anchor="mm")


def avatar(d: ImageDraw.ImageDraw, cx: float, cy: float, r: float, initials: str,
           bg: str = NAVY, fg: str = YELLOW, size: int = 14) -> None:
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    d.text((cx, cy - 1), initials, font=F(size, "bold"), fill=fg, anchor="mm")


def toggle(d: ImageDraw.ImageDraw, x: float, y: float, on: bool = True, w: int = 44, h: int = 24) -> None:
    rr(d, (x, y, x + w, y + h), h // 2, fill=GREEN if on else "#cbd5e1")
    cx = x + w - h // 2 if on else x + h // 2
    d.ellipse((cx - 9, y + 3, cx + 9, y + h - 3), fill=WHITE)


def logo(d: ImageDraw.ImageDraw, x: float, y: float, s: float = 1.0, dark: bool = False,
         with_text: bool = True) -> None:
    rr(d, (x, y, x + 42 * s, y + 42 * s), int(12 * s), fill=ORANGE)
    cy = y + 21 * s
    d.line((x + 12 * s, cy, x + 30 * s, cy), fill=WHITE, width=max(2, int(4 * s)))
    for dx in (12, 30):
        d.line((x + dx * s, cy - 8 * s, x + dx * s, cy + 8 * s), fill=WHITE, width=max(2, int(4 * s)))
    d.ellipse((x + 32 * s, y + 8 * s, x + 38 * s, y + 14 * s), fill=YELLOW)
    if with_text:
        T(d, x + 54 * s, y + 8 * s, "SUPER SPORT", int(19 * s), WHITE if dark else NAVY, "bold")


def fox(d: ImageDraw.ImageDraw, cx: float, cy: float, s: float = 1.0) -> None:
    """Mascotte vectorielle Super Fox (dessinée en formes simples)."""
    # queue
    d.ellipse((cx + 16 * s, cy + 14 * s, cx + 62 * s, cy + 50 * s), fill=ORANGE)
    d.ellipse((cx + 44 * s, cy + 18 * s, cx + 68 * s, cy + 38 * s), fill=WHITE)
    # corps
    d.ellipse((cx - 30 * s, cy - 2 * s, cx + 30 * s, cy + 52 * s), fill=ORANGE)
    d.ellipse((cx - 18 * s, cy + 10 * s, cx + 18 * s, cy + 46 * s), fill=WHITE)
    # oreilles
    d.polygon([(cx - 30 * s, cy - 8 * s), (cx - 28 * s, cy - 56 * s), (cx - 4 * s, cy - 26 * s)], fill=ORANGE)
    d.polygon([(cx + 30 * s, cy - 8 * s), (cx + 28 * s, cy - 56 * s), (cx + 4 * s, cy - 26 * s)], fill=ORANGE)
    d.polygon([(cx - 24 * s, cy - 16 * s), (cx - 24 * s, cy - 44 * s), (cx - 10 * s, cy - 26 * s)], fill=NAVY)
    d.polygon([(cx + 24 * s, cy - 16 * s), (cx + 24 * s, cy - 44 * s), (cx + 10 * s, cy - 26 * s)], fill=NAVY)
    # tête
    d.ellipse((cx - 32 * s, cy - 36 * s, cx + 32 * s, cy + 16 * s), fill=ORANGE)
    d.ellipse((cx - 22 * s, cy - 18 * s, cx, cy + 4 * s), fill=WHITE)
    d.ellipse((cx, cy - 18 * s, cx + 22 * s, cy + 4 * s), fill=WHITE)
    d.ellipse((cx - 14 * s, cy - 22 * s, cx - 16 * s + 8 * s, cy - 12 * s), fill=NAVY)
    d.ellipse((cx + 8 * s, cy - 22 * s, cx + 16 * s, cy - 12 * s), fill=NAVY)
    d.ellipse((cx - 5 * s, cy - 12 * s, cx + 5 * s, cy - 3 * s), fill=NAVY)
    d.arc((cx - 10 * s, cy - 6 * s, cx, cy + 8 * s), 20, 150, fill=NAVY, width=max(2, int(2 * s)))
    d.arc((cx, cy - 6 * s, cx + 10 * s, cy + 8 * s), 30, 160, fill=NAVY, width=max(2, int(2 * s)))
    # pattes
    d.ellipse((cx - 26 * s, cy + 42 * s, cx - 6 * s, cy + 56 * s), fill=NAVY)
    d.ellipse((cx + 6 * s, cy + 42 * s, cx + 26 * s, cy + 56 * s), fill=NAVY)


def app_shell(active: str, title: str, subtitle: str, badge_text: str = "",
              role: str = "MEMBER", height: int = 1024, action: str | None = None,
              action_style: str = "primary"):
    W = 1440
    img = Image.new("RGB", (W, height), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 240, height), fill=NAVY)
    logo(d, 26, 26, 0.85, dark=True)
    T(d, 26, 82, "ESPACE MEMBRE", 11, "#94a3b8", "bold")
    nav = [
        ("Tableau de bord", "dashboard"),
        ("Abonnements", "subscriptions"),
        ("Coaching virtuel", "coaching"),
        ("Cours collectifs", "classes"),
        ("Salles", "gyms"),
        ("Défis", "challenges"),
        ("Suivi physique", "health"),
        ("Nutrition", "nutrition"),
        ("Profil", "profile"),
    ]
    if role == "ADMIN":
        nav.append(("Utilisateurs", "users"))
    y = 108
    for label, key in nav:
        is_active = key == active
        if is_active:
            rr(d, (14, y, 226, y + 42), 11, fill=ORANGE)
        dot = WHITE if is_active else "#64748b"
        d.ellipse((30, y + 17, 38, y + 25), fill=dot)
        T(d, 50, y + 20, label, 14, WHITE if is_active else "#cbd5e1",
          "bold" if is_active else "semibold", anchor="lm")
        y += 46
    # carte utilisateur en bas
    by = height - 104
    rr(d, (16, by, 224, by + 84), 14, fill="#1e293b")
    avatar(d, 46, by + 42, 20, "LB" if role == "MEMBER" else "AA", bg=ORANGE, fg=WHITE, size=13)
    T(d, 76, by + 23, "Lucas Bernard" if role == "MEMBER" else "Alex Admin", 13, WHITE, "bold")
    T(d, 76, by + 43, "MEMBER" if role == "MEMBER" else "ADMIN", 11, YELLOW, "bold")
    # topbar
    d.rectangle((240, 0, W, 72), fill=WHITE)
    d.line((240, 72, W, 72), fill=BORDER, width=1)
    names = {k: v for v, k in nav}
    T(d, 276, 36, f"Espace membre   /   {names.get(active, active)}", 14, SLATE, "semibold", anchor="lm")
    rr(d, (W - 330, 18, W - 150, 54), 10, fill="#f8fafc", outline=BORDER)
    T(d, W - 314, 36, "Recherche rapide…", 13, MUTED, anchor="lm")
    d.ellipse((W - 132, 22, W - 104, 50), fill=SOFT)
    d.ellipse((W - 119, 30, W - 105, 44), fill=SLATE)
    T(d, W - 94, 27, "Notifications", 12, SLATE, "semibold")
    # header
    if badge_text:
        badge(d, 276, 98, badge_text, ORANGE, WHITE, 11, 24, 11)
    T(d, 276, 132, title, 31, NAVY, "bold")
    T(d, 276, 178, subtitle, 15, SLATE)
    if action:
        wbtn = max(180, int(d.textlength(action, font=F(14, "bold"))) + 48)
        button(d, W - 36 - wbtn, 124, wbtn, action, action_style, 44)
    content = {"x": 276, "y": 232, "w": W - 276 - 36, "h": height - 232 - 28}
    return img, d, content


def save(img: Image.Image, rel: str) -> None:
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, "PNG", optimize=True)
    print("saved", rel, img.size)


def new_page(w: int = 1440, h: int = 1024):
    img = Image.new("RGB", (w, h), BG)
    return img, ImageDraw.Draw(img)

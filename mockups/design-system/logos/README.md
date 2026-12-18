# SUPER SPORT — Propositions de logo

3 propositions d'identité visuelle pour **SUPER SPORT**, conformes à la charte (`AGENTS.md` §5.1, `.opencode/agents/UX.md` §3 et §4) :

- Nom : **SUPER SPORT** — « SUPER » blanc sur fond sombre / gris très foncé sur fond clair, « SPORT » toujours en rouge `#D90429`.
- Signature : `FITNESS · COACHING · PERFORMANCE` (Inter SemiBold, letter-spacing).
- Typographie : **Bebas Neue** pour le wordmark et les titres, **Inter** pour la signature et les planches.
  Tous les textes sont **convertis en chemins vectoriels** dans les SVG : aucune police externe n'est requise pour l'affichage.
- Le rouge est la couleur dominante de la marque ; chaque proposition reste lisible sur fond clair (`#FFFFFF`) et fond sombre (`#141414`).

## Les 3 concepts

### 1. Power Mark — `proposition-1-power-mark/`

Monogramme **« SS » géométrique** (deux S angulaires en traits pleins, miter) dans un **badge chamferé** rouge en dégradé `#D90429 → #A60321`, avec un **haltère stylisé intégré** en partie basse (barre + 2 disques par côté).
Lecture immédiate, très bonne tenue en petite taille (favicon, avatar, app icon). C'est la proposition la plus « marque ».

### 2. Athlete — `proposition-2-athlete/`

**Sportif vectoriel stylisé** (aplats, sans visage) en tenue blanche/rose pâle, bras levés tenant un **haltère** au-dessus de la tête, jambes en appui large, shorts/chaussures/cheveux `#141414`, le tout inscrit dans un **disque rouge** `#D90429 → #A60321`.
C'est la proposition la plus littérale par rapport à la demande « sportif/sportive dessinée tenant un haltère stylisé » et la plus incarnée (coaching, motivation).

### 3. Energy Bolt — `proposition-3-energy-bolt/`

**Badge incliné** (rounded square skewé `-8°`) en dégradé rouge, traversé par un **éclair blanc** et un **haltère sombre** `#141414` horizontal.
Symbole dynamique et énergique, qui combine éclair (énergie/performance) et haltère (musculation). Le plus « punchy » des trois, lisible dès 24 px.

## Arborescence

```text
mockups/design-system/logos/
├── README.md
├── logos-comparaison.png          # planche des 3 propositions côte à côte (2250 × 1375)
├── logos-comparaison.svg          # source vectorielle de la planche
├── proposition-1-power-mark/
│   ├── logo-horizontal.svg        # version principale, fond sombre #141414 inclus (viewBox 1080×320)
│   ├── logo-horizontal.png        # 2160 × 640
│   ├── logo-horizontal-light.svg  # variante fond clair #FFFFFF inclus
│   ├── logo-horizontal-light.png  # 2160 × 640
│   ├── logo-compact.svg           # marque seule 200×200, fond transparent
│   ├── logo-compact.png           # 800 × 800, fond transparent
│   ├── logo-compact-monochrome.svg# marque seule monochrome 200×200, fond transparent
│   ├── logo-monochrome.svg        # horizontal 1 couleur #141414, fond transparent
│   ├── logo-monochrome.png        # 2160 × 640, fond transparent
│   ├── presentation.svg           # source vectorielle de la planche
│   └── presentation.png           # planche de présentation 2000 × 1550
├── proposition-2-athlete/         # mêmes fichiers
└── proposition-3-energy-bolt/     # mêmes fichiers
```

Fichiers demandés :

| Fichier | Rôle |
|---|---|
| `logo-horizontal.svg` | Logo principal horizontal sur fond sombre `#141414` |
| `logo-horizontal.png` | Export PNG haute résolution du précédent |
| `logo-compact.svg` | Version compacte (icône / mark seul, 200 × 200, sans fond) |
| `logo-monochrome.svg` | Version monochrome horizontale (1 seule teinte `#141414`, fond transparent, effets de découpe en réserve) |
| `presentation.png` | Planche de présentation : fond sombre, fond clair, monochrome, compact, concept, palette |

Fichiers complémentaires ajoutés : `logo-horizontal-light.svg/.png` (variante fond clair), `logo-compact.png`, `logo-compact-monochrome.svg`, `logo-monochrome.png`, `presentation.svg`, `logos-comparaison.svg/.png`.

## Palette utilisée

| Couleur | Code | Usage dans les logos |
|---|---|---|
| Rouge vif | `#D90429` | Badges, « SPORT », accents |
| Rouge foncé | `#A60321` | Dégradés, ombres de badge, bas du disque Athlete |
| Blanc pur | `#FFFFFF` | « SUPER » sur fond sombre, pictos, éclair |
| Rose pâle | `#FFF5F6` | Peau/surfaces du sportif, tagline sur fond sombre, fond des planches |
| Gris très foncé | `#141414` | Fond sombre, textes sur fond clair, shorts/cheveux/chaussures, haltère Energy Bolt |
| Gris moyen | `#595959` | Textes secondaires des planches |
| Bordeaux | `#8E0000` | Réservé aux erreurs/alertes (non utilisé dans les logos) |

## Notes techniques

- SVG **autoporteurs** : `xmlns`, `viewBox`, dimensions, `<title>` + `aria-label`; aucun `font-family`, `<text>`, `<image>` ni `href` externe (vérifié).
- Textes vectorisés depuis Bebas Neue (OFL) et Inter (OFL, instance variable `wght=600`).
- Versions monochromes : une seule teinte `#141414` avec découpes en réserve (masques SVG) pour rester lisibles sur fond clair ; pour un usage sur fond sombre, remplacer `#141414` par `#FFFFFF` (ou la couleur d'accent).
- Les fonds `#141414` / `#FFFFFF` des versions horizontales sont des `<rect>` pleine page : les retirer pour un usage sur fond transparent.
- PNG générés depuis les SVG avec `resvg` (`resvg-py`), sans police système.
- Validation : `xmllint --noout` OK sur les 19 SVG ; dimensions PNG vérifiées avec `sips`.

## Vérifications effectuées

- `xmllint --noout` : 19/19 SVG valides (aucune erreur).
- Absence de dépendance externe (police, image, lien) dans les SVG : vérifiée par `grep`.
- PNG : 16 fichiers générés, dimensions contrôlées (`sips`) et rendu visuel contrôlé pour les 3 planches, `logos-comparaison.png`, `logo-horizontal.png` et `logo-compact.png` de la proposition 2.
- Non vérifié : rendu dans les navigateurs (Chrome/Firefox/Safari) et intégration Angular ; rendu visuel individuel de chaque PNG secondaire (déduit du même moteur de rendu que les SVG validés).

# Super SPORT — UX et Design System

## 1. Principes

- Interface moderne, énergique et professionnelle, en français, responsive (desktop, tablette, mobile).
- Hiérarchie claire : un en-tête de page (badge, titre, sous-titre), puis les contenus en cartes.
- États explicites pour chaque écran : chargement, vide, erreur avec bouton « Réessayer », succès.
- Accessibilité : contrastes suffisants, focus visibles, `aria-label` sur les contrôles et barres de progression, textes alternatifs sur les SVG, navigation clavier via les composants Angular Material.
- Mouvements discrets : transitions de 150–200 ms (survol des cartes, soulignement actif).

## 2. Identité visuelle

| Token | Valeur | Usage |
| --- | --- | --- |
| `--ss-red` | `#D90429` | Couleur primaire, actions, accents |
| `--ss-red-dark` | `#A60321` | Survol / états actifs / dégradés |
| `--ss-red-soft` | `#FFF5F6` | Fonds secondaires, mises en avant |
| `--ss-dark` | `#141414` | Fond sombre, titres, navigation |
| `--ss-error` | `#8E0000` | Erreurs et alertes |
| `--ss-bg` | `#FFF5F6` | Fond de l'application |
| `--ss-border` | `#EFD9DD` | Bordures des cartes |
| `--ss-text` / `--ss-gray` | `#141414` / `#595959` | Texte principal / secondaire |
| `--ss-surface` | `#FFFFFF` | Surfaces et cartes |

Typographie : **Bebas Neue** pour les titres et le wordmark, **Inter** pour le texte courant. Rayons : 18 px pour les cartes, 999 px pour les badges et boutons « pill ». Ombres douces.

Logo retenu : proposition 3 **Energy Bolt** (badge incliné rouge `#D90429 → #A60321`, éclair blanc et haltère sombre `#141414`), décliné dans `app-logo` (marque + wordmark « SUPER » / « SPORT ») et dans `/assets/brand/logo.svg` (favicon).

Angular Material 22 fournit les composants interactifs (boutons, formulaires, sélecteurs, toggles, snackbars) ; le thème prébuilt est surchargé par les tokens Super SPORT dans `src/styles.css`.

## 3. Composants partagés

- `app-logo` : marque Super SPORT (SVG Energy Bolt + wordmark).
- `app-mascot` : **Super Fox**, mascotte vectorielle (renard rouge et gris très foncé) utilisée sur le tableau de bord, les défis et la nutrition.
- `app-state` : blocs chargement / erreur / vide réutilisables.
- Classes globales : `.page`, `.page-header`, `.card`, `.card--dark`, `.card--accent`, `.grid`, `.badge` (variantes couleur), `.notice`, `.progress`, `.ss-table`, `.form-grid`, `.icon-circle`, `.section`.

Icônes : Material Icons pour la navigation ; SVG vectoriels légers pour les illustrations (programmes, salles, recettes) dans `frontend/public/assets/`.

## 4. Iconographie vectorielle

- Coaching : 5 illustrations SVG (`/assets/coaching/exercise-1..5.svg`), une seule vidéo max par programme (non fournie par défaut).
- Salles : 4 façades SVG (`/assets/gyms/{paris,lyon,marseille,lille}.svg`).
- Nutrition : illustration de recette (`/assets/nutrition/recipe.svg`).
- Marque : `/assets/brand/logo.svg`.

## 5. Navigation

- **Publique** : Accueil (`/`), Connexion (`/login`), Inscription (`/register`).
- **Application** (`/app`, authentifiée, `MainLayoutComponent`) :
  - Tableau de bord, Abonnements, Coaching virtuel, Cours collectifs, Salles, Défis, Suivi physique, Nutrition, Profil.
  - Administration des utilisateurs (`/app/users`) réservée au rôle ADMIN.
  - Liens vers le planning et la gestion des cours pour les rôles ADMIN et COACH.
- Sur mobile, la barre latérale devient un menu repliable.

## 6. Écrans clés et états

| Écran | Points UX |
| --- | --- |
| Accueil | Hero, chiffres clés, fonctionnalités, formules, aperçu des salles, appel à l'action |
| Connexion / Inscription | Reactive Forms, boutons de remplissage des comptes de démo, erreurs API lisibles |
| Tableau de bord | 4 indicateurs, défi du jour avec progression, prochaine réservation, conseils du renard, accès rapides |
| Abonnements | Abonnement actif, comparaison des 3 formules, panneau de paiement simulé avec avertissement, historique et transactions |
| Coaching | Filtres niveau/type, cartes illustrées, détail avec galerie, progression et exercices |
| Cours collectifs | Filtres type/mode/salle, planning groupé par jour, places restantes, réservation/annulation, historique, création de cours pour le staff |
| Salles | Carte Leaflet interactive + liste, fiche détaillée avec mini-carte, horaires, équipements, coachs, cours à venir |
| Défis | Défi du jour, progression, validation, récompenses, classement, historique |
| Suivi physique | IMC et estimations avec mention « indicatif », formulaire de mesure, graphique SVG, objectifs |
| Nutrition | Conseil du jour, hydratation, recettes filtrables, avertissement non médical |
| Profil | Informations, mot de passe, rappel de sécurité |

Les maquettes PNG de référence se trouvent dans `mockups/pages/`, `mockups/components/` et `mockups/design-system/`.

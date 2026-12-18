import { Routes } from '@angular/router';

import { authGuard, guestGuard, roleGuard } from './core/auth/auth.guard';

export const routes: Routes = [
  {
    path: '',
    title: 'Super SPORT — Votre salle, votre rythme',
    loadComponent: () => import('./features/landing/landing.page').then((m) => m.LandingPage),
  },
  {
    path: 'login',
    title: 'Connexion — Super SPORT',
    canActivate: [guestGuard],
    loadComponent: () => import('./features/auth/login.page').then((m) => m.LoginPage),
  },
  {
    path: 'register',
    title: 'Inscription — Super SPORT',
    canActivate: [guestGuard],
    loadComponent: () => import('./features/auth/register.page').then((m) => m.RegisterPage),
  },
  {
    path: 'app',
    canActivate: [authGuard],
    loadComponent: () => import('./layouts/main-layout.component').then((m) => m.MainLayoutComponent),
    children: [
      { path: '', pathMatch: 'full', redirectTo: 'dashboard' },
      {
        path: 'dashboard',
        title: 'Tableau de bord — Super SPORT',
        loadComponent: () => import('./features/dashboard/dashboard.page').then((m) => m.DashboardPage),
      },
      {
        path: 'messaging',
        title: 'Messagerie — Super SPORT',
        loadComponent: () => import('./features/messaging/messaging.page').then((m) => m.MessagingPage),
      },
      {
        path: 'subscriptions',
        title: 'Abonnements — Super SPORT',
        loadComponent: () =>
          import('./features/subscriptions/subscriptions.page').then((m) => m.SubscriptionsPage),
      },
      {
        path: 'coaching',
        title: 'Coaching virtuel — Super SPORT',
        loadComponent: () => import('./features/coaching/coaching.page').then((m) => m.CoachingPage),
      },
      {
        path: 'coaching/:id',
        title: 'Programme — Super SPORT',
        loadComponent: () =>
          import('./features/coaching/program-detail.page').then((m) => m.ProgramDetailPage),
      },
      {
        path: 'classes',
        title: 'Cours collectifs — Super SPORT',
        loadComponent: () =>
          import('./features/live-classes/classes.page').then((m) => m.ClassesPage),
      },
      {
        path: 'gyms',
        title: 'Salles — Super SPORT',
        loadComponent: () => import('./features/gyms/gyms.page').then((m) => m.GymsPage),
      },
      {
        path: 'gyms/:slug',
        title: 'Détail de la salle — Super SPORT',
        loadComponent: () => import('./features/gyms/gym-detail.page').then((m) => m.GymDetailPage),
      },
      {
        path: 'challenges',
        title: 'Défis — Super SPORT',
        loadComponent: () =>
          import('./features/challenges/challenges.page').then((m) => m.ChallengesPage),
      },
      {
        path: 'health',
        title: 'Suivi physique — Super SPORT',
        loadComponent: () => import('./features/health/health.page').then((m) => m.HealthPage),
      },
      {
        path: 'nutrition',
        title: 'Nutrition — Super SPORT',
        loadComponent: () => import('./features/nutrition/nutrition.page').then((m) => m.NutritionPage),
      },
      {
        path: 'profile',
        title: 'Mon profil — Super SPORT',
        loadComponent: () => import('./features/profile/profile.page').then((m) => m.ProfilePage),
      },
      {
        path: 'users',
        title: 'Utilisateurs — Super SPORT',
        canActivate: [roleGuard('ADMIN')],
        loadComponent: () => import('./features/users/users.page').then((m) => m.UsersPage),
      },
    ],
  },
  { path: '**', redirectTo: '' },
];

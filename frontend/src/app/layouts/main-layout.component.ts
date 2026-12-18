import { Component, DestroyRef, computed, effect, inject, signal } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { BreakpointObserver } from '@angular/cdk/layout';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatSidenavModule } from '@angular/material/sidenav';
import { MatMenuModule } from '@angular/material/menu';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { map } from 'rxjs';

import { AuthService } from '../core/auth/auth.service';
import { MessagingService } from '../features/messaging/messaging.service';
import { LogoComponent } from '../shared/components/logo.component';

interface NavItem {
  path: string;
  label: string;
  icon: string;
  adminOnly?: boolean;
}

@Component({
  selector: 'app-main-layout',
  imports: [
    RouterOutlet,
    RouterLink,
    RouterLinkActive,
    MatSidenavModule,
    MatIconModule,
    MatButtonModule,
    MatMenuModule,
    LogoComponent,
  ],
  templateUrl: './main-layout.component.html',
  styleUrl: './main-layout.component.css',
})
export class MainLayoutComponent {
  readonly auth = inject(AuthService);
  readonly messaging = inject(MessagingService);
  private readonly breakpoints = inject(BreakpointObserver);
  private readonly destroyRef = inject(DestroyRef);

  readonly isMobile = toSignal(
    this.breakpoints.observe('(max-width: 900px)').pipe(map((result) => result.matches)),
    { initialValue: false },
  );
  readonly opened = signal(true);

  private readonly allNav: NavItem[] = [
    { path: '/app/dashboard', label: 'Tableau de bord', icon: 'dashboard' },
    { path: '/app/messaging', label: 'Messagerie', icon: 'forum' },
    { path: '/app/subscriptions', label: 'Abonnements', icon: 'workspace_premium' },
    { path: '/app/coaching', label: 'Coaching virtuel', icon: 'fitness_center' },
    { path: '/app/classes', label: 'Cours collectifs', icon: 'event' },
    { path: '/app/gyms', label: 'Salles', icon: 'location_on' },
    { path: '/app/challenges', label: 'Défis', icon: 'emoji_events' },
    { path: '/app/health', label: 'Suivi physique', icon: 'monitor_heart' },
    { path: '/app/nutrition', label: 'Nutrition', icon: 'restaurant' },
    { path: '/app/profile', label: 'Profil', icon: 'person' },
    { path: '/app/users', label: 'Utilisateurs', icon: 'group', adminOnly: true },
  ];

  readonly navItems = computed(() => this.allNav.filter((item) => !item.adminOnly || this.auth.isAdmin()));

  readonly initials = computed(() => {
    const user = this.auth.user();
    if (!user) {
      return '?';
    }
    const source = `${user.first_name.charAt(0)}${user.last_name.charAt(0)}`;
    return (source.trim() || user.username.slice(0, 2)).toUpperCase();
  });

  constructor() {
    effect(() => {
      this.opened.set(!this.isMobile());
    });
    if (this.auth.token()) {
      this.messaging.connect();
      this.messaging.loadContacts().subscribe({ error: () => undefined });
    }
    this.destroyRef.onDestroy(() => this.messaging.disconnect());
  }

  closeOnMobile(): void {
    if (this.isMobile()) {
      this.opened.set(false);
    }
  }

  logout(): void {
    this.auth.logout();
  }
}

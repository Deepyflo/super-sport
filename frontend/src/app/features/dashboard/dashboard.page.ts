import { Component, OnInit, inject, signal } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { RouterLink } from '@angular/router';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage, formatDate } from '../../core/http-error';
import { DashboardSummary } from '../../core/models/api.models';
import { MascotComponent } from '../../shared/components/mascot.component';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { DashboardService } from './dashboard.service';

@Component({
  selector: 'app-dashboard-page',
  imports: [MatButtonModule, MatIconModule, RouterLink, MascotComponent, StateBlockComponent],
  templateUrl: './dashboard.page.html',
  styleUrl: './dashboard.page.css',
})
export class DashboardPage implements OnInit {
  readonly auth = inject(AuthService);
  private readonly dashboard = inject(DashboardService);

  readonly summary = signal<DashboardSummary | null>(null);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly formatDate = formatDate;

  readonly quickLinks = [
    { path: '/app/classes', icon: 'event', label: 'Réserver un cours' },
    { path: '/app/coaching', icon: 'fitness_center', label: 'Voir les programmes' },
    { path: '/app/challenges', icon: 'emoji_events', label: 'Défi du jour' },
    { path: '/app/health', icon: 'monitor_heart', label: 'Ajouter une mesure' },
    { path: '/app/nutrition', icon: 'restaurant', label: 'Conseil nutrition' },
    { path: '/app/gyms', icon: 'location_on', label: 'Trouver une salle' },
  ];

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    this.dashboard.summary().subscribe({
      next: (summary) => {
        this.summary.set(summary);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Impossible de charger le tableau de bord'));
        this.loading.set(false);
      },
    });
  }

  challengePercent(): number {
    const challenge = this.summary()?.today_challenge;
    if (!challenge || !challenge.target_value) {
      return 0;
    }
    return Math.min(100, Math.round((challenge.progress_value / challenge.target_value) * 100));
  }
}

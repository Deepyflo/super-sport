import { Component, OnInit, inject, signal } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { RouterLink } from '@angular/router';

import { formatPrice } from '../../core/http-error';
import { Gym, Plan } from '../../core/models/api.models';
import { LogoComponent } from '../../shared/components/logo.component';
import { MascotComponent } from '../../shared/components/mascot.component';
import { GymService } from '../gyms/gym.service';
import { SubscriptionService } from '../subscriptions/subscription.service';

interface FeatureCard {
  icon: string;
  title: string;
  text: string;
  link: string;
}

@Component({
  selector: 'app-landing-page',
  imports: [RouterLink, MatButtonModule, MatIconModule, LogoComponent, MascotComponent],
  templateUrl: './landing.page.html',
  styleUrl: './landing.page.css',
})
export class LandingPage implements OnInit {
  private readonly subscriptions = inject(SubscriptionService);
  private readonly gymsService = inject(GymService);

  readonly plans = signal<Plan[]>([]);
  readonly gyms = signal<Gym[]>([]);
  readonly formatPrice = formatPrice;

  readonly features: FeatureCard[] = [
    { icon: 'fitness_center', title: 'Coaching virtuel', text: 'Des programmes structurés par niveau et objectif, avec exercices détaillés et progression.', link: '/register' },
    { icon: 'event', title: 'Cours collectifs en direct', text: 'HIIT, yoga, pilates, crossfit… en salle ou en ligne. Réservez votre place en un clic.', link: '/register' },
    { icon: 'location_on', title: '4 salles près de vous', text: 'Paris, Lyon, Marseille, Lille : équipements, horaires et coachs sur une carte interactive.', link: '/register' },
    { icon: 'emoji_events', title: 'Défis quotidiens', text: 'Relevez le défi du jour avec Super Fox, gagnez des XP, des badges et grimpez au classement.', link: '/register' },
    { icon: 'monitor_heart', title: 'Suivi physique', text: 'Poids, IMC, estimations caloriques et objectifs : visualisez votre évolution.', link: '/register' },
    { icon: 'restaurant', title: 'Conseils nutrition', text: 'Un conseil du jour, des recettes équilibrées et des repères d’hydratation.', link: '/register' },
  ];

  ngOnInit(): void {
    this.subscriptions.listPlans().subscribe({
      next: (plans) => this.plans.set(plans),
      error: () => this.plans.set([]),
    });
    this.gymsService.list().subscribe({
      next: (gyms) => this.gyms.set(gyms),
      error: () => this.gyms.set([]),
    });
  }
}

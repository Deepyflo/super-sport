import { Component, OnInit, inject, signal } from '@angular/core';
import { DecimalPipe } from '@angular/common';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatSelectModule } from '@angular/material/select';

import { extractErrorMessage, formatDate } from '../../core/http-error';
import { HealthStats, NutritionTip, Recipe } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { MascotComponent } from '../../shared/components/mascot.component';
import { NutritionService } from './nutrition.service';
import { HealthService } from '../health/health.service';

@Component({
  selector: 'app-nutrition-page',
  imports: [DecimalPipe, MatButtonModule, MatIconModule, MatSelectModule, StateBlockComponent, MascotComponent],
  templateUrl: './nutrition.page.html',
  styleUrl: './nutrition.page.css',
})
export class NutritionPage implements OnInit {
  private readonly service = inject(NutritionService);
  private readonly healthService = inject(HealthService);

  readonly tip = signal<NutritionTip | null>(null);
  readonly tips = signal<NutritionTip[]>([]);
  readonly recipes = signal<Recipe[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly mealType = signal('');
  readonly healthStats = signal<HealthStats | null>(null);

  readonly formatDate = formatDate;
  readonly mealLabels: Record<string, string> = {
    BREAKFAST: 'Petit-déjeuner',
    LUNCH: 'Déjeuner',
    DINNER: 'Dîner',
    SNACK: 'Collation',
  };
  readonly mealFilters = [
    { value: '', label: 'Tous les repas' },
    { value: 'BREAKFAST', label: 'Petit-déjeuner' },
    { value: 'LUNCH', label: 'Déjeuner' },
    { value: 'DINNER', label: 'Dîner' },
    { value: 'SNACK', label: 'Collation' },
  ];

  ngOnInit(): void {
    this.load();
    this.healthService.stats().subscribe({
      next: (stats) => this.healthStats.set(stats),
      error: () => undefined,
    });
  }

  hydrationTarget(): number | null {
    const stats = this.healthStats();
    if (!stats?.weight_kg) {
      return null;
    }
    const bmi = stats.bmi ?? 22;
    const mlPerKg = bmi < 18.5 ? 35 : bmi < 25 ? 35 : bmi < 30 ? 30 : 25;
    return Math.round((stats.weight_kg * mlPerKg) / 100) / 10;
  }

  hydrationRate(): number {
    const bmi = this.healthStats()?.bmi;
    if (bmi == null) return 35;
    return bmi < 18.5 ? 35 : bmi < 25 ? 35 : bmi < 30 ? 30 : 25;
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    this.service.tipOfDay().subscribe({
      next: (tip) => this.tip.set(tip),
      error: () => undefined,
    });
    this.service.tips().subscribe({
      next: (tips) => {
        this.tips.set([...tips].reverse());
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Impossible de charger les conseils nutrition'));
        this.loading.set(false);
      },
    });
    this.loadRecipes();
  }

  loadRecipes(): void {
    this.service.recipes(this.mealType() || undefined).subscribe({
      next: (recipes) => this.recipes.set(recipes),
      error: () => this.recipes.set([]),
    });
  }

  onMealChange(value: string): void {
    this.mealType.set(value);
    this.loadRecipes();
  }
}

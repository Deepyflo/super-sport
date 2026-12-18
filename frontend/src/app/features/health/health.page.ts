import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatSnackBar } from '@angular/material/snack-bar';
import { MatDatepickerModule } from '@angular/material/datepicker';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage, formatDate, formatHeight } from '../../core/http-error';
import { Goal, HealthStats, Measurement } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { HealthService } from './health.service';

@Component({
  selector: 'app-health-page',
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
    MatSelectModule,
    MatDatepickerModule,
    StateBlockComponent,
  ],
  templateUrl: './health.page.html',
  styleUrl: './health.page.css',
})
export class HealthPage implements OnInit {
  private readonly service = inject(HealthService);
  private readonly snackBar = inject(MatSnackBar);
  readonly auth = inject(AuthService);
  private readonly fb = inject(NonNullableFormBuilder);

  readonly measurements = signal<Measurement[]>([]);
  readonly stats = signal<HealthStats | null>(null);
  readonly goals = signal<Goal[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly saving = signal(false);

  readonly formatDate = formatDate;
  readonly formatHeight = formatHeight;

  readonly measurementForm = this.fb.group({
    weight_kg: [null as number | null, [Validators.required, Validators.min(20), Validators.max(400)]],
    height_cm: [null as number | null, [Validators.min(50), Validators.max(260)]],
    body_fat_pct: [null as number | null, [Validators.min(0), Validators.max(70)]],
    notes: [''],
  });

  readonly goalForm = this.fb.group({
    title: ['', [Validators.required, Validators.minLength(2)]],
    target_value: [null as number | null, [Validators.required, Validators.min(1)]],
    current_value: [null as number | null, [Validators.min(0)]],
    unit: ['kg', Validators.required],
    deadline: [null as Date | null],
  });

  readonly unitOptions = ['kg', 'reps', 'sec', 'km', 'min'];

  readonly chart = computed(() => {
    const history = [...this.measurements()].reverse();
    if (history.length === 0) {
      return null;
    }
    const weights = history.map((m) => m.weight_kg);
    const min = Math.min(...weights);
    const max = Math.max(...weights);
    const span = max - min || 1;
    const left = 46;
    const right = 560;
    const top = 24;
    const bottom = 176;
    const points = history.map((m, index) => {
      const x = history.length === 1 ? (left + right) / 2 : left + (index * (right - left)) / (history.length - 1);
      const y = bottom - ((m.weight_kg - min) / span) * (bottom - top);
      return { x: Math.round(x), y: Math.round(y), weight: m.weight_kg, date: m.measured_at };
    });
    const polyline = points.map((p) => `${p.x},${p.y}`).join(' ');
    const area = `${left},${bottom} ${polyline} ${points[points.length - 1].x},${bottom}`;
    return {
      points,
      polyline,
      area,
      min,
      max,
      firstDate: history[0].measured_at,
      lastDate: history[history.length - 1].measured_at,
      left,
      right,
      bottom,
      top,
    };
  });

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    let pending = 3;
    const done = () => {
      pending -= 1;
      if (pending === 0) {
        this.loading.set(false);
      }
    };
    this.service.measurements().subscribe({
      next: (items) => { this.measurements.set(items); done(); },
      error: (err) => { this.error.set(extractErrorMessage(err)); done(); },
    });
    this.service.stats().subscribe({
      next: (stats) => { this.stats.set(stats); done(); },
      error: () => done(),
    });
    this.service.goals().subscribe({
      next: (goals) => { this.goals.set(goals); done(); },
      error: () => done(),
    });
    const height = this.auth.user()?.height_cm;
    if (height && !this.measurementForm.controls.height_cm.value) {
      this.measurementForm.controls.height_cm.setValue(height);
    }
  }

  addMeasurement(): void {
    if (this.measurementForm.invalid) {
      this.measurementForm.markAllAsTouched();
      return;
    }
    const value = this.measurementForm.getRawValue();
    if (!value.weight_kg) {
      return;
    }
    this.saving.set(true);
    this.service
      .addMeasurement({
        weight_kg: Number(value.weight_kg),
        height_cm: value.height_cm ? Number(value.height_cm) : null,
        body_fat_pct: value.body_fat_pct ? Number(value.body_fat_pct) : null,
        notes: value.notes,
      })
      .subscribe({
        next: (measurement) => {
          this.saving.set(false);
          this.snackBar.open(`Mesure enregistrée : ${measurement.weight_kg} kg, IMC ${measurement.bmi}.`, 'OK', { duration: 3500 });
          this.measurementForm.reset({ weight_kg: null, height_cm: measurement.height_cm, body_fat_pct: null, notes: '' });
          this.load();
          this.auth.loadMe().subscribe();
        },
        error: (err) => {
          this.saving.set(false);
          this.snackBar.open(extractErrorMessage(err, 'Enregistrement impossible'), 'Fermer', { duration: 4500 });
        },
      });
  }

  addGoal(): void {
    if (this.goalForm.invalid) {
      this.goalForm.markAllAsTouched();
      return;
    }
    const value = this.goalForm.getRawValue();
    this.service
      .createGoal({
        title: value.title,
        target_value: Number(value.target_value),
        current_value: Number(value.current_value ?? 0),
        unit: value.unit,
        deadline: value.deadline ? this.toDateString(value.deadline) : null,
      })
      .subscribe({
        next: (goal) => {
          this.goals.set([goal, ...this.goals()]);
          this.goalForm.reset({ title: '', target_value: null, current_value: null, unit: 'kg', deadline: null });
          this.snackBar.open('Objectif ajouté !', 'OK', { duration: 3000 });
        },
        error: (err) => this.snackBar.open(extractErrorMessage(err), 'Fermer', { duration: 4500 }),
      });
  }

  private toDateString(value: Date): string {
    const year = value.getFullYear();
    const month = String(value.getMonth() + 1).padStart(2, '0');
    const day = String(value.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
  }

  achieveGoal(goal: Goal): void {
    this.service.updateGoal(goal.id, { current_value: goal.target_value, status: 'ACHIEVED' }).subscribe({
      next: (updated) => {
        this.goals.set(this.goals().map((item) => (item.id === updated.id ? updated : item)));
        this.snackBar.open(`Objectif « ${updated.title} » atteint !`, 'OK', { duration: 3000 });
      },
      error: (err) => this.snackBar.open(extractErrorMessage(err), 'Fermer', { duration: 4500 }),
    });
  }

  goalPercent(goal: Goal): number {
    if (!goal.target_value) {
      return 0;
    }
    return Math.min(100, Math.round((goal.current_value / goal.target_value) * 100));
  }
}

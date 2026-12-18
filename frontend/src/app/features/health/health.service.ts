import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { Goal, HealthStats, Measurement } from '../../core/models/api.models';

export interface MeasurementPayload {
  weight_kg: number;
  height_cm?: number | null;
  body_fat_pct?: number | null;
  notes?: string;
}

export interface GoalPayload {
  title: string;
  target_value: number;
  current_value: number;
  unit: string;
  deadline?: string | null;
}

@Injectable({ providedIn: 'root' })
export class HealthService {
  private readonly http = inject(HttpClient);

  measurements(): Observable<Measurement[]> {
    return this.http.get<Measurement[]>('/api/health/measurements');
  }

  addMeasurement(payload: MeasurementPayload): Observable<Measurement> {
    return this.http.post<Measurement>('/api/health/measurements', payload);
  }

  stats(): Observable<HealthStats> {
    return this.http.get<HealthStats>('/api/health/stats');
  }

  goals(): Observable<Goal[]> {
    return this.http.get<Goal[]>('/api/health/goals');
  }

  createGoal(payload: GoalPayload): Observable<Goal> {
    return this.http.post<Goal>('/api/health/goals', payload);
  }

  updateGoal(id: number, payload: { current_value?: number; status?: string }): Observable<Goal> {
    return this.http.patch<Goal>(`/api/health/goals/${id}`, payload);
  }
}

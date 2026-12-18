import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { Gym, GymDetail } from '../../core/models/api.models';

export interface CreateGymPayload {
  name: string;
  description: string;
  address: string;
  city: string;
  postal_code: string;
  latitude: number;
  longitude: number;
  opening_hours: Record<string, string>;
  equipment: string[];
  capacity: number;
  image_url: string;
  phone: string;
}

@Injectable({ providedIn: 'root' })
export class GymService {
  private readonly http = inject(HttpClient);

  list(): Observable<Gym[]> {
    return this.http.get<Gym[]>('/api/gyms');
  }

  get(slug: string): Observable<GymDetail> {
    return this.http.get<GymDetail>(`/api/gyms/${slug}`);
  }

  create(payload: CreateGymPayload): Observable<Gym> {
    return this.http.post<Gym>('/api/gyms', payload);
  }
}

import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { Gym, GymDetail } from '../../core/models/api.models';

@Injectable({ providedIn: 'root' })
export class GymService {
  private readonly http = inject(HttpClient);

  list(): Observable<Gym[]> {
    return this.http.get<Gym[]>('/api/gyms');
  }

  get(slug: string): Observable<GymDetail> {
    return this.http.get<GymDetail>(`/api/gyms/${slug}`);
  }
}

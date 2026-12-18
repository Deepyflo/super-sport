import { HttpClient, HttpParams } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { Booking, LiveClass } from '../../core/models/api.models';

export interface ClassFilters {
  class_type?: string;
  online?: boolean | null;
  gym_id?: number | null;
}

export interface CreateClassPayload {
  title: string;
  class_type: string;
  gym_id: number | null;
  is_online: boolean;
  start_at: string;
  duration_min: number;
  capacity: number;
  room: string;
  description: string;
}

@Injectable({ providedIn: 'root' })
export class LiveClassService {
  private readonly http = inject(HttpClient);

  list(filters: ClassFilters = {}): Observable<LiveClass[]> {
    let params = new HttpParams();
    if (filters.class_type) {
      params = params.set('class_type', filters.class_type);
    }
    if (filters.online !== null && filters.online !== undefined) {
      params = params.set('online', String(filters.online));
    }
    if (filters.gym_id) {
      params = params.set('gym_id', String(filters.gym_id));
    }
    return this.http.get<LiveClass[]>('/api/classes', { params });
  }

  book(classId: number): Observable<LiveClass> {
    return this.http.post<LiveClass>(`/api/classes/${classId}/bookings`, {});
  }

  cancel(bookingId: number): Observable<void> {
    return this.http.delete<void>(`/api/bookings/${bookingId}`);
  }

  myBookings(): Observable<Booking[]> {
    return this.http.get<Booking[]>('/api/bookings/me');
  }

  create(payload: CreateClassPayload): Observable<LiveClass> {
    return this.http.post<LiveClass>('/api/classes', payload);
  }
}

import { HttpClient, HttpParams } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { Program, ProgramLevel, SessionType } from '../../core/models/api.models';

@Injectable({ providedIn: 'root' })
export class CoachingService {
  private readonly http = inject(HttpClient);

  list(level?: ProgramLevel | '', sessionType?: SessionType | ''): Observable<Program[]> {
    let params = new HttpParams();
    if (level) {
      params = params.set('level', level);
    }
    if (sessionType) {
      params = params.set('session_type', sessionType);
    }
    return this.http.get<Program[]>('/api/programs', { params });
  }

  get(id: number): Observable<Program> {
    return this.http.get<Program>(`/api/programs/${id}`);
  }
}

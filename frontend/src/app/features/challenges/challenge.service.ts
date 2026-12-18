import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { Challenge, LeaderboardEntry, Participation } from '../../core/models/api.models';

@Injectable({ providedIn: 'root' })
export class ChallengeService {
  private readonly http = inject(HttpClient);

  today(): Observable<Challenge | null> {
    return this.http.get<Challenge | null>('/api/challenges/today');
  }

  list(): Observable<Challenge[]> {
    return this.http.get<Challenge[]>('/api/challenges');
  }

  join(id: number): Observable<Challenge> {
    return this.http.post<Challenge>(`/api/challenges/${id}/join`, {});
  }

  progress(id: number, value: number): Observable<Challenge> {
    return this.http.post<Challenge>(`/api/challenges/${id}/progress`, { value });
  }

  history(): Observable<Participation[]> {
    return this.http.get<Participation[]>('/api/challenges/me');
  }

  leaderboard(): Observable<LeaderboardEntry[]> {
    return this.http.get<LeaderboardEntry[]>('/api/challenges/leaderboard');
  }
}

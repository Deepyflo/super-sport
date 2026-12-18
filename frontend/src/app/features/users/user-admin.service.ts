import { HttpClient, HttpParams } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { User, UserRole } from '../../core/models/api.models';

export interface CreateUserPayload {
  username: string;
  email: string;
  password: string;
  first_name: string;
  last_name: string;
  role: UserRole;
}

@Injectable({ providedIn: 'root' })
export class UserAdminService {
  private readonly http = inject(HttpClient);

  list(role?: UserRole | '', search?: string): Observable<User[]> {
    let params = new HttpParams();
    if (role) {
      params = params.set('role', role);
    }
    if (search) {
      params = params.set('search', search);
    }
    return this.http.get<User[]>('/api/users', { params });
  }

  create(payload: CreateUserPayload): Observable<User> {
    return this.http.post<User>('/api/users', payload);
  }

  update(id: number, payload: Partial<User> & { role?: UserRole }): Observable<User> {
    return this.http.patch<User>(`/api/users/${id}`, payload);
  }

  setActive(id: number, active: boolean): Observable<User> {
    return this.http.patch<User>(`/api/users/${id}/activation`, null, {
      params: new HttpParams().set('active', String(active)),
    });
  }
}

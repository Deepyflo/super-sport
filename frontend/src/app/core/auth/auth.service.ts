import { HttpClient } from '@angular/common/http';
import { Injectable, computed, inject, signal } from '@angular/core';
import { Router } from '@angular/router';
import { Observable, tap } from 'rxjs';

import { AuthResponse, User, UserRole } from '../models/api.models';

export interface RegisterPayload {
  username: string;
  email: string;
  password: string;
  first_name?: string;
  last_name?: string;
}

const TOKEN_KEY = 'supersport_token';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly http = inject(HttpClient);
  private readonly router = inject(Router);

  readonly user = signal<User | null>(null);
  readonly token = signal<string | null>(localStorage.getItem(TOKEN_KEY));
  readonly isAuthenticated = computed(() => this.token() !== null);
  readonly isAdmin = computed(() => this.user()?.role === 'ADMIN');
  readonly isStaff = computed(() => {
    const role = this.user()?.role;
    return role === 'ADMIN' || role === 'COACH';
  });

  login(username: string, password: string): Observable<AuthResponse> {
    return this.http
      .post<AuthResponse>('/api/auth/login', { username, password })
      .pipe(tap((response) => this.setSession(response)));
  }

  register(payload: RegisterPayload): Observable<AuthResponse> {
    return this.http
      .post<AuthResponse>('/api/auth/register', payload)
      .pipe(tap((response) => this.setSession(response)));
  }

  loadMe(): Observable<User> {
    return this.http.get<User>('/api/auth/me').pipe(tap((user) => this.user.set(user)));
  }

  updateUser(user: User): void {
    this.user.set(user);
  }

  updateProfile(payload: Record<string, unknown>): Observable<User> {
    return this.http.patch<User>('/api/auth/me', payload).pipe(tap((user) => this.user.set(user)));
  }

  changePassword(current_password: string, new_password: string): Observable<void> {
    return this.http.post<void>('/api/auth/me/password', { current_password, new_password });
  }

  hasRole(...roles: UserRole[]): boolean {
    const role = this.user()?.role;
    return !!role && roles.includes(role);
  }

  logout(): void {
    this.clearSession();
    void this.router.navigate(['/']);
  }

  clearSession(): void {
    localStorage.removeItem(TOKEN_KEY);
    this.token.set(null);
    this.user.set(null);
  }

  private setSession(response: AuthResponse): void {
    localStorage.setItem(TOKEN_KEY, response.access_token);
    this.token.set(response.access_token);
    this.user.set(response.user);
  }
}

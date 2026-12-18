import { TestBed } from '@angular/core/testing';
import { UrlTree, provideRouter } from '@angular/router';
import { signal } from '@angular/core';

import { User } from '../models/api.models';
import { authGuard, guestGuard, roleGuard } from './auth.guard';
import { AuthService } from './auth.service';

const member: User = {
  id: 3,
  username: 'member',
  email: 'member@supersport.fr',
  first_name: 'Lucas',
  last_name: 'Bernard',
  role: 'MEMBER',
  is_active: true,
  phone: null,
  birth_date: null,
  height_cm: 178,
  fitness_goal: null,
  avatar_url: null,
  xp: 340,
  level: 2,
  created_at: '2026-01-01T00:00:00Z',
};

describe('Auth guards', () => {
  let token: ReturnType<typeof signal<string | null>>;
  let user: ReturnType<typeof signal<User | null>>;

  beforeEach(() => {
    token = signal<string | null>(null);
    user = signal<User | null>(null);
    const authMock = {
      token,
      user,
      isAuthenticated: () => token() !== null,
      isAdmin: () => user()?.role === 'ADMIN',
      hasRole: (...roles: string[]) => !!user() && roles.includes(user()!.role),
    };
    TestBed.configureTestingModule({
      providers: [provideRouter([]), { provide: AuthService, useValue: authMock }],
    });
  });

  it('authGuard redirects unauthenticated users to /login', () => {
    const result = TestBed.runInInjectionContext(() => authGuard({} as never, {} as never));
    expect(result instanceof UrlTree).toBe(true);
    expect((result as UrlTree).toString()).toBe('/login');
  });

  it('authGuard allows authenticated users with a loaded profile', () => {
    token.set('token');
    user.set(member);
    const result = TestBed.runInInjectionContext(() => authGuard({} as never, {} as never));
    expect(result).toBe(true);
  });

  it('guestGuard redirects authenticated users to the dashboard', () => {
    token.set('token');
    const result = TestBed.runInInjectionContext(() => guestGuard({} as never, {} as never));
    expect(result instanceof UrlTree).toBe(true);
    expect((result as UrlTree).toString()).toBe('/app/dashboard');
  });

  it('roleGuard forbids non-admin users from the admin area', () => {
    user.set(member);
    const guard = roleGuard('ADMIN');
    const result = TestBed.runInInjectionContext(() => guard({} as never, {} as never));
    expect(result instanceof UrlTree).toBe(true);
    expect((result as UrlTree).toString()).toBe('/app/dashboard');
  });

  it('roleGuard allows admin users', () => {
    user.set({ ...member, role: 'ADMIN' });
    const guard = roleGuard('ADMIN');
    const result = TestBed.runInInjectionContext(() => guard({} as never, {} as never));
    expect(result).toBe(true);
  });
});

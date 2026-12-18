import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { provideRouter } from '@angular/router';

import { User } from '../models/api.models';
import { AuthService } from './auth.service';

const admin: User = {
  id: 1,
  username: 'admin',
  email: 'admin@supersport.fr',
  first_name: 'Alex',
  last_name: 'Admin',
  role: 'ADMIN',
  is_active: true,
  phone: null,
  birth_date: null,
  height_cm: null,
  fitness_goal: null,
  avatar_url: null,
  xp: 1200,
  level: 5,
  created_at: '2026-01-01T00:00:00Z',
};

describe('AuthService', () => {
  let service: AuthService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    localStorage.clear();
    TestBed.configureTestingModule({
      providers: [provideRouter([]), provideHttpClient(), provideHttpClientTesting()],
    });
    service = TestBed.inject(AuthService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    httpMock.verify();
    localStorage.clear();
  });

  it('logs in, stores the token and exposes the user role', () => {
    service.login('admin', 'admin').subscribe((response) => {
      expect(response.access_token).toBe('token-123');
    });

    const request = httpMock.expectOne('/api/auth/login');
    expect(request.request.method).toBe('POST');
    expect(request.request.body).toEqual({ username: 'admin', password: 'admin' });
    request.flush({ access_token: 'token-123', token_type: 'bearer', user: admin });

    expect(service.token()).toBe('token-123');
    expect(localStorage.getItem('supersport_token')).toBe('token-123');
    expect(service.isAuthenticated()).toBe(true);
    expect(service.isAdmin()).toBe(true);
    expect(service.isStaff()).toBe(true);
  });

  it('clears the session on logout', () => {
    service.token.set('token-123');
    service.user.set(admin);
    localStorage.setItem('supersport_token', 'token-123');

    service.logout();

    expect(service.token()).toBeNull();
    expect(service.user()).toBeNull();
    expect(service.isAuthenticated()).toBe(false);
    expect(localStorage.getItem('supersport_token')).toBeNull();
  });

  it('loads the current user via /auth/me', () => {
    service.loadMe().subscribe((user) => expect(user.username).toBe('admin'));
    const request = httpMock.expectOne('/api/auth/me');
    expect(request.request.method).toBe('GET');
    request.flush(admin);
    expect(service.user()?.username).toBe('admin');
  });
});

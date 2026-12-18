import { TestBed } from '@angular/core/testing';
import { provideRouter, Router } from '@angular/router';
import { of } from 'rxjs';
import { vi } from 'vitest';

import { User } from '../../core/models/api.models';
import { AuthService } from '../../core/auth/auth.service';
import { LoginPage } from './login.page';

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

describe('LoginPage', () => {
  let loginMock: ReturnType<typeof vi.fn>;

  beforeEach(async () => {
    loginMock = vi.fn(() => of({ access_token: 'token', token_type: 'bearer', user: admin }));
    await TestBed.configureTestingModule({
      imports: [LoginPage],
      providers: [provideRouter([]), { provide: AuthService, useValue: { login: loginMock } }],
    }).compileComponents();
  });

  it('fills demo credentials and validates the form', () => {
    const fixture = TestBed.createComponent(LoginPage);
    const component = fixture.componentInstance;

    expect(component.form.invalid).toBe(true);
    component.fillDemo('coach');
    expect(component.form.getRawValue()).toEqual({ username: 'coach', password: 'coach' });
    expect(component.form.valid).toBe(true);
  });

  it('logs in and navigates to the dashboard', () => {
    const fixture = TestBed.createComponent(LoginPage);
    const component = fixture.componentInstance;
    const router = TestBed.inject(Router);
    const navigateSpy = vi.spyOn(router, 'navigate').mockResolvedValue(true);

    component.fillDemo('admin');
    component.submit();

    expect(loginMock).toHaveBeenCalledWith('admin', 'admin');
    expect(navigateSpy).toHaveBeenCalledWith(['/app/dashboard']);
    expect(component.error()).toBeNull();
  });
});

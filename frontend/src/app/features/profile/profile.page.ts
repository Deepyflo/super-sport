import { Component, OnInit, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSnackBar } from '@angular/material/snack-bar';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage, formatDate } from '../../core/http-error';

@Component({
  selector: 'app-profile-page',
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
  ],
  templateUrl: './profile.page.html',
  styleUrl: './profile.page.css',
})
export class ProfilePage implements OnInit {
  readonly auth = inject(AuthService);
  private readonly fb = inject(NonNullableFormBuilder);
  private readonly snackBar = inject(MatSnackBar);

  readonly saving = signal(false);
  readonly savingPassword = signal(false);
  readonly formatDate = formatDate;

  readonly profileForm = this.fb.group({
    first_name: ['', Validators.maxLength(80)],
    last_name: ['', Validators.maxLength(80)],
    email: ['', [Validators.required, Validators.email]],
    phone: [''],
    birth_date: [''],
    height_cm: [null as number | null],
    fitness_goal: [''],
  });

  readonly passwordForm = this.fb.group({
    current_password: ['', Validators.required],
    new_password: ['', [Validators.required, Validators.minLength(6)]],
  });

  ngOnInit(): void {
    const user = this.auth.user();
    if (user) {
      this.profileForm.patchValue({
        first_name: user.first_name,
        last_name: user.last_name,
        email: user.email,
        phone: user.phone ?? '',
        birth_date: user.birth_date ?? '',
        height_cm: user.height_cm,
        fitness_goal: user.fitness_goal ?? '',
      });
    } else {
      this.auth.loadMe().subscribe((loaded) => {
        this.profileForm.patchValue({
          first_name: loaded.first_name,
          last_name: loaded.last_name,
          email: loaded.email,
          phone: loaded.phone ?? '',
          birth_date: loaded.birth_date ?? '',
          height_cm: loaded.height_cm,
          fitness_goal: loaded.fitness_goal ?? '',
        });
      });
    }
  }

  saveProfile(): void {
    if (this.profileForm.invalid) {
      this.profileForm.markAllAsTouched();
      return;
    }
    const value = this.profileForm.getRawValue();
    this.saving.set(true);
    this.auth
      .updateProfile({
        first_name: value.first_name,
        last_name: value.last_name,
        email: value.email,
        phone: value.phone || null,
        birth_date: value.birth_date || null,
        height_cm: value.height_cm ? Number(value.height_cm) : null,
        fitness_goal: value.fitness_goal || null,
      })
      .subscribe({
        next: () => {
          this.saving.set(false);
          this.snackBar.open('Profil mis à jour.', 'OK', { duration: 3000 });
        },
        error: (err) => {
          this.saving.set(false);
          this.snackBar.open(extractErrorMessage(err, 'Mise à jour impossible'), 'Fermer', { duration: 4500 });
        },
      });
  }

  changePassword(): void {
    if (this.passwordForm.invalid) {
      this.passwordForm.markAllAsTouched();
      return;
    }
    const value = this.passwordForm.getRawValue();
    this.savingPassword.set(true);
    this.auth.changePassword(value.current_password, value.new_password).subscribe({
      next: () => {
        this.savingPassword.set(false);
        this.passwordForm.reset();
        this.snackBar.open('Mot de passe modifié.', 'OK', { duration: 3000 });
      },
      error: (err) => {
        this.savingPassword.set(false);
        this.snackBar.open(extractErrorMessage(err, 'Modification impossible'), 'Fermer', { duration: 4500 });
      },
    });
  }
}

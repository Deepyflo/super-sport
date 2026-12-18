import { Component, OnInit, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatSlideToggleModule } from '@angular/material/slide-toggle';
import { MatSnackBar } from '@angular/material/snack-bar';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage, formatDate } from '../../core/http-error';
import { User, UserRole } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { UserAdminService } from './user-admin.service';

@Component({
  selector: 'app-users-page',
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
    MatSelectModule,
    MatSlideToggleModule,
    StateBlockComponent,
  ],
  templateUrl: './users.page.html',
  styleUrl: './users.page.css',
})
export class UsersPage implements OnInit {
  private readonly service = inject(UserAdminService);
  private readonly snackBar = inject(MatSnackBar);
  private readonly fb = inject(NonNullableFormBuilder);
  readonly auth = inject(AuthService);

  readonly users = signal<User[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly search = signal('');
  readonly roleFilter = signal<UserRole | ''>('');
  readonly showCreate = signal(false);
  readonly saving = signal(false);

  readonly formatDate = formatDate;
  readonly roles: UserRole[] = ['ADMIN', 'COACH', 'MEMBER'];

  readonly createForm = this.fb.group({
    username: ['', [Validators.required, Validators.minLength(3)]],
    email: ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required, Validators.minLength(6)]],
    first_name: [''],
    last_name: [''],
    role: ['MEMBER' as UserRole, Validators.required],
  });

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    this.service.list(this.roleFilter(), this.search()).subscribe({
      next: (users) => {
        this.users.set(users);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Impossible de charger les utilisateurs'));
        this.loading.set(false);
      },
    });
  }

  createUser(): void {
    if (this.createForm.invalid) {
      this.createForm.markAllAsTouched();
      return;
    }
    this.saving.set(true);
    this.service.create(this.createForm.getRawValue()).subscribe({
      next: (user) => {
        this.saving.set(false);
        this.snackBar.open(`Utilisateur « ${user.username} » créé.`, 'OK', { duration: 3000 });
        this.createForm.reset({ username: '', email: '', password: '', first_name: '', last_name: '', role: 'MEMBER' });
        this.showCreate.set(false);
        this.load();
      },
      error: (err) => {
        this.saving.set(false);
        this.snackBar.open(extractErrorMessage(err, 'Création impossible'), 'Fermer', { duration: 4500 });
      },
    });
  }

  changeRole(user: User, role: UserRole): void {
    this.service.update(user.id, { role }).subscribe({
      next: (updated) => {
        this.snackBar.open(`Rôle de ${updated.username} : ${updated.role}.`, 'OK', { duration: 3000 });
        this.load();
      },
      error: (err) => this.snackBar.open(extractErrorMessage(err), 'Fermer', { duration: 4500 }),
    });
  }

  toggleActive(user: User, active: boolean): void {
    this.service.setActive(user.id, active).subscribe({
      next: (updated) => {
        this.snackBar.open(
          updated.is_active ? `${updated.username} activé.` : `${updated.username} désactivé.`,
          'OK',
          { duration: 3000 },
        );
        this.load();
      },
      error: (err) => {
        this.snackBar.open(extractErrorMessage(err), 'Fermer', { duration: 4500 });
        this.load();
      },
    });
  }

  isSelf(user: User): boolean {
    return user.id === this.auth.user()?.id;
  }
}

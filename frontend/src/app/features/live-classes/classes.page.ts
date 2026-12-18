import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatSnackBar } from '@angular/material/snack-bar';
import { MatSlideToggleModule } from '@angular/material/slide-toggle';
import { MatDatepickerModule } from '@angular/material/datepicker';
import { ActivatedRoute } from '@angular/router';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage, formatDate } from '../../core/http-error';
import { Booking, ClassType, Gym, LiveClass } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { GymService } from '../gyms/gym.service';
import { LiveClassService } from './live-class.service';

@Component({
  selector: 'app-classes-page',
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
    MatSelectModule,
    MatSlideToggleModule,
    MatDatepickerModule,
    StateBlockComponent,
  ],
  templateUrl: './classes.page.html',
  styleUrl: './classes.page.css',
})
export class ClassesPage implements OnInit {
  private readonly service = inject(LiveClassService);
  private readonly gymsService = inject(GymService);
  private readonly snackBar = inject(MatSnackBar);
  private readonly route = inject(ActivatedRoute);
  private readonly fb = inject(NonNullableFormBuilder);
  readonly auth = inject(AuthService);

  readonly classes = signal<LiveClass[]>([]);
  readonly bookings = signal<Booking[]>([]);
  readonly gyms = signal<Gym[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly busyClassId = signal<number | null>(null);

  readonly typeFilter = signal<string>('');
  readonly modeFilter = signal<string>('all');
  readonly gymFilter = signal<number | null>(null);
  readonly cityFilter = signal('');
  readonly showCreateForm = signal(false);

  readonly cities = computed(() =>
    [...new Set(this.gyms().map((gym) => gym.city))].sort((a, b) => a.localeCompare(b, 'fr')),
  );
  readonly gymsForCity = computed(() =>
    this.cityFilter()
      ? this.gyms().filter((gym) => gym.city === this.cityFilter())
      : [],
  );

  readonly formatDate = formatDate;

  time(value: string): string {
    return new Intl.DateTimeFormat('fr-FR', { hour: '2-digit', minute: '2-digit' }).format(new Date(value));
  }

  readonly classTypes: { value: ClassType; label: string; icon: string }[] = [
    { value: 'HIIT', label: 'HIIT', icon: 'local_fire_department' },
    { value: 'YOGA', label: 'Yoga', icon: 'self_improvement' },
    { value: 'PILATES', label: 'Pilates', icon: 'accessibility_new' },
    { value: 'CARDIO', label: 'Cardio', icon: 'directions_run' },
    { value: 'STRENGTH', label: 'Musculation', icon: 'fitness_center' },
    { value: 'ABS_GLUTES', label: 'Abdos & fessiers', icon: 'sports_gymnastics' },
    { value: 'ZUMBA', label: 'Zumba', icon: 'music_note' },
    { value: 'CROSSFIT', label: 'CrossFit', icon: 'sports_martial_arts' },
  ];

  readonly createForm = this.fb.group({
    title: ['', [Validators.required, Validators.minLength(3)]],
    class_type: ['HIIT', Validators.required],
    is_online: [false],
    gym_id: [null as number | null],
    start_date: [null as Date | null, Validators.required],
    start_time: ['09:00', Validators.required],
    duration_min: [45, [Validators.required, Validators.min(15), Validators.max(180)]],
    capacity: [20, [Validators.required, Validators.min(1), Validators.max(200)]],
    room: [''],
    description: [''],
  });

  readonly upcomingBookings = computed(() =>
    this.bookings().filter((b) => b.status === 'CONFIRMED' && b.live_class && new Date(b.live_class.start_at) > new Date()),
  );
  readonly pastBookings = computed(() =>
    this.bookings().filter((b) => !this.upcomingBookings().includes(b)),
  );

  readonly groups = computed(() => {
    const map = new Map<string, LiveClass[]>();
    for (const item of this.classes()) {
      const date = new Date(item.start_at);
      const key = date.toDateString();
      const list = map.get(key) ?? [];
      list.push(item);
      map.set(key, list);
    }
    return Array.from(map.entries()).map(([key, items]) => ({
      key,
      label: new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).format(new Date(key)),
      items,
    }));
  });

  ngOnInit(): void {
    this.gymsService.list().subscribe({
      next: (gyms) => {
        this.gyms.set(gyms);
        const gymId = Number(this.route.snapshot.queryParamMap.get('gym_id'));
        const city = this.route.snapshot.queryParamMap.get('city') ?? '';
        if (gymId) {
          this.gymFilter.set(gymId);
          const selectedGym = gyms.find((gym) => gym.id === gymId);
          this.cityFilter.set(selectedGym?.city ?? city);
        } else if (city) {
          this.cityFilter.set(city);
        }
        this.loadClasses();
        this.loadBookings();
      },
      error: () => this.loadAll(),
    });
  }

  loadAll(): void {
    this.loadClasses();
    this.loadBookings();
  }

  loadClasses(): void {
    this.loading.set(true);
    this.error.set(null);
    const mode = this.modeFilter();
    this.service
      .list({
        class_type: this.typeFilter() || undefined,
        online: mode === 'all' ? null : mode === 'online',
        gym_id: this.gymFilter(),
      })
      .subscribe({
        next: (classes) => {
          let filtered = classes;
          if (this.cityFilter() && !this.gymFilter()) {
            const cityGymIds = new Set(
              this.gyms().filter((gym) => gym.city === this.cityFilter()).map((gym) => gym.id),
            );
            filtered = filtered.filter((item) => item.gym_id !== null && cityGymIds.has(item.gym_id));
          }
          this.classes.set(filtered);
          this.loading.set(false);
        },
        error: (err) => {
          this.error.set(extractErrorMessage(err, 'Impossible de charger le planning'));
          this.loading.set(false);
        },
      });
  }

  loadBookings(): void {
    this.service.myBookings().subscribe({
      next: (bookings) => this.bookings.set(bookings),
      error: () => this.bookings.set([]),
    });
  }

  applyFilters(): void {
    this.loadClasses();
  }

  selectGym(gymId: number | null): void {
    this.gymFilter.set(gymId);
    const selectedGym = this.gyms().find((gym) => gym.id === gymId);
    if (selectedGym) {
      this.cityFilter.set(selectedGym.city);
    }
    this.applyFilters();
  }

  typeLabel(type: string): string {
    return this.classTypes.find((item) => item.value === type)?.label ?? type;
  }

  typeIcon(type: string): string {
    return this.classTypes.find((item) => item.value === type)?.icon ?? 'sports';
  }

  book(item: LiveClass): void {
    this.busyClassId.set(item.id);
    this.service.book(item.id).subscribe({
      next: () => {
        this.busyClassId.set(null);
        this.snackBar.open(`Place réservée pour « ${item.title} » !`, 'OK', { duration: 3500 });
        this.loadAll();
      },
      error: (err) => {
        this.busyClassId.set(null);
        this.snackBar.open(extractErrorMessage(err, 'Réservation impossible'), 'Fermer', { duration: 5000 });
      },
    });
  }

  cancelBooking(booking: Booking, fromPlanning = false): void {
    this.busyClassId.set(booking.live_class_id);
    this.service.cancel(booking.id).subscribe({
      next: () => {
        this.busyClassId.set(null);
        this.snackBar.open('Réservation annulée.', 'OK', { duration: 3000 });
        if (fromPlanning) {
          this.loadClasses();
        }
        this.loadBookings();
      },
      error: (err) => {
        this.busyClassId.set(null);
        this.snackBar.open(extractErrorMessage(err, 'Annulation impossible'), 'Fermer', { duration: 5000 });
      },
    });
  }

  cancelForClass(item: LiveClass): void {
    this.service.myBookings().subscribe({
      next: (bookings) => {
        const found = bookings.find(
          (b) => b.live_class_id === item.id && b.status === 'CONFIRMED',
        );
        if (found) {
          this.cancelBooking(found, true);
        }
      },
    });
  }

  createClass(): void {
    if (this.createForm.invalid) {
      this.createForm.markAllAsTouched();
      return;
    }
    const value = this.createForm.getRawValue();
    if (!value.is_online && !value.gym_id) {
      this.snackBar.open('Choisissez une salle pour un cours en présentiel.', 'Fermer', { duration: 4000 });
      return;
    }
    this.service
      .create({
        title: value.title,
        class_type: value.class_type,
        gym_id: value.is_online ? null : value.gym_id,
        is_online: value.is_online,
        start_at: this.combineStartAt(value.start_date, value.start_time),
        duration_min: Number(value.duration_min),
        capacity: Number(value.capacity),
        room: value.room,
        description: value.description,
      })
      .subscribe({
        next: () => {
          this.snackBar.open('Cours créé et ajouté au planning.', 'OK', { duration: 3500 });
          this.createForm.reset({
            title: '',
            class_type: 'HIIT',
            is_online: false,
            gym_id: null,
            start_date: null,
            start_time: '09:00',
            duration_min: 45,
            capacity: 20,
            room: '',
            description: '',
          });
          this.showCreateForm.set(false);
          this.loadClasses();
        },
        error: (err) =>
          this.snackBar.open(extractErrorMessage(err, 'Création impossible'), 'Fermer', { duration: 5000 }),
      });
  }

  private combineStartAt(date: Date | null, time: string): string {
    if (!date) return '';
    const [hours, minutes] = time.split(':').map(Number);
    const start = new Date(date);
    start.setHours(hours || 0, minutes || 0, 0, 0);
    return start.toISOString();
  }
}

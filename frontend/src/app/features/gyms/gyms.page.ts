import {
  Component,
  ElementRef,
  Injector,
  OnInit,
  ViewChild,
  afterNextRender,
  inject,
  signal,
} from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSnackBar } from '@angular/material/snack-bar';
import { RouterLink } from '@angular/router';
import * as L from 'leaflet';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage } from '../../core/http-error';
import { Gym } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { GymService } from './gym.service';

@Component({
  selector: 'app-gyms-page',
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
    RouterLink,
    StateBlockComponent,
  ],
  templateUrl: './gyms.page.html',
  styleUrl: './gyms.page.css',
})
export class GymsPage implements OnInit {
  private readonly service = inject(GymService);
  private readonly injector = inject(Injector);
  private readonly fb = inject(NonNullableFormBuilder);
  private readonly snackBar = inject(MatSnackBar);

  @ViewChild('map') private mapElement?: ElementRef<HTMLDivElement>;

  readonly auth = inject(AuthService);
  readonly gyms = signal<Gym[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly selected = signal<Gym | null>(null);
  readonly showCreate = signal(false);
  readonly saving = signal(false);

  private map?: L.Map;
  private markers = new Map<number, L.Marker>();
  private positionMarker?: L.Marker;

  readonly createForm = this.fb.group({
    name: ['', [Validators.required, Validators.minLength(2), Validators.maxLength(120)]],
    description: ['', Validators.maxLength(5000)],
    address: ['', [Validators.required, Validators.maxLength(255)]],
    city: ['', [Validators.required, Validators.maxLength(120)]],
    postal_code: ['', Validators.maxLength(20)],
    latitude: ['', [Validators.required, Validators.min(-90), Validators.max(90)]],
    longitude: ['', [Validators.required, Validators.min(-180), Validators.max(180)]],
    weekday_hours: ['06:00 - 22:00'],
    saturday_hours: ['08:00 - 20:00'],
    sunday_hours: ['09:00 - 18:00'],
    equipment: ['', Validators.required],
    capacity: [100, [Validators.required, Validators.min(1)]],
    image_url: ['', Validators.maxLength(255)],
    phone: ['', Validators.maxLength(30)],
  });

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    this.service.list().subscribe({
      next: (gyms) => {
        this.gyms.set(gyms);
        if (gyms.length && !this.selected()) {
          this.selected.set(gyms[0]);
        }
        this.loading.set(false);
        // La carte est projetée par <app-state> seulement une fois le chargement terminé :
        // on attend le rendu effectif du conteneur avant d'initialiser Leaflet.
        afterNextRender(() => this.initMap(), { injector: this.injector });
      },
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Impossible de charger les salles'));
        this.loading.set(false);
      },
    });
  }

  private initMap(): void {
    const element = this.mapElement?.nativeElement;
    if (!element) {
      return;
    }
    if (this.map && this.map.getContainer() !== element) {
      this.map.remove();
      this.map = undefined;
      this.markers.clear();
      this.positionMarker = undefined;
    }
    if (!this.map) {
      const map = L.map(element, {
        center: [46.6, 2.5],
        zoom: 5,
        scrollWheelZoom: false,
        attributionControl: true,
      });
      this.map = map;
      L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; contributeurs OpenStreetMap',
      }).addTo(map);
      map.on('click', (event: L.LeafletMouseEvent) => {
        if (!this.auth.isAdmin() || !this.showCreate()) {
          return;
        }
        this.createForm.patchValue({
          latitude: event.latlng.lat.toFixed(6),
          longitude: event.latlng.lng.toFixed(6),
        });
        const position: L.LatLngExpression = [event.latlng.lat, event.latlng.lng];
        if (this.positionMarker) {
          this.positionMarker.setLatLng(position);
        } else {
          const icon = L.divIcon({
            className: 'ss-pin-wrapper',
            html: '<span class="ss-pin ss-pin--active"><span>+</span></span>',
            iconSize: [40, 48],
            iconAnchor: [20, 46],
          });
          this.positionMarker = L.marker(position, {
            icon,
            title: 'Position de la nouvelle salle',
          }).addTo(map);
        }
      });
    }
    this.map.invalidateSize();
    this.renderMarkers();
  }

  private renderMarkers(): void {
    if (!this.map) {
      return;
    }
    for (const gym of this.gyms()) {
      const icon = L.divIcon({
        className: 'ss-pin-wrapper',
        html: `<span class="ss-pin ${this.selected()?.id === gym.id ? 'ss-pin--active' : ''}"><span>${gym.capacity}</span></span>`,
        iconSize: [40, 48],
        iconAnchor: [20, 46],
        popupAnchor: [0, -44],
      });
      const existing = this.markers.get(gym.id);
      if (existing) {
        existing.setIcon(icon);
        continue;
      }
      const marker = L.marker([gym.latitude, gym.longitude], { icon, title: gym.name }).addTo(this.map);
      const content = document.createElement('div');
      content.className = 'ss-popup';
      const title = document.createElement('strong');
      title.textContent = gym.name;
      const address = document.createElement('div');
      address.textContent = `${gym.address}, ${gym.city}`;
      content.append(title, address);
      marker.bindPopup(content);
      marker.on('click', () => this.selected.set(gym));
      this.markers.set(gym.id, marker);
    }
  }

  selectGym(gym: Gym): void {
    this.selected.set(gym);
    this.renderMarkers();
    this.map?.flyTo([gym.latitude, gym.longitude], 12, { duration: 0.8 });
  }

  createGym(): void {
    if (this.createForm.invalid) {
      this.createForm.markAllAsTouched();
      this.snackBar.open(
        'Complétez les champs obligatoires et choisissez une position sur la carte.',
        'Fermer',
        { duration: 4500 },
      );
      return;
    }

    const {
      weekday_hours,
      saturday_hours,
      sunday_hours,
      equipment,
      latitude,
      longitude,
      ...details
    } = this.createForm.getRawValue();
    const payload = {
      ...details,
      latitude: Number(latitude),
      longitude: Number(longitude),
      opening_hours: {
        'lun-ven': weekday_hours,
        sam: saturday_hours,
        dim: sunday_hours,
      },
      equipment: equipment.split(',').map((item) => item.trim()).filter(Boolean),
    };

    if (payload.equipment.length === 0) {
      this.createForm.controls.equipment.setErrors({ required: true });
      this.snackBar.open('Indiquez au moins un équipement.', 'Fermer', { duration: 4500 });
      return;
    }

    this.saving.set(true);
    this.service.create(payload).subscribe({
      next: (gym) => {
        this.saving.set(false);
        this.snackBar.open(`Salle « ${gym.name} » créée.`, 'OK', { duration: 3000 });
        this.selected.set(gym);
        this.createForm.reset({
          name: '',
          description: '',
          address: '',
          city: '',
          postal_code: '',
          latitude: '',
          longitude: '',
          weekday_hours: '06:00 - 22:00',
          saturday_hours: '08:00 - 20:00',
          sunday_hours: '09:00 - 18:00',
          equipment: '',
          capacity: 100,
          image_url: '',
          phone: '',
        });
        this.showCreate.set(false);
        this.positionMarker?.remove();
        this.positionMarker = undefined;
        this.load();
      },
      error: (err) => {
        this.saving.set(false);
        this.snackBar.open(extractErrorMessage(err, 'Création de la salle impossible'), 'Fermer', {
          duration: 4500,
        });
      },
    });
  }
}

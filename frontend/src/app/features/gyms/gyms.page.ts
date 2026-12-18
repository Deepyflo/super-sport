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
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { RouterLink } from '@angular/router';
import * as L from 'leaflet';

import { extractErrorMessage } from '../../core/http-error';
import { Gym } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { GymService } from './gym.service';

@Component({
  selector: 'app-gyms-page',
  imports: [MatButtonModule, MatIconModule, RouterLink, StateBlockComponent],
  templateUrl: './gyms.page.html',
  styleUrl: './gyms.page.css',
})
export class GymsPage implements OnInit {
  private readonly service = inject(GymService);
  private readonly injector = inject(Injector);

  @ViewChild('map') private mapElement?: ElementRef<HTMLDivElement>;

  readonly gyms = signal<Gym[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly selected = signal<Gym | null>(null);

  private map?: L.Map;
  private markers = new Map<number, L.Marker>();

  ngOnInit(): void {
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
    if (!this.map) {
      this.map = L.map(element, {
        center: [46.6, 2.5],
        zoom: 5,
        scrollWheelZoom: false,
        attributionControl: true,
      });
      L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; contributeurs OpenStreetMap',
      }).addTo(this.map);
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
}

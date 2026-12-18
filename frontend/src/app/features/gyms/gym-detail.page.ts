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
import { ActivatedRoute, RouterLink } from '@angular/router';
import * as L from 'leaflet';

import { extractErrorMessage, formatDate } from '../../core/http-error';
import { GymDetail } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { GymService } from './gym.service';

@Component({
  selector: 'app-gym-detail-page',
  imports: [MatButtonModule, MatIconModule, RouterLink, StateBlockComponent],
  templateUrl: './gym-detail.page.html',
  styleUrl: './gym-detail.page.css',
})
export class GymDetailPage implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly service = inject(GymService);
  private readonly injector = inject(Injector);

  @ViewChild('miniMap') private mapElement?: ElementRef<HTMLDivElement>;

  readonly detail = signal<GymDetail | null>(null);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly formatDate = formatDate;

  readonly classLabels: Record<string, string> = {
    HIIT: 'HIIT',
    YOGA: 'Yoga',
    PILATES: 'Pilates',
    CARDIO: 'Cardio',
    STRENGTH: 'Musculation',
    ABS_GLUTES: 'Abdos & fessiers',
    ZUMBA: 'Zumba',
    CROSSFIT: 'CrossFit',
  };

  private map?: L.Map;

  ngOnInit(): void {
    const slug = this.route.snapshot.paramMap.get('slug') ?? '';
    this.load(slug);
  }

  load(slug: string): void {
    this.loading.set(true);
    this.error.set(null);
    this.service.get(slug).subscribe({
      next: (detail) => {
        this.detail.set(detail);
        this.loading.set(false);
        // Attendre le rendu du bloc @if (detail()) avant d'initialiser Leaflet.
        afterNextRender(() => this.initMap(), { injector: this.injector });
      },
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Salle introuvable'));
        this.loading.set(false);
      },
    });
  }

  private initMap(): void {
    const detail = this.detail();
    const element = this.mapElement?.nativeElement;
    if (!element || this.map || !detail) {
      return;
    }
    const gym = detail.gym;
    this.map = L.map(element, {
      center: [gym.latitude, gym.longitude],
      zoom: 14,
      scrollWheelZoom: false,
    });
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; contributeurs OpenStreetMap',
    }).addTo(this.map);
    const icon = L.divIcon({
      className: 'ss-pin-wrapper',
      html: '<span class="ss-pin ss-pin--active"><span>SS</span></span>',
      iconSize: [40, 48],
      iconAnchor: [20, 46],
    });
    L.marker([gym.latitude, gym.longitude], { icon, title: gym.name }).addTo(this.map);
    this.map.invalidateSize();
  }

  hours(): { day: string; hours: string }[] {
    const detail = this.detail();
    if (!detail) {
      return [];
    }
    return Object.entries(detail.gym.opening_hours).map(([day, value]) => ({ day, hours: value }));
  }
}

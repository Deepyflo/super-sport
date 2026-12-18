import { NgClass } from '@angular/common';
import { Component, OnInit, inject, signal } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatButtonToggleModule } from '@angular/material/button-toggle';
import { MatIconModule } from '@angular/material/icon';
import { RouterLink } from '@angular/router';

import { extractErrorMessage } from '../../core/http-error';
import { Program, ProgramLevel, SessionType } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import {
  LEVEL_CLASSES,
  LEVEL_LABELS,
  SESSION_ICONS,
  SESSION_LABELS,
} from './coaching.labels';
import { CoachingService } from './coaching.service';

@Component({
  selector: 'app-coaching-page',
  imports: [NgClass, MatButtonModule, MatButtonToggleModule, MatIconModule, RouterLink, StateBlockComponent],
  templateUrl: './coaching.page.html',
  styleUrl: './coaching.page.css',
})
export class CoachingPage implements OnInit {
  private readonly service = inject(CoachingService);

  readonly programs = signal<Program[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly level = signal<ProgramLevel | ''>('');
  readonly sessionType = signal<SessionType | ''>('');

  readonly levels: ProgramLevel[] = ['BEGINNER', 'INTERMEDIATE', 'ADVANCED'];
  readonly sessionTypes: SessionType[] = [
    'STRENGTH',
    'CARDIO',
    'YOGA',
    'PILATES',
    'GYMNASTICS',
    'BODYWEIGHT',
    'BIKE',
  ];
  readonly levelLabels = LEVEL_LABELS;
  readonly levelClasses = LEVEL_CLASSES;
  readonly sessionLabels = SESSION_LABELS;
  readonly sessionIcons = SESSION_ICONS;

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    this.service.list(this.level(), this.sessionType()).subscribe({
      next: (programs) => {
        this.programs.set(programs);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Impossible de charger les programmes'));
        this.loading.set(false);
      },
    });
  }

  setLevel(level: ProgramLevel | ''): void {
    this.level.set(level);
    this.load();
  }

  setSession(sessionType: SessionType | ''): void {
    this.sessionType.set(sessionType);
    this.load();
  }
}

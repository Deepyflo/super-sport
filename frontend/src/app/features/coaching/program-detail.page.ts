import { NgClass } from '@angular/common';
import { Component, OnInit, inject, signal } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { ActivatedRoute, RouterLink } from '@angular/router';

import { extractErrorMessage } from '../../core/http-error';
import { Program } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import {
  LEVEL_CLASSES,
  LEVEL_LABELS,
  SESSION_ICONS,
  SESSION_LABELS,
} from './coaching.labels';
import { CoachingService } from './coaching.service';
import { WorkoutPlayerComponent } from './workout-player.component';

@Component({
  selector: 'app-program-detail-page',
  imports: [NgClass, MatButtonModule, MatIconModule, RouterLink, StateBlockComponent, WorkoutPlayerComponent],
  templateUrl: './program-detail.page.html',
  styleUrl: './program-detail.page.css',
})
export class ProgramDetailPage implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly service = inject(CoachingService);

  readonly program = signal<Program | null>(null);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly levelLabels = LEVEL_LABELS;
  readonly levelClasses = LEVEL_CLASSES;
  readonly sessionLabels = SESSION_LABELS;
  readonly sessionIcons = SESSION_ICONS;

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.loading.set(true);
    this.service.get(id).subscribe({
      next: (program) => {
        this.program.set(program);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Impossible de charger ce programme'));
        this.loading.set(false);
      },
    });
  }
}

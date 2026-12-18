import { NgClass } from '@angular/common';
import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSnackBar } from '@angular/material/snack-bar';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage, formatDate } from '../../core/http-error';
import {
  Challenge,
  Difficulty,
  LeaderboardEntry,
  Participation,
} from '../../core/models/api.models';
import { MascotComponent } from '../../shared/components/mascot.component';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { ChallengeService } from './challenge.service';

@Component({
  selector: 'app-challenges-page',
  imports: [
    NgClass,
    FormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
    MascotComponent,
    StateBlockComponent,
  ],
  templateUrl: './challenges.page.html',
  styleUrl: './challenges.page.css',
})
export class ChallengesPage implements OnInit {
  private readonly service = inject(ChallengeService);
  private readonly snackBar = inject(MatSnackBar);
  readonly auth = inject(AuthService);

  readonly today = signal<Challenge | null>(null);
  readonly history = signal<Participation[]>([]);
  readonly leaderboard = signal<LeaderboardEntry[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly busy = signal(false);
  readonly progressInput = signal<number | null>(null);

  readonly formatDate = formatDate;
  readonly difficultyLabels: Record<Difficulty, string> = {
    EASY: 'Facile',
    MEDIUM: 'Moyen',
    HARD: 'Difficile',
  };
  readonly difficultyClasses: Record<Difficulty, string> = {
    EASY: 'badge--green',
    MEDIUM: 'badge--orange',
    HARD: 'badge--red',
  };

  readonly percent = computed(() => {
    const challenge = this.today();
    if (!challenge || !challenge.target_value) {
      return 0;
    }
    return Math.min(100, Math.round((challenge.progress_value / challenge.target_value) * 100));
  });

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    let pending = 3;
    const done = () => {
      pending -= 1;
      if (pending === 0) {
        this.loading.set(false);
      }
    };
    this.service.today().subscribe({
      next: (challenge) => {
        this.today.set(challenge);
        this.progressInput.set(challenge?.participation_status === 'IN_PROGRESS' ? challenge.progress_value : null);
        done();
      },
      error: (err) => { this.error.set(extractErrorMessage(err)); done(); },
    });
    this.service.history().subscribe({
      next: (items) => { this.history.set(items); done(); },
      error: () => done(),
    });
    this.service.leaderboard().subscribe({
      next: (entries) => { this.leaderboard.set(entries); done(); },
      error: () => done(),
    });
  }

  join(): void {
    const challenge = this.today();
    if (!challenge) {
      return;
    }
    this.busy.set(true);
    this.service.join(challenge.id).subscribe({
      next: (updated) => {
        this.busy.set(false);
        this.today.set(updated);
        this.progressInput.set(0);
        this.snackBar.open(`Défi « ${updated.title} » rejoint ! Super Fox vous encourage.`, 'OK', { duration: 3500 });
        this.reloadHistory();
      },
      error: (err) => {
        this.busy.set(false);
        this.snackBar.open(extractErrorMessage(err), 'Fermer', { duration: 4500 });
      },
    });
  }

  submitProgress(): void {
    const challenge = this.today();
    const value = Number(this.progressInput());
    if (!challenge) {
      return;
    }
    if (Number.isNaN(value) || value < 0) {
      this.snackBar.open('Entrez une valeur de progression valide.', 'Fermer', { duration: 3500 });
      return;
    }
    this.busy.set(true);
    this.service.progress(challenge.id, value).subscribe({
      next: (updated) => {
        this.busy.set(false);
        const completed = updated.participation_status === 'COMPLETED';
        this.today.set(updated);
        this.snackBar.open(
          completed
            ? `Défi validé ! +${challenge.xp_reward} XP et badge « ${challenge.badge} » remportés !`
            : 'Progression enregistrée. Continuez vos efforts !',
          'OK',
          { duration: 4000 },
        );
        this.reloadHistory();
        this.auth.loadMe().subscribe();
      },
      error: (err) => {
        this.busy.set(false);
        this.snackBar.open(extractErrorMessage(err), 'Fermer', { duration: 4500 });
      },
    });
  }

  private reloadHistory(): void {
    this.service.history().subscribe({ next: (items) => this.history.set(items) });
    this.service.leaderboard().subscribe({ next: (entries) => this.leaderboard.set(entries) });
  }
}

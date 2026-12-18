import { Component, OnDestroy, computed, input, signal } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

import { Exercise } from '../../core/models/api.models';

type PlayerPhase = 'idle' | 'exercise' | 'rest' | 'done';

@Component({
  selector: 'app-workout-player',
  imports: [MatButtonModule, MatIconModule],
  templateUrl: './workout-player.component.html',
  styleUrl: './workout-player.component.css',
})
export class WorkoutPlayerComponent implements OnDestroy {
  readonly exercises = input.required<Exercise[]>();

  readonly phase = signal<PlayerPhase>('idle');
  readonly index = signal(0);
  readonly setNumber = signal(0);
  readonly remaining = signal(0);
  readonly running = signal(false);

  private timerId: ReturnType<typeof setInterval> | null = null;

  readonly current = computed(() => this.exercises()[this.index()] ?? null);
  readonly totalSets = computed(() =>
    this.exercises().reduce((total, exercise) => total + exercise.sets, 0),
  );
  readonly completedSets = computed(() => {
    const phase = this.phase();
    if (phase === 'done') {
      return this.totalSets();
    }
    if (phase === 'idle') {
      return 0;
    }
    const before = this.exercises()
      .slice(0, this.index())
      .reduce((total, exercise) => total + exercise.sets, 0);
    return before + (phase === 'rest' ? this.setNumber() + 1 : this.setNumber());
  });
  readonly progressPercent = computed(() => {
    const total = this.totalSets();
    return total === 0 ? 0 : Math.round((this.completedSets() / total) * 100);
  });
  readonly nextLabel = computed(() => {
    const exercise = this.current();
    if (!exercise || this.phase() !== 'rest') {
      return '';
    }
    if (this.setNumber() + 1 < exercise.sets) {
      return `${exercise.name} — série ${this.setNumber() + 2}/${exercise.sets}`;
    }
    const next = this.exercises()[this.index() + 1];
    return next ? next.name : 'Dernière série terminée';
  });

  ngOnDestroy(): void {
    this.stopTimer();
  }

  start(): void {
    if (this.exercises().length === 0) {
      return;
    }
    this.index.set(0);
    this.setNumber.set(0);
    this.beginExercise();
  }

  reset(): void {
    this.stopTimer();
    this.phase.set('idle');
    this.index.set(0);
    this.setNumber.set(0);
    this.remaining.set(0);
  }

  togglePause(): void {
    const phase = this.phase();
    if (phase !== 'exercise' && phase !== 'rest') {
      return;
    }
    if (this.running()) {
      this.stopTimer();
    } else {
      this.startTimer();
    }
  }

  validateSet(): void {
    const exercise = this.current();
    if (this.phase() === 'exercise' && exercise && !exercise.duration_sec) {
      this.stopTimer();
      this.completeSet();
    }
  }

  skipRest(): void {
    if (this.phase() === 'rest') {
      this.finishRest();
    }
  }

  previousStep(): void {
    this.stopTimer();
    if (this.phase() === 'done') {
      const last = this.exercises().length - 1;
      if (last >= 0) {
        this.index.set(last);
        this.setNumber.set(0);
        this.beginExercise();
      }
      return;
    }
    if (this.setNumber() > 0) {
      this.setNumber.update((value) => value - 1);
    } else if (this.index() > 0) {
      this.index.update((value) => value - 1);
      this.setNumber.set(0);
    }
    this.beginExercise();
  }

  nextStep(): void {
    if (this.phase() === 'idle' || this.phase() === 'done') {
      return;
    }
    this.stopTimer();
    this.advanceExercise();
  }

  formatTime(seconds: number): string {
    const safe = Math.max(0, Math.floor(seconds));
    const minutes = Math.floor(safe / 60);
    const rest = safe % 60;
    return `${minutes.toString().padStart(2, '0')}:${rest.toString().padStart(2, '0')}`;
  }

  private beginExercise(): void {
    const exercise = this.current();
    if (!exercise) {
      this.finish();
      return;
    }
    this.phase.set('exercise');
    if ((exercise.duration_sec ?? 0) > 0) {
      this.remaining.set(exercise.duration_sec ?? 0);
      this.startTimer();
    } else {
      this.remaining.set(0);
      this.stopTimer();
    }
  }

  private completeSet(): void {
    const exercise = this.current();
    if (!exercise) {
      this.finish();
      return;
    }
    const isLastSet = this.setNumber() >= exercise.sets - 1;
    const isLastExercise = this.index() >= this.exercises().length - 1;
    if (isLastSet && isLastExercise) {
      this.finish();
      return;
    }
    if ((exercise.rest_sec ?? 0) > 0) {
      this.phase.set('rest');
      this.remaining.set(exercise.rest_sec);
      this.startTimer();
    } else {
      this.advanceAfterSet();
    }
  }

  private finishRest(): void {
    this.stopTimer();
    this.advanceAfterSet();
  }

  private advanceAfterSet(): void {
    const exercise = this.current();
    if (!exercise) {
      this.finish();
      return;
    }
    if (this.setNumber() < exercise.sets - 1) {
      this.setNumber.update((value) => value + 1);
      this.beginExercise();
    } else {
      this.advanceExercise();
    }
  }

  private advanceExercise(): void {
    if (this.index() + 1 < this.exercises().length) {
      this.index.update((value) => value + 1);
      this.setNumber.set(0);
      this.beginExercise();
    } else {
      this.finish();
    }
  }

  private finish(): void {
    this.stopTimer();
    this.phase.set('done');
  }

  private startTimer(): void {
    this.stopTimer();
    this.running.set(true);
    this.timerId = setInterval(() => this.tick(), 1000);
  }

  private stopTimer(): void {
    if (this.timerId !== null) {
      clearInterval(this.timerId);
      this.timerId = null;
    }
    this.running.set(false);
  }

  private tick(): void {
    const next = this.remaining() - 1;
    if (next <= 0) {
      this.remaining.set(0);
      if (this.phase() === 'exercise') {
        this.completeSet();
      } else if (this.phase() === 'rest') {
        this.finishRest();
      }
    } else {
      this.remaining.set(next);
    }
  }
}

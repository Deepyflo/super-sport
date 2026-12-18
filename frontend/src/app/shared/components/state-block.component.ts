import { Component, input, output } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

/** Affiche les états loading / error / empty, ou projette le contenu. */
@Component({
  selector: 'app-state',
  imports: [MatIconModule, MatButtonModule],
  template: `
    @if (loading()) {
      <div class="state" role="status" aria-live="polite">
        <mat-icon class="spin">progress_activity</mat-icon>
        <p>{{ loadingText() }}</p>
      </div>
    } @else if (error()) {
      <div class="state" role="alert">
        <mat-icon>error_outline</mat-icon>
        <p>{{ error() }}</p>
        <button mat-stroked-button type="button" (click)="retry.emit()">Réessayer</button>
      </div>
    } @else if (empty()) {
      <div class="state">
        <mat-icon>{{ emptyIcon() }}</mat-icon>
        <p>{{ emptyText() }}</p>
      </div>
    } @else {
      <ng-content />
    }
  `,
  styles: `
    .spin { animation: spin 1s linear infinite; }
    @keyframes spin { to { transform: rotate(360deg); } }
  `,
})
export class StateBlockComponent {
  readonly loading = input(false);
  readonly error = input<string | null>(null);
  readonly empty = input(false);
  readonly emptyText = input('Aucune donnée pour le moment.');
  readonly emptyIcon = input('inbox');
  readonly loadingText = input('Chargement…');
  readonly retry = output<void>();
}

import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';

import { KonamiGameComponent } from './features/easter-egg/konami-game.component';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, KonamiGameComponent],
  template: '<router-outlet /><app-konami-game />',
  styles: `
    :host {
      display: block;
      min-height: 100dvh;
    }
  `,
})
export class App {}

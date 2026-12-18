import { Component, input } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-logo',
  imports: [RouterLink],
  template: `
    <a class="logo" [routerLink]="link()" aria-label="Super SPORT — accueil">
      <svg viewBox="0 0 48 48" aria-hidden="true" class="logo__mark">
        <rect x="2" y="2" width="44" height="44" rx="14" fill="#ff6b00" />
        <path d="M13 32c4-2 6-5 6-10V15h6v7c0 5 2 8 6 10" fill="none" stroke="#0f172a" stroke-width="4" stroke-linecap="round" />
        <path d="M15 12h8M25 12h8" stroke="#0f172a" stroke-width="4" stroke-linecap="round" />
        <circle cx="38" cy="12" r="4" fill="#facc15" />
      </svg>
      @if (!compact()) {
        <span class="logo__text">SUPER <strong>SPORT</strong></span>
      }
    </a>
  `,
  styles: `
    .logo {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      text-decoration: none;
      color: inherit;
    }
    .logo:hover { text-decoration: none; }
    .logo__mark { width: 38px; height: 38px; flex: 0 0 auto; }
    .logo__text {
      font-weight: 800;
      letter-spacing: 0.06em;
      font-size: 1.05rem;
      white-space: nowrap;
    }
    .logo__text strong { color: var(--ss-orange); }
  `,
})
export class LogoComponent {
  readonly compact = input(false);
  readonly link = input('/');
}

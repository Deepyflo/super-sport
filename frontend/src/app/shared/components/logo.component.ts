import { Component, input } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-logo',
  imports: [RouterLink],
  template: `
    <a class="logo" [routerLink]="link()" aria-label="Super SPORT — accueil">
      <svg viewBox="0 0 200 200" aria-hidden="true" class="logo__mark">
        <defs>
          <linearGradient [attr.id]="gradientId" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#D90429" />
            <stop offset="1" stop-color="#A60321" />
          </linearGradient>
          <clipPath [attr.id]="clipId">
            <rect x="20" y="8" width="160" height="184" rx="34" />
          </clipPath>
        </defs>
        <g transform="translate(100 100) skewX(-8) translate(-100 -100)">
          <rect x="20" y="8" width="160" height="184" rx="34" [attr.fill]="'url(#' + gradientId + ')'" />
          <g [attr.clip-path]="'url(#' + clipId + ')'">
            <path d="M 200 8 L 200 150 L 96 200 L 20 200 L 20 180 Z" fill="#000000" opacity="0.13" />
          </g>
          <path d="M 120 24 L 64 104 L 95 104 L 80 176 L 140 88 L 108 88 Z" fill="#FFFFFF" />
          <g fill="#141414">
            <rect x="38" y="94" width="124" height="12" rx="6" />
            <rect x="30" y="78" width="16" height="44" rx="5" />
            <rect x="154" y="78" width="16" height="44" rx="5" />
            <rect x="46" y="84" width="12" height="32" rx="4" />
            <rect x="142" y="84" width="12" height="32" rx="4" />
          </g>
        </g>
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
    .logo__mark { width: 40px; height: 40px; flex: 0 0 auto; }
    .logo__text {
      font-family: var(--ss-font-display);
      font-weight: 700;
      letter-spacing: 0.04em;
      line-height: 1;
      font-size: 1.5rem;
      white-space: nowrap;
    }
    .logo__text strong { color: var(--ss-red); font-weight: 700; }
  `,
})
export class LogoComponent {
  private static nextId = 0;
  private readonly uid = ++LogoComponent.nextId;

  readonly gradientId = `ss-logo-red-${this.uid}`;
  readonly clipId = `ss-logo-clip-${this.uid}`;
  readonly compact = input(false);
  readonly link = input('/');
}

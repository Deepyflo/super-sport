import { Component, input } from '@angular/core';

/**
 * Mascotte officielle Super SPORT : "Super Fox", renard sportif en vectoriel.
 * 100 % SVG léger, aucun asset externe.
 */
@Component({
  selector: 'app-mascot',
  template: `
    <svg
      viewBox="0 0 140 140"
      role="img"
      [attr.aria-label]="label()"
      class="mascot"
      [style.width.px]="size()"
      [style.height.px]="size()"
    >
      <circle cx="70" cy="74" r="58" fill="#ffedd5" />
      <!-- Oreilles -->
      <path d="M32 54 38 14 66 40Z" fill="#ff6b00" />
      <path d="M108 54 102 14 74 40Z" fill="#ff6b00" />
      <path d="M38 44 40 24 54 38Z" fill="#0f172a" opacity=".75" />
      <path d="M102 44 100 24 86 38Z" fill="#0f172a" opacity=".75" />
      <!-- Tête -->
      <path d="M30 70c0-22 18-38 40-38s40 16 40 38c0 20-10 34-24 42l-16 10-16-10C40 104 30 90 30 70Z" fill="#ff6b00" />
      <!-- Joues -->
      <path d="M30 74c0 10 4 18 12 22 6-4 10-12 10-22-6-4-14-5-22 0Z" fill="#fff7ed" />
      <path d="M110 74c0 10-4 18-12 22-6-4-10-12-10-22 6-4 14-5 22 0Z" fill="#fff7ed" />
      <!-- Museau -->
      <path d="M52 86c0-10 8-16 18-16s18 6 18 16c0 12-8 20-18 24-10-4-18-12-18-24Z" fill="#fff7ed" />
      <!-- Bandeau sport -->
      <path d="M34 56c22-12 50-12 72 0l-2 10c-22-10-46-10-68 0Z" fill="#0f172a" />
      <path d="M104 60l18 6-4 10-16-8Z" fill="#facc15" />
      <!-- Yeux -->
      <ellipse cx="55" cy="76" rx="5" ry="6" fill="#0f172a" />
      <ellipse cx="85" cy="76" rx="5" ry="6" fill="#0f172a" />
      <circle cx="57" cy="74" r="1.8" fill="#fff" />
      <circle cx="87" cy="74" r="1.8" fill="#fff" />
      <!-- Nez & sourire -->
      <path d="M64 92c3-4 9-4 12 0-2 4-4 6-6 6s-4-2-6-6Z" fill="#0f172a" />
      <path d="M70 98c0 5-4 8-9 8M70 98c0 5 4 8 9 8" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round" />
      <!-- Étoile énergie -->
      <path d="M112 108l3 7 7 3-7 3-3 7-3-7-7-3 7-3Z" fill="#facc15" />
    </svg>
  `,
  styles: `
    :host { display: inline-block; line-height: 0; }
    .mascot { display: block; max-width: 100%; }
  `,
})
export class MascotComponent {
  readonly size = input(120);
  readonly label = input('Super Fox, la mascotte de Super SPORT');
}

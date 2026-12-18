import { TestBed } from '@angular/core/testing';

import { KonamiGameComponent } from './konami-game.component';

describe('KonamiGameComponent', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [KonamiGameComponent],
    }).compileComponents();
  });

  it('opens the mini-game only after the complete Konami code', () => {
    const fixture = TestBed.createComponent(KonamiGameComponent);
    fixture.detectChanges();

    for (const key of ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a']) {
      document.dispatchEvent(new KeyboardEvent('keydown', { key }));
    }
    fixture.detectChanges();
    expect(fixture.componentInstance.isOpen()).toBe(false);

    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter' }));
    fixture.detectChanges();
    expect(fixture.componentInstance.isOpen()).toBe(true);
    expect(fixture.nativeElement.querySelector('[role="dialog"]')).toBeTruthy();

    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowLeft' }));
    fixture.detectChanges();
    expect(fixture.componentInstance.score()).toBe(10);
    expect(fixture.componentInstance.player()).toEqual({ row: 7, column: 6 });

    fixture.destroy();
  });

  it('does not open when the sequence is interrupted', () => {
    const fixture = TestBed.createComponent(KonamiGameComponent);
    fixture.detectChanges();

    for (const key of ['ArrowUp', 'ArrowUp', 'x', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a', 'Enter']) {
      document.dispatchEvent(new KeyboardEvent('keydown', { key }));
    }

    expect(fixture.componentInstance.isOpen()).toBe(false);
    fixture.destroy();
  });
});

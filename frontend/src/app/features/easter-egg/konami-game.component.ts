import { Component, HostListener, computed, signal } from '@angular/core';

type Direction = 'up' | 'down' | 'left' | 'right';
type Tile = 'wall' | 'dot' | 'empty' | 'player' | 'ghost';

interface Position {
  row: number;
  column: number;
}

@Component({
  selector: 'app-konami-game',
  templateUrl: './konami-game.component.html',
  styleUrl: './konami-game.component.css',
})
export class KonamiGameComponent {
  private readonly code = [
    'arrowup',
    'arrowup',
    'arrowdown',
    'arrowdown',
    'arrowleft',
    'arrowright',
    'arrowleft',
    'arrowright',
    'b',
    'a',
    'enter',
  ];
  private readonly maze = [
    '###############',
    '#....#...#....#',
    '#.##.#.#.#.##.#',
    '#.............#',
    '#.##.###.###..#',
    '#.....#.#.....#',
    '###.#.....#.###',
    '#...#..P..#...#',
    '###.#.....#.###',
    '#.....#.#.....#',
    '#.##.###.###..#',
    '#....G........#',
    '###############',
  ];
  private readonly directions: Record<Direction, Position> = {
    up: { row: -1, column: 0 },
    down: { row: 1, column: 0 },
    left: { row: 0, column: -1 },
    right: { row: 0, column: 1 },
  };
  private readonly walls = new Set<number>();
  private readonly initialDots = new Set<number>();
  private codePosition = 0;
  private moves = 0;

  readonly isOpen = signal(false);
  readonly status = signal<'playing' | 'won' | 'lost'>('playing');
  readonly score = signal(0);
  readonly lives = signal(3);
  readonly player = signal<Position>({ row: 7, column: 7 });
  readonly ghost = signal<Position>({ row: 11, column: 5 });
  readonly dots = signal<ReadonlySet<number>>(new Set());
  readonly remainingDots = computed(() => this.dots().size);
  readonly cells = computed(() => {
    const cells: Tile[] = [];
    for (let row = 0; row < this.maze.length; row += 1) {
      for (let column = 0; column < this.maze[row].length; column += 1) {
        const index = this.index({ row, column });
        if (this.walls.has(index)) {
          cells.push('wall');
        } else if (this.samePosition(this.player(), { row, column })) {
          cells.push('player');
        } else if (this.samePosition(this.ghost(), { row, column })) {
          cells.push('ghost');
        } else {
          cells.push(this.dots().has(index) ? 'dot' : 'empty');
        }
      }
    }
    return cells;
  });

  constructor() {
    this.maze.forEach((line, row) => {
      [...line].forEach((tile, column) => {
        const position = { row, column };
        if (tile === '#') {
          this.walls.add(this.index(position));
        } else if (tile === '.') {
          this.initialDots.add(this.index(position));
        }
      });
    });
    this.resetGame();
  }

  @HostListener('document:keydown', ['$event'])
  onKeydown(event: KeyboardEvent): void {
    const key = event.key.toLowerCase();
    if (this.isOpen()) {
      if (key === 'escape') {
        this.closeGame();
      } else {
        const direction = this.directionForKey(key);
        if (direction) {
          event.preventDefault();
          this.movePlayer(direction);
        }
      }
      return;
    }

    if (key === this.code[this.codePosition]) {
      if (key.startsWith('arrow')) {
        event.preventDefault();
      }
      this.codePosition += 1;
      if (this.codePosition === this.code.length) {
        this.codePosition = 0;
        this.resetGame();
        this.isOpen.set(true);
      }
    } else {
      this.codePosition = key === this.code[0] ? 1 : 0;
    }
  }

  move(direction: Direction): void {
    this.movePlayer(direction);
  }

  closeGame(): void {
    this.isOpen.set(false);
    this.codePosition = 0;
  }

  restart(): void {
    this.resetGame();
  }

  private directionForKey(key: string): Direction | undefined {
    switch (key) {
      case 'arrowup':
      case 'w':
      case 'z':
        return 'up';
      case 'arrowdown':
      case 's':
        return 'down';
      case 'arrowleft':
      case 'a':
      case 'q':
        return 'left';
      case 'arrowright':
      case 'd':
        return 'right';
      default:
        return undefined;
    }
  }

  private movePlayer(direction: Direction): void {
    if (this.status() !== 'playing') {
      return;
    }
    const current = this.player();
    const delta = this.directions[direction];
    const next = { row: current.row + delta.row, column: current.column + delta.column };
    if (this.walls.has(this.index(next))) {
      return;
    }

    this.player.set(next);
    if (this.samePosition(next, this.ghost())) {
      this.loseLife();
      return;
    }
    this.collectDot(next);
    if (this.status() !== 'playing') {
      return;
    }

    this.moves += 1;
    if (this.moves % 2 === 0) {
      this.moveGhost();
    }
    if (this.samePosition(this.player(), this.ghost())) {
      this.loseLife();
    }
  }

  private moveGhost(): void {
    const start = this.ghost();
    const target = this.player();
    const queue: Array<{ position: Position; firstStep: Position }> = [];
    const visited = new Set([this.index(start)]);

    for (const delta of Object.values(this.directions)) {
      const neighbor = { row: start.row + delta.row, column: start.column + delta.column };
      if (!this.walls.has(this.index(neighbor))) {
        queue.push({ position: neighbor, firstStep: neighbor });
        visited.add(this.index(neighbor));
      }
    }

    while (queue.length) {
      const current = queue.shift()!;
      if (this.samePosition(current.position, target)) {
        this.ghost.set(current.firstStep);
        return;
      }
      for (const delta of Object.values(this.directions)) {
        const next = {
          row: current.position.row + delta.row,
          column: current.position.column + delta.column,
        };
        const index = this.index(next);
        if (!this.walls.has(index) && !visited.has(index)) {
          visited.add(index);
          queue.push({ position: next, firstStep: current.firstStep });
        }
      }
    }
  }

  private collectDot(position: Position): void {
    const index = this.index(position);
    if (!this.dots().has(index)) {
      return;
    }
    const remaining = new Set(this.dots());
    remaining.delete(index);
    this.dots.set(remaining);
    this.score.update((score) => score + 10);
    if (remaining.size === 0) {
      this.status.set('won');
    }
  }

  private loseLife(): void {
    const lives = this.lives() - 1;
    this.lives.set(lives);
    if (lives === 0) {
      this.status.set('lost');
      return;
    }
    this.player.set({ row: 7, column: 7 });
    this.ghost.set({ row: 11, column: 5 });
  }

  private resetGame(): void {
    this.player.set({ row: 7, column: 7 });
    this.ghost.set({ row: 11, column: 5 });
    this.dots.set(new Set(this.initialDots));
    this.score.set(0);
    this.lives.set(3);
    this.status.set('playing');
    this.moves = 0;
  }

  private index(position: Position): number {
    return position.row * this.maze[0].length + position.column;
  }

  private samePosition(first: Position, second: Position): boolean {
    return first.row === second.row && first.column === second.column;
  }
}

import {
  Component,
  DestroyRef,
  ElementRef,
  OnInit,
  ViewChild,
  computed,
  inject,
  signal,
} from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSnackBar } from '@angular/material/snack-bar';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage } from '../../core/http-error';
import { ChatMessage, Contact, UserRole } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { MessagingEvent, MessagingService } from './messaging.service';

@Component({
  selector: 'app-messaging-page',
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
    StateBlockComponent,
  ],
  templateUrl: './messaging.page.html',
  styleUrl: './messaging.page.css',
})
export class MessagingPage implements OnInit {
  readonly service = inject(MessagingService);
  readonly auth = inject(AuthService);
  private readonly snackBar = inject(MatSnackBar);
  private readonly fb = inject(NonNullableFormBuilder);
  private readonly destroyRef = inject(DestroyRef);

  @ViewChild('messageList') private messageList?: ElementRef<HTMLDivElement>;

  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly selectedId = signal<number | null>(null);
  readonly messages = signal<ChatMessage[]>([]);
  readonly messagesLoading = signal(false);
  readonly messagesError = signal<string | null>(null);
  readonly sending = signal(false);
  readonly search = signal('');

  readonly contacts = this.service.contacts;
  readonly selected = computed(() => {
    const id = this.selectedId();
    return id === null ? null : (this.contacts().find((contact) => contact.id === id) ?? null);
  });
  readonly filteredContacts = computed(() => {
    const term = this.search().trim().toLowerCase();
    const contacts = this.contacts();
    if (!term) {
      return contacts;
    }
    return contacts.filter(
      (contact) =>
        contact.full_name.toLowerCase().includes(term) ||
        contact.username.toLowerCase().includes(term),
    );
  });

  readonly roleLabels: Record<UserRole, string> = {
    ADMIN: 'Administrateur',
    COACH: 'Coach',
    MEMBER: 'Membre',
  };

  readonly messageForm = this.fb.group({
    body: ['', [Validators.required, Validators.maxLength(2000)]],
  });

  ngOnInit(): void {
    this.service.connect();
    this.service.events$
      .pipe(takeUntilDestroyed(this.destroyRef))
      .subscribe((event) => this.onEvent(event));
    this.loadContacts();
    this.destroyRef.onDestroy(() => this.service.setActivePeer(null));
  }

  loadContacts(): void {
    this.loading.set(true);
    this.error.set(null);
    this.service.loadContacts().subscribe({
      next: () => this.loading.set(false),
      error: (err) => {
        this.error.set(extractErrorMessage(err, 'Impossible de charger les membres'));
        this.loading.set(false);
      },
    });
  }

  selectContact(contact: Contact): void {
    if (this.selectedId() === contact.id) {
      return;
    }
    this.selectedId.set(contact.id);
    this.service.setActivePeer(contact.id);
    this.messages.set([]);
    this.messagesError.set(null);
    this.loadMessages(contact.id);
    this.service.markRead(contact.id).subscribe({ error: () => undefined });
  }

  reloadMessages(): void {
    const peerId = this.selectedId();
    if (peerId !== null) {
      this.loadMessages(peerId);
    }
  }

  closeConversation(): void {
    this.selectedId.set(null);
    this.service.setActivePeer(null);
    this.messages.set([]);
    this.messagesError.set(null);
  }

  onSearch(event: Event): void {
    this.search.set((event.target as HTMLInputElement).value);
  }

  send(): void {
    const contact = this.selected();
    const body = this.messageForm.controls.body.value.trim();
    if (!contact) {
      return;
    }
    if (!body) {
      this.messageForm.markAllAsTouched();
      return;
    }
    this.sending.set(true);
    this.service.sendMessage(contact.id, body).subscribe({
      next: () => {
        this.sending.set(false);
        this.messageForm.reset({ body: '' });
      },
      error: (err) => {
        this.sending.set(false);
        this.snackBar.open(extractErrorMessage(err, 'Envoi impossible'), 'Fermer', {
          duration: 4000,
        });
      },
    });
  }

  isMine(message: ChatMessage): boolean {
    return message.sender_id === this.auth.user()?.id;
  }

  initials(contact: Contact): string {
    const parts = contact.full_name.trim().split(/\s+/).filter(Boolean);
    if (parts.length >= 2) {
      return `${parts[0].charAt(0)}${parts[1].charAt(0)}`.toUpperCase();
    }
    const source = contact.full_name || contact.username;
    return source.slice(0, 2).toUpperCase();
  }

  formatShortTime(value: string | null): string {
    if (!value) {
      return '';
    }
    const date = new Date(value);
    if (Number.isNaN(date.getTime())) {
      return '';
    }
    const now = new Date();
    const sameDay =
      date.getFullYear() === now.getFullYear() &&
      date.getMonth() === now.getMonth() &&
      date.getDate() === now.getDate();
    const options: Intl.DateTimeFormatOptions = sameDay
      ? { hour: '2-digit', minute: '2-digit' }
      : { day: '2-digit', month: 'short' };
    return new Intl.DateTimeFormat('fr-FR', options).format(date);
  }

  formatMessageTime(value: string): string {
    const date = new Date(value);
    if (Number.isNaN(date.getTime())) {
      return '';
    }
    return new Intl.DateTimeFormat('fr-FR', {
      day: '2-digit',
      month: 'short',
      hour: '2-digit',
      minute: '2-digit',
    }).format(date);
  }

  private loadMessages(peerId: number): void {
    this.messagesLoading.set(true);
    this.messagesError.set(null);
    this.service.loadMessages(peerId).subscribe({
      next: (messages) => {
        if (this.selectedId() !== peerId) {
          return;
        }
        this.messages.set(messages);
        this.messagesLoading.set(false);
        this.scrollToBottom();
      },
      error: (err) => {
        if (this.selectedId() !== peerId) {
          return;
        }
        this.messagesError.set(extractErrorMessage(err, 'Impossible de charger la conversation'));
        this.messagesLoading.set(false);
      },
    });
  }

  private onEvent(event: MessagingEvent): void {
    if (event.type === 'connection.changed') {
      if (event.connected) {
        this.loadContacts();
        const peerId = this.selectedId();
        if (peerId !== null) {
          this.loadMessages(peerId);
          this.service.markRead(peerId).subscribe({ error: () => undefined });
        }
      }
      return;
    }

    const myId = this.auth.user()?.id;
    if (event.type === 'message.created') {
      const message = event.message;
      const peerId = this.selectedId();
      if (peerId !== message.sender_id && peerId !== message.recipient_id) {
        return;
      }
      this.messages.update((items) =>
        items.some((item) => item.id === message.id) ? items : [...items, message],
      );
      this.scrollToBottom();
      if (myId && message.recipient_id === myId && message.sender_id === peerId) {
        this.service.markRead(message.sender_id).subscribe({ error: () => undefined });
      }
      return;
    }

    if (event.type === 'messages.read' && myId && event.reader_id === this.selectedId()) {
      this.messages.update((items) =>
        items.map((item) =>
          item.sender_id === myId && item.recipient_id === event.reader_id && !item.read_at
            ? { ...item, read_at: event.read_at }
            : item,
        ),
      );
    }
  }

  private scrollToBottom(): void {
    setTimeout(() => {
      const element = this.messageList?.nativeElement;
      if (element) {
        element.scrollTop = element.scrollHeight;
      }
    }, 0);
  }
}

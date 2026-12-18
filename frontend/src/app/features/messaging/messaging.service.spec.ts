import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { provideRouter } from '@angular/router';
import { vi } from 'vitest';

import { AuthService } from '../../core/auth/auth.service';
import { ChatMessage, Contact, User } from '../../core/models/api.models';
import { MessagingEvent, MessagingService } from './messaging.service';

const member: User = {
  id: 3,
  username: 'member',
  email: 'member@supersport.fr',
  first_name: 'Lucas',
  last_name: 'Bernard',
  role: 'MEMBER',
  is_active: true,
  phone: null,
  birth_date: null,
  height_cm: null,
  fitness_goal: null,
  avatar_url: null,
  xp: 340,
  level: 2,
  created_at: '2026-01-01T00:00:00Z',
};

const contact: Contact = {
  id: 6,
  username: 'ines',
  full_name: 'Inès Roux',
  role: 'MEMBER',
  avatar_url: null,
  level: 4,
  is_online: false,
  unread_count: 2,
  last_message: 'Tu viens au cours ?',
  last_message_at: '2026-01-01T10:00:00Z',
  last_message_from_me: false,
};

const message: ChatMessage = {
  id: 12,
  sender_id: 3,
  recipient_id: 6,
  body: 'Oui, à tout à l’heure !',
  created_at: '2026-01-01T10:02:00Z',
  read_at: null,
  sender_name: 'Lucas Bernard',
  sender_username: 'member',
  sender_role: 'MEMBER',
  recipient_name: 'Inès Roux',
};

class FakeWebSocket {
  static readonly CONNECTING = 0;
  static readonly OPEN = 1;
  static readonly CLOSED = 3;

  static instances: FakeWebSocket[] = [];

  readyState = FakeWebSocket.CONNECTING;
  onopen: ((event: Event) => void) | null = null;
  onmessage: ((event: MessageEvent) => void) | null = null;
  onclose: ((event: CloseEvent) => void) | null = null;
  onerror: ((event: Event) => void) | null = null;
  readonly send = vi.fn();
  readonly close = vi.fn(() => {
    this.readyState = FakeWebSocket.CLOSED;
    this.onclose?.({ code: 1006 } as CloseEvent);
  });

  constructor(readonly url: string) {
    FakeWebSocket.instances.push(this);
  }

  open(): void {
    this.readyState = FakeWebSocket.OPEN;
    this.onopen?.({} as Event);
  }
}

describe('MessagingService', () => {
  let service: MessagingService;
  let auth: AuthService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    localStorage.clear();
    FakeWebSocket.instances = [];
    TestBed.configureTestingModule({
      providers: [provideRouter([]), provideHttpClient(), provideHttpClientTesting()],
    });
    auth = TestBed.inject(AuthService);
    auth.token.set('token-123');
    auth.user.set(member);
    service = TestBed.inject(MessagingService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    service.disconnect();
    httpMock.verify();
    vi.useRealTimers();
    vi.unstubAllGlobals();
    localStorage.clear();
  });

  it('loads contacts and computes the unread total', () => {
    service.loadContacts().subscribe((contacts) => {
      expect(contacts).toEqual([contact]);
    });

    const request = httpMock.expectOne('/api/messaging/contacts');
    expect(request.request.method).toBe('GET');
    request.flush([contact]);

    expect(service.contacts()).toEqual([contact]);
    expect(service.unreadTotal()).toBe(2);
  });

  it('marks a conversation as read and resets unread counters', () => {
    service.contacts.set([contact]);
    service.unreadTotal.set(2);

    service.markRead(6).subscribe((receipt) => {
      expect(receipt.updated).toBe(2);
    });

    const request = httpMock.expectOne('/api/messaging/conversations/6/read');
    expect(request.request.method).toBe('POST');
    request.flush({
      updated: 2,
      read_at: '2026-01-01T10:05:00Z',
      reader_id: 3,
      peer_id: 6,
    });

    expect(service.contacts()[0].unread_count).toBe(0);
    expect(service.unreadTotal()).toBe(0);
  });

  it('sends a message and updates the contact preview', () => {
    service.contacts.set([contact]);
    service.unreadTotal.set(2);
    const events: MessagingEvent[] = [];
    service.events$.subscribe((event) => events.push(event));

    service.sendMessage(6, 'Oui, à tout à l’heure !').subscribe();

    const request = httpMock.expectOne('/api/messaging/messages');
    expect(request.request.method).toBe('POST');
    expect(request.request.body).toEqual({ recipient_id: 6, body: 'Oui, à tout à l’heure !' });
    request.flush(message);

    expect(service.contacts()[0].last_message).toBe('Oui, à tout à l’heure !');
    expect(service.contacts()[0].last_message_from_me).toBe(true);
    expect(service.unreadTotal()).toBe(2);
    expect(events).toEqual([{ type: 'message.created', message }]);
  });

  it('moves a conversation to the top when a new message arrives', () => {
    const otherContact: Contact = {
      ...contact,
      id: 7,
      username: 'marc',
      full_name: 'Marc Duval',
      last_message: 'À demain',
      last_message_at: '2026-01-01T10:01:00Z',
    };
    const recentMessage: ChatMessage = {
      ...message,
      id: 13,
      recipient_id: otherContact.id,
      recipient_name: otherContact.full_name,
      created_at: '2026-01-01T10:03:00Z',
    };
    service.contacts.set([contact, otherContact]);

    service.sendMessage(otherContact.id, recentMessage.body).subscribe();
    httpMock.expectOne('/api/messaging/messages').flush(recentMessage);

    expect(service.contacts().map((item) => item.id)).toEqual([otherContact.id, contact.id]);
  });

  it('keeps the WebSocket alive with heartbeats and closes it after missed pongs', () => {
    vi.stubGlobal('WebSocket', FakeWebSocket);
    vi.useFakeTimers();

    service.connect();
    const socket = FakeWebSocket.instances[0];
    socket.open();
    expect(service.connectionState()).toBe('connected');

    vi.advanceTimersByTime(20_000);
    expect(socket.send).toHaveBeenCalledWith('ping');

    socket.onmessage?.({ data: JSON.stringify({ type: 'pong' }) } as MessageEvent);
    vi.advanceTimersByTime(40_000);
    expect(socket.close).not.toHaveBeenCalled();

    vi.advanceTimersByTime(20_000);
    expect(socket.close).toHaveBeenCalledOnce();
    expect(service.connectionState()).toBe('reconnecting');
  });
});

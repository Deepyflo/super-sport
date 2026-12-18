import { HttpClient } from '@angular/common/http';
import { Injectable, inject, signal } from '@angular/core';
import { Observable, Subject, tap } from 'rxjs';

import { AuthService } from '../../core/auth/auth.service';
import { ChatMessage, Contact, ReadReceipt } from '../../core/models/api.models';

export type MessagingEvent =
  | { type: 'message.created'; message: ChatMessage }
  | { type: 'presence.changed'; user_id: number; is_online: boolean }
  | { type: 'connection.changed'; connected: boolean }
  | ({ type: 'messages.read' } & ReadReceipt);

interface ServerEvent {
  type: string;
  message?: ChatMessage;
  user_id?: number;
  is_online?: boolean;
  updated?: number;
  read_at?: string;
  reader_id?: number;
  peer_id?: number;
}

@Injectable({ providedIn: 'root' })
export class MessagingService {
  private readonly http = inject(HttpClient);
  private readonly auth = inject(AuthService);

  private socket?: WebSocket;
  private reconnectTimer?: ReturnType<typeof setTimeout>;
  private heartbeatTimer?: ReturnType<typeof setInterval>;
  private lastPongAt = 0;
  private manualClose = false;
  private hasConnected = false;
  private readonly seenMessageIds = new Set<number>();
  private readonly eventsSubject = new Subject<MessagingEvent>();

  readonly events$ = this.eventsSubject.asObservable();
  readonly contacts = signal<Contact[]>([]);
  readonly connected = signal(false);
  readonly connectionState = signal<
    'connecting' | 'connected' | 'reconnecting' | 'disconnected'
  >('connecting');
  readonly unreadTotal = signal(0);
  readonly activePeerId = signal<number | null>(null);

  connect(): void {
    const token = this.auth.token();
    if (!token) {
      this.connectionState.set('disconnected');
      return;
    }
    if (
      this.socket &&
      (this.socket.readyState === WebSocket.OPEN || this.socket.readyState === WebSocket.CONNECTING)
    ) {
      return;
    }
    this.manualClose = false;
    this.connectionState.set(this.hasConnected ? 'reconnecting' : 'connecting');
    const scheme = window.location.protocol === 'https:' ? 'wss' : 'ws';
    const url = `${scheme}://${window.location.host}/api/messaging/ws?token=${encodeURIComponent(token)}`;
    const socket = new WebSocket(url);
    this.socket = socket;

    socket.onopen = () => {
      if (this.socket === socket) {
        this.connected.set(true);
        this.hasConnected = true;
        this.connectionState.set('connected');
        this.eventsSubject.next({ type: 'connection.changed', connected: true });
        this.startHeartbeat(socket);
      }
    };
    socket.onmessage = (event) => {
      try {
        const serverEvent = JSON.parse(event.data) as ServerEvent;
        if (serverEvent.type === 'pong') {
          this.lastPongAt = Date.now();
          return;
        }
        this.handleServerEvent(serverEvent);
      } catch {
        // Message WebSocket non JSON ignoré.
      }
    };
    socket.onclose = (event) => {
      if (this.socket !== socket) {
        return;
      }
      this.stopHeartbeat();
      this.connected.set(false);
      const shouldReconnect = !this.manualClose && event.code !== 4401 && !!this.auth.token();
      this.connectionState.set(shouldReconnect ? 'reconnecting' : 'disconnected');
      this.eventsSubject.next({ type: 'connection.changed', connected: false });
      this.socket = undefined;
      if (shouldReconnect) {
        this.reconnectTimer = setTimeout(() => this.connect(), 3000);
      }
    };
    socket.onerror = () => socket.close();
  }

  disconnect(): void {
    this.manualClose = true;
    this.stopHeartbeat();
    if (this.reconnectTimer) {
      clearTimeout(this.reconnectTimer);
      this.reconnectTimer = undefined;
    }
    this.socket?.close();
    this.socket = undefined;
    this.connected.set(false);
    this.connectionState.set('disconnected');
    this.contacts.set([]);
    this.unreadTotal.set(0);
    this.activePeerId.set(null);
    this.seenMessageIds.clear();
  }

  setActivePeer(peerId: number | null): void {
    this.activePeerId.set(peerId);
  }

  loadContacts(): Observable<Contact[]> {
    return this.http.get<Contact[]>('/api/messaging/contacts').pipe(
      tap((contacts) => {
        this.contacts.set(contacts);
        this.unreadTotal.set(contacts.reduce((total, contact) => total + contact.unread_count, 0));
      }),
    );
  }

  loadMessages(peerId: number, limit = 100): Observable<ChatMessage[]> {
    return this.http
      .get<ChatMessage[]>(`/api/messaging/conversations/${peerId}/messages`, {
        params: { limit },
      })
      .pipe(
        tap((messages) => {
          for (const message of messages) {
            this.seenMessageIds.add(message.id);
          }
        }),
      );
  }

  sendMessage(recipientId: number, body: string): Observable<ChatMessage> {
    return this.http
      .post<ChatMessage>('/api/messaging/messages', { recipient_id: recipientId, body })
      .pipe(tap((message) => this.ingestMessage(message)));
  }

  markRead(peerId: number): Observable<ReadReceipt> {
    return this.http
      .post<ReadReceipt>(`/api/messaging/conversations/${peerId}/read`, {})
      .pipe(
        tap((receipt) => {
          this.contacts.update((contacts) =>
            contacts.map((contact) =>
              contact.id === peerId ? { ...contact, unread_count: 0 } : contact,
            ),
          );
          this.recomputeUnread();
          this.eventsSubject.next({ type: 'messages.read', ...receipt });
        }),
      );
  }

  private handleServerEvent(event: ServerEvent): void {
    if (event.type === 'message.created' && event.message) {
      this.ingestMessage(event.message);
      return;
    }
    const userId = event.user_id;
    const isOnline = event.is_online;
    if (event.type === 'presence.changed' && userId !== undefined && isOnline !== undefined) {
      this.contacts.update((contacts) =>
        contacts.map((contact) =>
          contact.id === userId ? { ...contact, is_online: isOnline } : contact,
        ),
      );
      this.eventsSubject.next({
        type: 'presence.changed',
        user_id: userId,
        is_online: isOnline,
      });
      return;
    }
    if (
      event.type === 'messages.read' &&
      event.updated !== undefined &&
      event.read_at &&
      event.reader_id !== undefined &&
      event.peer_id !== undefined
    ) {
      this.eventsSubject.next({
        type: 'messages.read',
        updated: event.updated,
        read_at: event.read_at,
        reader_id: event.reader_id,
        peer_id: event.peer_id,
      });
    }
  }

  private startHeartbeat(socket: WebSocket): void {
    this.stopHeartbeat();
    this.lastPongAt = Date.now();
    this.heartbeatTimer = setInterval(() => {
      if (socket.readyState !== WebSocket.OPEN) {
        return;
      }
      if (Date.now() - this.lastPongAt > 45_000) {
        socket.close();
        return;
      }
      socket.send('ping');
    }, 20_000);
  }

  private stopHeartbeat(): void {
    if (this.heartbeatTimer) {
      clearInterval(this.heartbeatTimer);
      this.heartbeatTimer = undefined;
    }
  }

  private ingestMessage(message: ChatMessage): void {
    if (this.seenMessageIds.has(message.id)) {
      return;
    }
    this.seenMessageIds.add(message.id);

    const myId = this.auth.user()?.id;
    if (myId !== undefined) {
      const peerId = message.sender_id === myId ? message.recipient_id : message.sender_id;
      const isIncoming = message.recipient_id === myId;
      const shouldIncrement = isIncoming && message.sender_id !== this.activePeerId();

      this.contacts.update((contacts) =>
        contacts
          .map((contact) =>
            contact.id === peerId
              ? {
                  ...contact,
                  last_message: message.body,
                  last_message_at: message.created_at,
                  last_message_from_me: message.sender_id === myId,
                  unread_count: shouldIncrement ? contact.unread_count + 1 : contact.unread_count,
                }
              : contact,
          )
          .sort((first, second) => {
            const firstTime = first.last_message_at ? Date.parse(first.last_message_at) : 0;
            const secondTime = second.last_message_at ? Date.parse(second.last_message_at) : 0;
            return secondTime - firstTime || first.full_name.localeCompare(second.full_name);
          }),
      );
      if (shouldIncrement) {
        this.unreadTotal.update((value) => value + 1);
      }
    }

    this.eventsSubject.next({ type: 'message.created', message });
  }

  private recomputeUnread(): void {
    this.unreadTotal.set(
      this.contacts().reduce((total, contact) => total + contact.unread_count, 0),
    );
  }
}

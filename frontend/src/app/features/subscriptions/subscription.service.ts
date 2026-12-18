import { HttpClient, HttpParams } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { Payment, Plan, Subscription, SubscriptionResult } from '../../core/models/api.models';

@Injectable({ providedIn: 'root' })
export class SubscriptionService {
  private readonly http = inject(HttpClient);

  listPlans(): Observable<Plan[]> {
    return this.http.get<Plan[]>('/api/plans');
  }

  mySubscriptions(): Observable<Subscription[]> {
    return this.http.get<Subscription[]>('/api/subscriptions/me');
  }

  subscribe(plan_code: string, card_number: string, auto_renew = true): Observable<SubscriptionResult> {
    return this.http.post<SubscriptionResult>('/api/subscriptions', { plan_code, card_number, auto_renew });
  }

  cancel(id: number, immediate = false): Observable<Subscription> {
    const params = new HttpParams().set('immediate', String(immediate));
    return this.http.post<Subscription>(`/api/subscriptions/${id}/cancel`, {}, { params });
  }

  renew(id: number, card_number: string): Observable<SubscriptionResult> {
    return this.http.post<SubscriptionResult>(`/api/subscriptions/${id}/renew`, { card_number });
  }

  myPayments(): Observable<Payment[]> {
    return this.http.get<Payment[]>('/api/payments/me');
  }
}

import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSlideToggleModule } from '@angular/material/slide-toggle';

import { AuthService } from '../../core/auth/auth.service';
import { extractErrorMessage, formatDate, formatPrice } from '../../core/http-error';
import { Payment, Plan, Subscription } from '../../core/models/api.models';
import { StateBlockComponent } from '../../shared/components/state-block.component';
import { SubscriptionService } from './subscription.service';

type Selection =
  | { mode: 'subscribe'; plan: Plan }
  | { mode: 'renew'; subscription: Subscription };

@Component({
  selector: 'app-subscriptions-page',
  imports: [
    ReactiveFormsModule,
    MatButtonModule,
    MatFormFieldModule,
    MatIconModule,
    MatInputModule,
    MatSlideToggleModule,
    StateBlockComponent,
  ],
  templateUrl: './subscriptions.page.html',
  styleUrl: './subscriptions.page.css',
})
export class SubscriptionsPage implements OnInit {
  private readonly service = inject(SubscriptionService);
  private readonly auth = inject(AuthService);
  private readonly fb = inject(NonNullableFormBuilder);

  readonly plans = signal<Plan[]>([]);
  readonly subscriptions = signal<Subscription[]>([]);
  readonly payments = signal<Payment[]>([]);
  readonly loading = signal(true);
  readonly error = signal<string | null>(null);
  readonly selection = signal<Selection | null>(null);
  readonly submitting = signal(false);
  readonly feedback = signal<{ type: 'success' | 'error'; text: string } | null>(null);

  readonly formatPrice = formatPrice;
  readonly formatDate = formatDate;

  readonly paymentForm = this.fb.group({
    card_number: ['4242424242424242', [Validators.required, Validators.minLength(12), Validators.maxLength(19)]],
    auto_renew: [true],
  });

  readonly activeSubscription = computed(() => {
    const today = new Date().toISOString().slice(0, 10);
    return (
      this.subscriptions().find((sub) => sub.status === 'ACTIVE' && sub.end_date >= today) ?? null
    );
  });

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading.set(true);
    this.error.set(null);
    let pending = 4;
    const done = () => {
      pending -= 1;
      if (pending === 0) {
        this.loading.set(false);
      }
    };
    this.service.listPlans().subscribe({
      next: (plans) => { this.plans.set(plans); done(); },
      error: (err) => { this.error.set(extractErrorMessage(err)); done(); },
    });
    this.service.mySubscriptions().subscribe({
      next: (subs) => { this.subscriptions.set(subs); done(); },
      error: () => done(),
    });
    this.service.myPayments().subscribe({
      next: (payments) => { this.payments.set(payments); done(); },
      error: () => done(),
    });
    this.auth.loadMe().subscribe({ next: () => done(), error: () => done() });
  }

  choosePlan(plan: Plan): void {
    this.feedback.set(null);
    this.selection.set({ mode: 'subscribe', plan });
    this.paymentForm.controls.auto_renew.setValue(true);
  }

  chooseRenewal(subscription: Subscription): void {
    this.feedback.set(null);
    this.selection.set({ mode: 'renew', subscription });
    setTimeout(() => {
      document.getElementById('payment-selection')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  }

  closeSelection(): void {
    this.selection.set(null);
  }

  selectedTitle(): string {
    const selection = this.selection();
    if (!selection) {
      return '';
    }
    return selection.mode === 'subscribe'
      ? `Souscrire à la formule ${selection.plan.name}`
      : `Renouveler l'abonnement ${selection.subscription.plan.name}`;
  }

  selectedPrice(): number {
    const selection = this.selection();
    if (!selection) {
      return 0;
    }
    return selection.mode === 'subscribe'
      ? selection.plan.price_cents
      : selection.subscription.plan.price_cents;
  }

  pay(): void {
    const selection = this.selection();
    if (!selection || this.paymentForm.invalid) {
      this.paymentForm.markAllAsTouched();
      return;
    }
    const { card_number, auto_renew } = this.paymentForm.getRawValue();
    this.submitting.set(true);
    this.feedback.set(null);

    const request$ =
      selection.mode === 'subscribe'
        ? this.service.subscribe(selection.plan.code, card_number, auto_renew)
        : this.service.renew(selection.subscription.id, card_number);

    request$.subscribe({
      next: (result) => {
        this.submitting.set(false);
        if (result.success) {
          this.feedback.set({
            type: 'success',
            text: `Paiement simulé accepté (réf. ${result.payment.reference}). Votre abonnement est actif !`,
          });
          this.selection.set(null);
          this.refreshData();
        } else {
          this.feedback.set({
            type: 'error',
            text: `${result.payment.message}. Aucun montant n'a été débité (simulation).`,
          });
          this.refreshData();
        }
      },
      error: (err) => {
        this.submitting.set(false);
        this.feedback.set({ type: 'error', text: extractErrorMessage(err) });
      },
    });
  }

  cancel(subscription: Subscription, immediate = false): void {
    const message = immediate
      ? 'Annuler immédiatement cet abonnement ?'
      : 'Désactiver le renouvellement automatique ?';
    if (!window.confirm(message)) {
      return;
    }
    this.service.cancel(subscription.id, immediate).subscribe({
      next: (updated) => {
        this.feedback.set({
          type: 'success',
          text: updated.status === 'CANCELLED'
            ? 'Abonnement annulé immédiatement.'
            : 'Renouvellement automatique désactivé. Votre accès reste actif jusqu’à la fin de la période.',
        });
        this.refreshData();
      },
      error: (err) => this.feedback.set({ type: 'error', text: extractErrorMessage(err) }),
    });
  }

  private refreshData(): void {
    this.service.mySubscriptions().subscribe({ next: (s) => this.subscriptions.set(s) });
    this.service.myPayments().subscribe({ next: (p) => this.payments.set(p) });
    this.auth.loadMe().subscribe();
  }
}

import { HttpErrorResponse } from '@angular/common/http';

/** Extrait un message lisible depuis une erreur HTTP du backend. */
export function extractErrorMessage(error: unknown, fallback = 'Une erreur est survenue'): string {
  if (error instanceof HttpErrorResponse) {
    const body = error.error as { detail?: unknown } | string | null;
    if (typeof body === 'string' && body) {
      return body;
    }
    if (body && typeof body === 'object' && body.detail) {
      if (typeof body.detail === 'string') {
        return body.detail;
      }
      if (Array.isArray(body.detail)) {
        return body.detail
          .map((item: { msg?: string }) => item?.msg ?? '')
          .filter(Boolean)
          .join(' · ');
      }
    }
    if (error.status === 0) {
      return 'Serveur indisponible. Vérifiez votre connexion.';
    }
  }
  return fallback;
}

export function formatPrice(cents: number): string {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(cents / 100);
}

export function formatDate(value: string | Date | null | undefined, withTime = false): string {
  if (!value) {
    return '—';
  }
  const date = typeof value === 'string' ? new Date(value) : value;
  if (Number.isNaN(date.getTime())) {
    return '—';
  }
  const options: Intl.DateTimeFormatOptions = withTime
    ? { day: '2-digit', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }
    : { day: '2-digit', month: 'short', year: 'numeric' };
  return new Intl.DateTimeFormat('fr-FR', options).format(date);
}

export function formatHeight(cm: number | null | undefined): string {
  return cm ? `${Math.round(cm)} cm` : '—';
}

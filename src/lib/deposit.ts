import { DEPOSIT_AGREEMENT_VERSION } from '@/lib/deposit-agreement'
import { POLICY_VERSION } from '@/lib/policy'

// Shared by the two ways to pay on /deposit: the card action (Stripe) and the
// PayPal routes. Same amount, same checks, same record of agreement.

// The reservation deposit is a fixed US$5, whatever the site currency is.
export const DEPOSIT_AMOUNT_CENTS = 500
export const DEPOSIT_CURRENCY = 'usd'

export const DEPOSIT_NAME_MAX = 80
// PayPal allows 127 characters in an item name, which carries the trip.
export const DEPOSIT_TRIP_MAX = 100

export type DepositDetails = { name: string; trip: string }
export type DepositError = 'name' | 'long' | 'agree'

// `get` reads one field, from a FormData or a JSON body.
export function parseDeposit(
  get: (field: string) => unknown,
): DepositDetails | { error: DepositError } {
  // Collapse whitespace: these end up as lines in the admin email.
  const text = (field: string) => {
    const value = get(field)
    return typeof value === 'string' ? value.replace(/\s+/g, ' ').trim() : ''
  }
  const name = text('name')
  const trip = text('trip')
  if (!name) return { error: 'name' }
  if (name.length > DEPOSIT_NAME_MAX || trip.length > DEPOSIT_TRIP_MAX) {
    return { error: 'long' }
  }
  // The browser requires both boxes too; this stops a request that skips it.
  if (get('agree_terms') !== 'yes' || get('agree_safety') !== 'yes') {
    return { error: 'agree' }
  }
  return { name, trip }
}

// Proof of agreement, kept with the payment in Stripe or PayPal.
export function depositAgreement() {
  return {
    agreed_at: new Date().toISOString(),
    agreed_policy_version: POLICY_VERSION,
    agreed_deposit_version: DEPOSIT_AGREEMENT_VERSION,
  }
}

'use server'

import { redirect } from 'next/navigation'
import { DEPOSIT_AGREEMENT_VERSION } from '@/lib/deposit-agreement'
import { POLICY_VERSION } from '@/lib/policy'
import { createSupportCheckout, supportConfigured } from '@/lib/support'

// The reservation deposit is a fixed US$5, whatever the site currency is.
const DEPOSIT_AMOUNT_CENTS = 500
const DEPOSIT_CURRENCY = 'usd'

// Card checkout for the trip reservation deposit. Like donations it never
// touches the bookings table: the Stripe dashboard is the ledger, and the
// webhook emails the operators with the name and trip typed here so the
// payment can be matched to the tourist.
export async function startDepositCheckout(formData: FormData) {
  if (!supportConfigured()) redirect('/deposit?error=setup')

  // Collapse whitespace: these end up as lines in the admin email.
  const name = String(formData.get('name') ?? '').replace(/\s+/g, ' ').trim()
  const trip = String(formData.get('trip') ?? '').replace(/\s+/g, ' ').trim()
  if (!name) redirect('/deposit?error=name')
  // Stripe caps metadata values at 500 characters.
  if (name.length > 80 || trip.length > 200) redirect('/deposit?error=long')

  // The browser requires both boxes too; this stops a request that skips it.
  if (
    formData.get('agree_terms') !== 'yes' ||
    formData.get('agree_safety') !== 'yes'
  ) {
    redirect('/deposit?error=agree')
  }

  let checkoutUrl: string
  try {
    checkoutUrl = await createSupportCheckout({
      kind: 'deposit',
      amountCents: DEPOSIT_AMOUNT_CENTS,
      currency: DEPOSIT_CURRENCY,
      productName: 'Trip reservation deposit — Shenzhen Buddies',
      successPath: '/deposit?paid=1',
      cancelPath: '/deposit',
      metadata: {
        deposit_name: name,
        ...(trip ? { deposit_trip: trip } : {}),
        // Proof of agreement, kept with the payment in Stripe.
        agreed_at: new Date().toISOString(),
        agreed_policy_version: POLICY_VERSION,
        agreed_deposit_version: DEPOSIT_AGREEMENT_VERSION,
      },
    })
  } catch (err) {
    console.error('Deposit checkout creation failed:', err)
    redirect('/deposit?error=checkout')
  }
  redirect(checkoutUrl)
}

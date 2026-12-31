'use server'

import { redirect } from 'next/navigation'
import {
  DEPOSIT_AMOUNT_CENTS,
  DEPOSIT_CURRENCY,
  depositAgreement,
  parseDeposit,
} from '@/lib/deposit'
import { createSupportCheckout, supportConfigured } from '@/lib/support'

// Card checkout for the trip reservation deposit. Like donations it never
// touches the bookings table: the Stripe dashboard is the ledger, and the
// webhook emails the operators with the name and trip typed here so the
// payment can be matched to the tourist.
export async function startDepositCheckout(formData: FormData) {
  if (!supportConfigured()) redirect('/deposit?error=setup')

  const deposit = parseDeposit((field) => formData.get(field))
  if ('error' in deposit) redirect(`/deposit?error=${deposit.error}`)
  const { name, trip } = deposit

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
        ...depositAgreement(),
      },
    })
  } catch (err) {
    console.error('Deposit checkout creation failed:', err)
    redirect('/deposit?error=checkout')
  }
  redirect(checkoutUrl)
}

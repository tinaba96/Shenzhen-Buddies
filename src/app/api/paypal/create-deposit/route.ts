import { NextResponse, type NextRequest } from 'next/server'
import {
  DEPOSIT_AMOUNT_CENTS,
  DEPOSIT_CURRENCY,
  depositAgreement,
  parseDeposit,
} from '@/lib/deposit'
import { createPaypalOrder, paypalConfigured } from '@/lib/paypal'
import { DEPOSIT_PAYPAL_REFERENCE_ID } from '@/lib/support'

export const runtime = 'nodejs'

// Create a PayPal order for the reservation deposit. Open to anyone, like the
// card path. The amount is fixed here, and both agreement boxes are checked
// again. Nothing goes in the database: the order itself carries the name, the
// trip and the record of agreement, so they stay with the payment in PayPal.
export async function POST(request: NextRequest) {
  if (!paypalConfigured()) {
    return NextResponse.json({ error: 'setup' }, { status: 503 })
  }

  const body: unknown = await request.json().catch(() => null)
  const fields = (body && typeof body === 'object' ? body : {}) as Record<string, unknown>
  const deposit = parseDeposit((field) => fields[field])
  if ('error' in deposit) {
    return NextResponse.json({ error: deposit.error }, { status: 400 })
  }

  const agreed = depositAgreement()
  try {
    const order = await createPaypalOrder({
      amountCents: DEPOSIT_AMOUNT_CENTS,
      currency: DEPOSIT_CURRENCY,
      referenceId: DEPOSIT_PAYPAL_REFERENCE_ID,
      description: `Deposit from ${deposit.name}`,
      itemName: deposit.trip
        ? `Trip reservation deposit: ${deposit.trip}`
        : 'Trip reservation deposit',
      customId: `agreed ${agreed.agreed_at} policies ${agreed.agreed_policy_version} deposit page ${agreed.agreed_deposit_version}`,
    })
    return NextResponse.json({ orderId: order.id })
  } catch (err) {
    console.error('PayPal deposit order failed:', err)
    return NextResponse.json({ error: 'checkout' }, { status: 500 })
  }
}

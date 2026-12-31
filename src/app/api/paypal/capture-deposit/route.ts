import { NextResponse, type NextRequest } from 'next/server'
import { DEPOSIT_AMOUNT_CENTS, DEPOSIT_CURRENCY } from '@/lib/deposit'
import {
  capturePaypalOrder,
  getPaypalOrder,
  paypalConfigured,
} from '@/lib/paypal'
import {
  DEPOSIT_PAYPAL_REFERENCE_ID,
  notifySupportPaymentReceived,
} from '@/lib/support'

export const runtime = 'nodejs'

// Capture an approved PayPal deposit and email the operators. As with
// donations nobody is signed in, so the guard is on the order: it must
// carry our deposit reference_id and be for exactly the deposit amount.
export async function POST(request: NextRequest) {
  if (!paypalConfigured()) {
    return NextResponse.json({ error: 'paypal not configured' }, { status: 503 })
  }

  const body = (await request.json().catch(() => null)) as { orderId?: unknown } | null
  const orderId = typeof body?.orderId === 'string' ? body.orderId.trim() : ''
  // PayPal order ids are plain letters and digits; the id becomes part of a URL.
  if (!/^[A-Za-z0-9]{1,64}$/.test(orderId)) {
    return NextResponse.json({ error: 'missing orderId' }, { status: 400 })
  }

  try {
    const order = await getPaypalOrder(orderId)
    if (
      order.referenceId !== DEPOSIT_PAYPAL_REFERENCE_ID ||
      order.amountCents !== DEPOSIT_AMOUNT_CENTS ||
      order.currency !== DEPOSIT_CURRENCY
    ) {
      return NextResponse.json({ error: 'invalid order' }, { status: 400 })
    }
    // Already captured (a retried onApprove): the first capture sent the email.
    if (order.status === 'COMPLETED') {
      return NextResponse.json({ ok: true })
    }
    if (order.status !== 'APPROVED') {
      return NextResponse.json({ error: 'payment not approved' }, { status: 402 })
    }

    // What the tourist typed and agreed to, as stored on the order.
    const notify = (from: string | null, note?: string) =>
      notifySupportPaymentReceived({
        kind: 'deposit',
        amountCents: order.amountCents,
        currency: order.currency,
        from,
        details: [order.description, order.itemName, order.customId, note ?? null],
      })

    let capture
    try {
      capture = await capturePaypalOrder(orderId)
    } catch (err) {
      // PayPal may have taken the payment and only its reply was lost.
      const after = await getPaypalOrder(orderId)
      if (after.status !== 'COMPLETED') throw err
      await notify(null)
      return NextResponse.json({ ok: true })
    }
    if (capture.status === 'PENDING') {
      await notify(
        capture.payerEmail,
        'NOT CLEARED YET: PayPal marks this payment as pending. Check it before confirming the trip.',
      )
    }
    if (capture.status !== 'COMPLETED') {
      return NextResponse.json({ error: 'payment not completed' }, { status: 402 })
    }
    await notify(capture.payerEmail)
    return NextResponse.json({ ok: true })
  } catch (err) {
    console.error('PayPal deposit capture failed:', err)
    return NextResponse.json({ error: 'capture failed' }, { status: 500 })
  }
}

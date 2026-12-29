import { NextResponse, type NextRequest } from 'next/server'
import type Stripe from 'stripe'
import { formatDay, formatHourRange, formatMoney } from '@/lib/booking'
import { adminEmails, siteUrl } from '@/lib/config'
import { sendEmail } from '@/lib/email'
import { notifyGuide } from '@/lib/notify'
import { stripe } from '@/lib/stripe'
import { createSupabaseAdminClient } from '@/lib/supabase/admin'

export const runtime = 'nodejs'

export async function POST(request: NextRequest) {
  const secret = process.env.STRIPE_WEBHOOK_SECRET
  if (!secret) {
    return NextResponse.json(
      { error: 'STRIPE_WEBHOOK_SECRET not configured' },
      { status: 500 },
    )
  }

  const signature = request.headers.get('stripe-signature')
  if (!signature) {
    return NextResponse.json({ error: 'missing stripe-signature' }, { status: 400 })
  }

  const rawBody = await request.text()

  let event: Stripe.Event
  try {
    event = stripe().webhooks.constructEvent(rawBody, signature, secret)
  } catch (err) {
    const message = err instanceof Error ? err.message : 'invalid signature'
    return NextResponse.json({ error: message }, { status: 400 })
  }

  try {
    switch (event.type) {
      case 'checkout.session.completed': {
        const session = event.data.object as Stripe.Checkout.Session
        // Booking payments carry a booking_id; tips, donations and deposits (created in
        // lib/support.ts) carry a `kind` instead and never touch the bookings
        // table — the Stripe dashboard is their ledger, this email their ping.
        // (The Premium subscription this endpoint once synced was removed;
        // see git history if it ever returns.)
        if (session.metadata?.booking_id) {
          await markBookingPaid(session)
        } else if (
          session.metadata?.kind === 'tip' ||
          session.metadata?.kind === 'donation' ||
          session.metadata?.kind === 'deposit'
        ) {
          await notifySupportPayment(session)
        }
        break
      }
      case 'checkout.session.expired': {
        const session = event.data.object as Stripe.Checkout.Session
        const bookingId = session.metadata?.booking_id as string | undefined
        if (bookingId) {
          // Free the day: only touch a still-unpaid hold (idempotent).
          const admin = createSupabaseAdminClient()
          await admin
            .from('bookings')
            .update({ status: 'cancelled' })
            .eq('id', bookingId)
            .eq('status', 'pending_payment')
        }
        break
      }
      default:
        break
    }
  } catch (err) {
    // Return 500 so Stripe retries — silent 200 here permanently loses the
    // booking update when Supabase has a transient outage.
    console.error('Stripe webhook handler error', err)
    return NextResponse.json(
      { error: err instanceof Error ? err.message : 'handler_failed' },
      { status: 500 },
    )
  }

  return NextResponse.json({ received: true })
}

// A tip, donation or deposit came through — let the operators (and the guide,
// for a tip) know. Purely informational: the money already moved, and there is
// no database row to update.
async function notifySupportPayment(session: Stripe.Checkout.Session) {
  const kind = session.metadata?.kind as 'tip' | 'donation' | 'deposit'
  const amount =
    session.amount_total != null
      ? formatMoney(session.amount_total, session.currency ?? undefined)
      : 'an unknown amount'
  const from = session.customer_details?.email ?? 'someone (no email)'
  const label =
    kind === 'tip' ? 'Tip' : kind === 'deposit' ? 'Deposit' : 'Donation'

  await sendEmail({
    to: adminEmails(),
    subject: `${label} received — ${amount}`,
    text: [
      `A ${kind} of ${amount} just came through Stripe.`,
      `From: ${from}`,
      session.metadata?.tip_booking_id
        ? `Booking: ${session.metadata.tip_booking_id}`
        : '',
      // What the tourist typed on /deposit, so the deposit can be matched to
      // the trip it holds.
      session.metadata?.deposit_name
        ? `Name: ${session.metadata.deposit_name}`
        : '',
      session.metadata?.deposit_trip
        ? `Trip: ${session.metadata.deposit_trip}`
        : '',
      session.metadata?.agreed_at
        ? `Agreed to the terms, refund rules and safety statement: ${session.metadata.agreed_at} (policies ${session.metadata.agreed_policy_version}, deposit page ${session.metadata.agreed_deposit_version})`
        : '',
      '',
      'Details are in the Stripe dashboard (Payments).',
    ]
      .filter(Boolean)
      .join('\n'),
  })

  if (kind === 'tip') {
    await notifyGuide(
      `You received a tip — ${amount}`,
      [
        `A tourist left you a ${amount} tip after their tour. Nice work!`,
        '',
        'The operators will settle it with you.',
      ].join('\n'),
    )
  }
}

// Payment cleared: flip the hold to a paid 'pending' booking awaiting admin
// review, and notify the operators. Guarded on 'pending_payment' so duplicate
// webhook deliveries don't double-notify.
async function markBookingPaid(session: Stripe.Checkout.Session) {
  const bookingId = session.metadata?.booking_id as string
  const paymentIntentId =
    typeof session.payment_intent === 'string'
      ? session.payment_intent
      : (session.payment_intent?.id ?? null)

  const admin = createSupabaseAdminClient()
  // Record what was actually charged after any promo code (amount_total is
  // already net of discounts; 0 for a 100%-off / free code).
  const { data: booking } = await admin
    .from('bookings')
    .update({
      status: 'pending',
      stripe_payment_intent_id: paymentIntentId,
      amount_cents: session.amount_total ?? undefined,
      currency: session.currency ?? undefined,
    })
    .eq('id', bookingId)
    .eq('status', 'pending_payment')
    .select('id, tourist_id, day, start_hour, end_hour, note, amount_cents, currency')
    .maybeSingle<{
      id: string
      tourist_id: string
      day: string
      start_hour: number
      end_hour: number
      note: string | null
      amount_cents: number | null
      currency: string | null
    }>()
  // Already processed (or never a hold) — nothing to notify.
  if (!booking) return

  const { data: tourist } = await admin
    .from('profiles')
    .select('display_name')
    .eq('id', booking.tourist_id)
    .maybeSingle<{ display_name: string }>()
  const { data: touristAuth } = await admin.auth.admin.getUserById(
    booking.tourist_id,
  )
  const paid =
    booking.amount_cents != null
      ? formatMoney(booking.amount_cents, booking.currency ?? undefined)
      : '—'

  await sendEmail({
    to: adminEmails(),
    subject: `New paid booking — ${formatDay(booking.day)}, ${formatHourRange(booking.start_hour, booking.end_hour)}`,
    text: [
      'A paid booking request is waiting for review.',
      '',
      `Tourist: ${tourist?.display_name ?? 'Unknown'} (${touristAuth?.user?.email ?? 'no email'})`,
      `Day: ${formatDay(booking.day)}`,
      `Time: ${formatHourRange(booking.start_hour, booking.end_hour)} (${booking.end_hour - booking.start_hour} hours)`,
      `Paid: ${paid}`,
      booking.note ? `Note: ${booking.note}` : 'Note: —',
      '',
      'If you decline, the tourist is automatically refunded.',
      `Approve or decline it here: ${siteUrl()}/admin`,
    ].join('\n'),
  })

  // Receipt to the tourist: confirm we received the request + payment.
  if (touristAuth?.user?.email) {
    await sendEmail({
      to: touristAuth.user.email,
      subject: `We received your booking request — ${formatDay(booking.day)}`,
      text: [
        'Thanks! We’ve received your booking request and your payment.',
        '',
        `Day: ${formatDay(booking.day)}`,
        `Time: ${formatHourRange(booking.start_hour, booking.end_hour)} (${booking.end_hour - booking.start_hour} hours)`,
        `Paid: ${paid}`,
        booking.note ? `Your note: ${booking.note}` : '',
        '',
        'We’ll confirm your day by email within 3 business days. If we can’t confirm it, you’ll be refunded in full.',
        `Cancellation policy: ${siteUrl()}/cancellation`,
        '',
        `View your booking anytime: ${siteUrl()}/guide`,
        '',
        'See you in Shenzhen!',
      ]
        .filter(Boolean)
        .join('\n'),
    })
  }

  // Keep the guide in the loop on their own bookings (informational; the
  // operator does the approving).
  await notifyGuide(
    `New booking request — ${formatDay(booking.day)}, ${formatHourRange(booking.start_hour, booking.end_hour)}`,
    [
      'A new booking request just came in for you.',
      '',
      `Day: ${formatDay(booking.day)}`,
      `Time: ${formatHourRange(booking.start_hour, booking.end_hour)} (${booking.end_hour - booking.start_hour} hours)`,
      booking.note ? `Note: ${booking.note}` : 'Note: —',
      '',
      'Approve or decline it on your dashboard:',
      `${siteUrl()}/guide`,
    ].join('\n'),
  )
}

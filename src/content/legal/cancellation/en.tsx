import Link from 'next/link'

import { MailLink, accentLinkClass, linkClass } from '../shared'
import type { CancellationCopy } from '.'

export const cancellationEn: CancellationCopy = {
  seo: {
    title: 'Cancellation & Refund Policy — Shenzhen Buddies',
    description:
      'How cancellations and refunds work for Shenzhen Buddies tours: when you get the US$5 deposit back, and the rules for tours paid for at checkout on the website.',
  },
  title: <>Cancellation &amp; Refund Policy</>,
  effective: (date) => <>Effective {date}</>,
  lead: (
    <>
      Plans change — here&apos;s exactly what you get back when you cancel
      a guide booking, in plain language. The US$5 deposit, and any tour price
      you paid directly to us or your guide, follow section 9. The table and
      sections 1–4 are for tours paid for at checkout on this website.
    </>
  ),
  table: { when: <>When you cancel</>, refund: <>Refund</> },
  rows: {
    beforeConfirm: {
      when: 'Before we confirm your booking',
      refund: '100% — full refund',
    },
    over72: {
      when: '72 hours or more before the tour',
      refund: '100% — full refund',
    },
    between: {
      when: 'Between 72 and 24 hours before',
      refund: '90% (10% cancellation fee)',
    },
    under24: {
      when: 'Less than 24 hours before',
      refund: '20% (80% cancellation fee)',
    },
    declined: {
      when: 'We can’t confirm / we decline',
      refund: '100% — full refund',
    },
  },
  sections: [
    {
      title: '1. Before your booking is confirmed',
      body: (
        <p>
          When you book and pay, your day is reserved and your payment is
          held while our team (or your guide) reviews the request. Until the
          booking is <strong>confirmed</strong>, you can cancel at any time
          for a <strong>full refund</strong>.
        </p>
      ),
    },
    {
      title: '2. After your booking is confirmed',
      body: (
        <>
          <p>
            Once confirmed, the following tiered policy applies, measured from
            the scheduled <strong>start time of your tour</strong> (Shenzhen
            time, UTC+8):
          </p>
          <ul className="ml-5 list-disc space-y-1">
            <li>
              <strong>72 hours or more before the start time:</strong> full
              refund (100%).
            </li>
            <li>
              <strong>Between 72 and 24 hours before:</strong> 90% refund — a
              10% cancellation fee applies.
            </li>
            <li>
              <strong>Less than 24 hours before:</strong> 20% refund — an 80%
              cancellation fee applies.
            </li>
          </ul>
          <p>
            The exact refund is shown on the cancel button before you confirm,
            so you always know what you&apos;ll get back.
          </p>
        </>
      ),
    },
    {
      title: '3. If we can’t confirm your booking',
      body: (
        <p>
          If we or your guide are unable to confirm your requested day, the
          booking is declined and you receive a <strong>full refund</strong>{' '}
          automatically — no action needed.
        </p>
      ),
    },
    {
      title: '4. No-shows',
      body: (
        <p>
          If you do not show up at the agreed meeting time and place without
          cancelling in advance, the booking is treated as a cancellation{' '}
          <strong>less than 24 hours before</strong> the tour (
          <strong>20% refund</strong>).
        </p>
      ),
    },
    {
      title: '5. How refunds are issued',
      body: (
        <p>
          Refunds are returned to your original payment method through the
          processor you paid with, Stripe or PayPal. Depending on your bank or card issuer,
          it typically takes <strong>5–10 business days</strong> for the
          refund to appear on your statement. Refund amounts are calculated
          from the amount you actually paid (after any promo code).
        </p>
      ),
    },
    {
      title: '6. How to cancel',
      body: (
        <p>
          Sign in and open{' '}
          <Link href="/guide" className={accentLinkClass}>
            your bookings
          </Link>
          , find the booking under &ldquo;Your requests&rdquo;, and select{' '}
          <strong>Cancel</strong>. The button shows the refund that applies
          under this policy before you confirm.
        </p>
      ),
    },
    {
      title: '7. Rescheduling',
      body: (
        <p>
          We don&apos;t yet support changing the date or time of a confirmed
          booking in-app. To move a booking, cancel it (subject to this
          policy) and book a new day, or email us at{' '}
          <MailLink />{' '}
          and we&apos;ll do our best to help.
        </p>
      ),
    },
    {
      title: '8. Currency & pricing',
      body: (
        <p>
          During our pilot, most tours are free. Where a tour has a price,
          its page shows it in US dollars, and you agree with us or your
          guide how to pay it. When a tour is paid for at checkout on the
          website instead, bookings and refunds are processed in Canadian
          dollars (CAD) at the flat hourly rate shown there. Your card issuer
          may apply its own currency conversion or fees, which are outside
          our control.
        </p>
      ),
    },
    {
      title: '9. Deposits and tour prices paid directly',
      body: (
        <>
          <p>
            Every tour takes a US$5 reservation deposit, paid through a link
            we or your guide send once the plan is agreed. Sections 1–4, 6
            and 8 do not apply to it. These rules apply instead:
          </p>
          <ul className="ml-5 list-disc space-y-1">
            <li>
              after your tour takes place: <strong>full refund</strong>;
            </li>
            <li>
              if we can&apos;t confirm your day, or we or your guide cancel:{' '}
              <strong>full refund</strong>;
            </li>
            <li>
              if you cancel before your day is confirmed:{' '}
              <strong>full refund</strong>;
            </li>
            <li>
              if your day is confirmed and you cancel 48 hours or more before
              the scheduled start time (Shenzhen time, UTC+8):{' '}
              <strong>full refund</strong>;
            </li>
            <li>
              if your day is confirmed and you cancel less than 48 hours
              before, or don&apos;t show up: <strong>no refund</strong>.
            </li>
          </ul>
          <p>
            If you have already paid a tour price directly to us or your
            guide, the same rules decide whether you get it back when a tour
            is cancelled. Once the tour has taken place, only the deposit is
            returned.
          </p>
          <p>
            You and your guide can also agree on something more generous in
            chat.
          </p>
          <p>
            Deposits are charged and refunded in the currency shown on the
            deposit page. To cancel, use the Cancel button if you booked with
            an account on this website, email us at <MailLink />, or message
            us where you arranged the trip.
          </p>
        </>
      ),
    },
    {
      title: '10. Questions',
      body: (
        <p>
          If anything about a cancellation or refund seems wrong, contact us
          at{' '}
          <MailLink />{' '}
          and we&apos;ll look into it.
        </p>
      ),
    },
  ],
  footer: (
    <>
      This Cancellation &amp; Refund Policy forms part of, and should be
      read together with, our{' '}
      <Link href="/terms" className={linkClass}>
        Terms of Service
      </Link>
      . Operated by Tensai Tech Inc.
    </>
  ),
}

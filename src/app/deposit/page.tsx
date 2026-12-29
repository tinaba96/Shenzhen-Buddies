import Link from 'next/link'
import type { Metadata } from 'next'
import { DEPOSIT_SAFETY_TEXT } from '@/lib/deposit-agreement'
import { startDepositCheckout } from './actions'

// The US$5 trip reservation deposit, for tourists who have agreed a trip with
// us. Unlisted: not linked anywhere, not in the sitemap and noindexed, because
// the public pages still promise "no card, no deposit" during the free pilot.
// We send the link by hand. English only for now, like the services pages.
export const metadata: Metadata = {
  title: 'Reservation deposit',
  robots: { index: false, follow: false },
}

const input =
  'mt-1 block w-full rounded-xl border border-zinc-300 bg-white px-3.5 py-2.5 text-sm focus:border-zinc-500 focus:outline-none dark:border-zinc-700 dark:bg-zinc-950'

const checkbox =
  'mt-1 h-4 w-4 shrink-0 rounded border-zinc-400 accent-zinc-900 dark:accent-white'

// A new tab, so reading a policy does not lose what is typed in the form.
function PolicyLink({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <Link
      href={href}
      target="_blank"
      rel="noopener"
      className="underline underline-offset-2"
    >
      {children}
    </Link>
  )
}

// ./actions redirects with one of these codes.
const ERRORS: Record<string, string> = {
  name: 'Please tell us your name, so we can match the deposit to your trip.',
  agree: 'Please tick both boxes to continue. Nothing was charged.',
  long: 'One of the fields is a bit too long.',
  setup: 'Card payments are not available right now. Please message us and we will sort it out.',
  checkout:
    'Something went wrong on our side and the payment page did not open. Nothing was charged. Please try again, or message us on WhatsApp or WeChat.',
}

type Props = {
  searchParams: Promise<{ paid?: string; error?: string }>
}

export default async function DepositPage({ searchParams }: Props) {
  const sp = await searchParams
  // Stripe's success_url. Only wording: the webhook email is the real record.
  const paid = sp.paid === '1'
  const errorText =
    typeof sp.error === 'string' && Object.hasOwn(ERRORS, sp.error)
      ? ERRORS[sp.error]
      : null

  return (
    <main className="flex flex-1 flex-col">
      <section className="mx-auto w-full max-w-xl px-6 py-16 sm:py-24">
        <p className="text-xs font-medium uppercase tracking-wider text-zinc-500">
          Trip reservation
        </p>
        <h1 className="sb-display mt-2 text-3xl sm:text-4xl">
          {paid ? 'Thank you for your deposit' : 'Pay your US$5 deposit'}
        </h1>

        {paid ? (
          <div className="mt-6 space-y-4 text-zinc-600 dark:text-zinc-400">
            <p>
              Your payment went through. We will be in touch shortly to
              confirm the details of your trip.
            </p>
            <p>
              <Link href="/" className="underline underline-offset-2">
                Back to Shenzhen Buddies
              </Link>
            </p>
          </div>
        ) : (
          <>
            <p className="mt-3 text-zinc-600 dark:text-zinc-400">
              A small deposit holds your day with Bryan. You pay securely
              by card on Stripe&apos;s checkout page.
            </p>

            <ul className="mt-6 space-y-2 rounded-xl bg-zinc-100 px-4 py-4 text-sm leading-relaxed dark:bg-zinc-900">
              <li>
                <span className="font-medium">Refunded in full</span> if we
                cannot confirm your day, or if we cancel.
              </li>
              <li>
                <span className="font-medium">Refunded in full</span> if you
                cancel 24 hours or more before the trip starts (Shenzhen time).
              </li>
              <li>
                <span className="font-medium">Not refunded</span> if you cancel
                less than 24 hours before, or do not show up.
              </li>
            </ul>

            <form action={startDepositCheckout} className="mt-10 space-y-6">
              <label className="block text-sm font-medium">
                Your name
                <input
                  type="text"
                  name="name"
                  required
                  maxLength={80}
                  autoComplete="name"
                  className={input}
                />
              </label>
              <label className="block text-sm font-medium">
                Trip date <span className="font-normal text-zinc-500">(optional)</span>
                <input
                  type="text"
                  name="trip"
                  maxLength={200}
                  placeholder="e.g. 14 March, afternoon"
                  className={input}
                />
              </label>

              <fieldset className="space-y-4 rounded-xl border border-zinc-200 px-4 py-4 text-sm leading-relaxed dark:border-zinc-800">
                <legend className="px-1 font-medium">Before you pay</legend>
                <label className="flex cursor-pointer items-start gap-3">
                  <input type="checkbox" name="agree_terms" value="yes" required className={checkbox} />
                  <span>
                    I agree to the{' '}
                    <PolicyLink href="/terms">Terms of Service</PolicyLink>, the{' '}
                    <PolicyLink href="/privacy">Privacy Policy</PolicyLink>, the{' '}
                    <PolicyLink href="/cancellation">
                      Cancellation &amp; Refund Policy
                    </PolicyLink>{' '}
                    and the deposit refund rules above.
                  </span>
                </label>
                <label className="flex cursor-pointer items-start gap-3">
                  <input type="checkbox" name="agree_safety" value="yes" required className={checkbox} />
                  <span>{DEPOSIT_SAFETY_TEXT}</span>
                </label>
              </fieldset>

              {errorText && (
                <p
                  role="alert"
                  className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-sm text-rose-800 dark:border-rose-900 dark:bg-rose-950/40 dark:text-rose-200"
                >
                  {errorText}
                </p>
              )}

              <div>
                <button
                  type="submit"
                  className="block w-full rounded-full bg-zinc-900 px-6 py-3.5 text-center text-sm font-medium text-white shadow-lg shadow-black/10 transition hover:bg-zinc-700 dark:bg-white dark:text-zinc-900 dark:hover:bg-zinc-200"
                >
                  Continue to payment — US$5
                </button>
                <p className="mt-3 text-center text-xs leading-relaxed text-zinc-500">
                  Card details go to Stripe, never to us.
                </p>
              </div>
            </form>
          </>
        )}
      </section>
    </main>
  )
}

import Link from 'next/link'
import type { Metadata } from 'next'
import { DEPOSIT_SAFETY_TEXT } from '@/lib/deposit-agreement'
import { DEPOSIT_NAME_MAX, DEPOSIT_TRIP_MAX } from '@/lib/deposit'
import { paypalConfigured } from '@/lib/paypal'
import { DepositPayPal } from './DepositPayPal'
import { startDepositCheckout } from './actions'

// The US$5 trip reservation deposit, for tourists who have agreed a trip with
// us. Every tour takes it, and it is returned after the tour. Unlisted: not
// linked anywhere, not in the sitemap and noindexed, because it only makes
// sense once a plan is agreed. The guide sends the link by hand. English only for now, like the services pages.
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

  const paypalClientId = paypalConfigured()
    ? process.env.NEXT_PUBLIC_PAYPAL_CLIENT_ID
    : undefined

  return (
    <main className="flex flex-1 flex-col">
      <section className="mx-auto w-full max-w-xl px-6 py-16 sm:py-24">
        <p className="text-xs font-medium uppercase tracking-wider text-zinc-500">
          Trip reservation
        </p>
        <h1 className="sb-display mt-2 text-3xl sm:text-4xl">
          {paid ? 'Thank you for your deposit' : 'Reserve your spot with a US$5 deposit'}
        </h1>

        {paid ? (
          <div className="mt-6 space-y-4 text-zinc-600 dark:text-zinc-400">
            <p>
              Your payment went through. We will be in touch shortly to
              confirm the details of your trip. You get the deposit back after
              the tour.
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
              A small deposit holds your day with Bryan, and you get it back
              after the tour. You pay securely{' '}
              {paypalClientId ? 'by card or PayPal.' : <>by card on Stripe&apos;s checkout page.</>}
            </p>

            {/* Bump DEPOSIT_AGREEMENT_VERSION when a rule here changes, and keep
                section 9 of /cancellation the same in every language. */}
            <section className="mt-6 rounded-xl bg-zinc-100 px-4 py-4 text-sm leading-relaxed dark:bg-zinc-900">
              <h2 className="text-base font-semibold">
                Deposit &amp; Cancellation Policy
              </h2>
              <ul className="mt-3 space-y-3">
                <li>
                  <span className="font-semibold">Full refund</span> after your
                  tour takes place.
                </li>
                <li>
                  <span className="font-semibold">Full refund</span> if we
                  cannot confirm your requested date or if we cancel the tour.
                </li>
                <li>
                  <span className="font-semibold">Full refund</span> if you
                  cancel before your date is confirmed, or at least 48 hours
                  before your scheduled tour (Shenzhen time).
                </li>
                <li>
                  <span className="font-semibold">No refund</span> if your
                  date is confirmed and you cancel less than 48 hours before
                  the tour or do not show up.
                </li>
              </ul>
            </section>

            <form action={startDepositCheckout} className="mt-10 space-y-6">
              <label className="block text-sm font-medium">
                Your name
                <input
                  type="text"
                  name="name"
                  required
                  maxLength={DEPOSIT_NAME_MAX}
                  // Not just spaces.
                  pattern=".*\S.*"
                  title="Please enter your name"
                  autoComplete="name"
                  className={input}
                />
              </label>
              <label className="block text-sm font-medium">
                Trip date <span className="font-normal text-zinc-500">(optional)</span>
                <input
                  type="text"
                  name="trip"
                  maxLength={DEPOSIT_TRIP_MAX}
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
                    and the Deposit &amp; Cancellation Policy above.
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
                  {paypalClientId ? 'Pay US$5 by card' : 'Continue to payment — US$5'}
                </button>
                {paypalClientId && (
                  <>
                    <div className="my-4 flex items-center gap-3 text-xs text-zinc-500">
                      <span className="h-px flex-1 bg-zinc-200 dark:bg-zinc-800" />
                      or
                      <span className="h-px flex-1 bg-zinc-200 dark:bg-zinc-800" />
                    </div>
                    <DepositPayPal clientId={paypalClientId} />
                  </>
                )}
                <p className="mt-3 text-center text-xs leading-relaxed text-zinc-500">
                  {paypalClientId
                    ? 'Card details go to Stripe and PayPal logins to PayPal, never to us.'
                    : 'Card details go to Stripe, never to us.'}
                </p>
              </div>
            </form>
          </>
        )}
      </section>
    </main>
  )
}

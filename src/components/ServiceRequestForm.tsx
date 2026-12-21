'use client'

import Link from 'next/link'
import { useActionState } from 'react'
import {
  submitServiceRequest,
  type ServiceRequestError,
  type ServiceRequestState,
} from '@/app/services/actions'

const input =
  'mt-1 block w-full rounded-xl border border-zinc-300 bg-white px-3.5 py-2.5 text-sm focus:border-zinc-500 focus:outline-none dark:border-zinc-700 dark:bg-zinc-950'

// English only for now, like the rest of the services copy (see
// src/content/services.ts for why it is not in the dictionaries).
const ERRORS: Record<ServiceRequestError, string> = {
  service: 'Please pick a service first.',
  name: 'Please tell us your name.',
  contact: 'Please give us at least one way to reach you.',
  email: 'That email address does not look right.',
  hours: 'Please pick an expected length from the list.',
  help: 'Please tell us what you need help with.',
  long: 'One of the fields is a bit too long.',
  generic:
    'Something went wrong on our side and your request did not reach us. Please try again, or message us on WhatsApp or WeChat.',
}

// The business service request form, modelled on GuestRequestForm. The page
// passes the service and its wording; this component only owns the submit
// state (pending, error) that needs the client.
export function ServiceRequestForm({
  serviceSlug,
  serviceTitle,
  locationLabel,
  locationPlaceholder,
  productPlaceholder,
  lengthOptions,
}: {
  serviceSlug: string
  serviceTitle: string
  locationLabel: string
  locationPlaceholder: string
  productPlaceholder: string
  lengthOptions: ReadonlyArray<{ value: string; label: string }>
}) {
  const [state, formAction, pending] = useActionState<ServiceRequestState, FormData>(
    submitServiceRequest,
    {},
  )
  const error = state.error ? ERRORS[state.error] : null
  const v = state.values ?? {}

  return (
    <form action={formAction} className="space-y-6">
      <input type="hidden" name="service" value={serviceSlug} />
      {/* Honeypot — hidden from people, filled by bots. */}
      <div className="hidden" aria-hidden>
        <label>
          Website
          <input type="text" name="website" tabIndex={-1} autoComplete="off" />
        </label>
      </div>

      <p className="rounded-xl bg-zinc-100 px-4 py-2.5 text-sm dark:bg-zinc-900">
        <span className="text-zinc-500">Service: </span>
        <span className="font-medium">{serviceTitle}</span>
      </p>

      <label className="block text-sm font-medium">
        Your name
        <input
          type="text"
          name="name"
          defaultValue={v.name ?? ''}
          required
          maxLength={80}
          autoComplete="name"
          placeholder="What should we call you?"
          className={input}
        />
      </label>

      <fieldset>
        <legend className="text-sm font-medium">How can we reach you?</legend>
        <p className="mt-1 text-xs text-zinc-500">
          Fill in at least one. WhatsApp or WeChat gets the quickest reply.
        </p>
        <div className="mt-3 grid gap-4 sm:grid-cols-2">
          <label className="block text-sm font-medium">
            WhatsApp
            <input type="tel" name="whatsapp" defaultValue={v.whatsapp ?? ''} maxLength={40} autoComplete="tel" placeholder="+1 555 123 4567" className={input} />
          </label>
          <label className="block text-sm font-medium">
            WeChat ID
            <input type="text" name="wechat" defaultValue={v.wechat ?? ''} maxLength={80} autoComplete="off" placeholder="your_wechat_id" className={input} />
          </label>
          <label className="block text-sm font-medium">
            Phone
            <input type="tel" name="phone" defaultValue={v.phone ?? ''} maxLength={40} autoComplete="tel" placeholder="+852 ..." className={input} />
          </label>
          <label className="block text-sm font-medium">
            Email
            <input type="email" name="email" defaultValue={v.email ?? ''} maxLength={120} autoComplete="email" placeholder="you@example.com" className={input} />
          </label>
        </div>
      </fieldset>

      <div className="grid gap-4 sm:grid-cols-2">
        <label className="block text-sm font-medium">
          Preferred date(s)
          <input type="text" name="preferred_dates" defaultValue={v.preferred_dates ?? ''} maxLength={200} placeholder="e.g. 12–14 March, any weekday" className={input} />
        </label>
        <label className="block text-sm font-medium">
          Expected length
          <select name="hours" defaultValue={v.hours ?? ''} className={input}>
            {lengthOptions.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        </label>
        <label className="block text-sm font-medium">
          Your line of work
          <input type="text" name="line_of_work" defaultValue={v.line_of_work ?? ''} maxLength={120} placeholder="e.g. online seller, product designer, retailer" className={input} />
        </label>
        <label className="block text-sm font-medium">
          Product category
          <input type="text" name="product_category" defaultValue={v.product_category ?? ''} maxLength={160} placeholder={productPlaceholder} className={input} />
        </label>
      </div>

      <label className="block text-sm font-medium">
        {locationLabel}
        <input type="text" name="location" defaultValue={v.location ?? ''} maxLength={200} placeholder={locationPlaceholder} className={input} />
        <span className="mt-1 block text-xs font-normal text-zinc-500">
          The district or city is enough if you do not have the exact address yet.
        </span>
      </label>

      <label className="block text-sm font-medium">
        What do you need help with?
        <textarea
          name="message"
          defaultValue={v.message ?? ''}
          required
          rows={5}
          maxLength={1500}
          placeholder="What you want to find out, buy or negotiate, and anything you already know (prices, quantities, part numbers)."
          className={input}
        />
      </label>

      {error && (
        <p
          role="alert"
          className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-sm text-rose-800 dark:border-rose-900 dark:bg-rose-950/40 dark:text-rose-200"
        >
          {error}
        </p>
      )}

      <div>
        <button
          type="submit"
          disabled={pending}
          className="block w-full rounded-full bg-zinc-900 px-6 py-3.5 text-center text-sm font-medium text-white shadow-lg shadow-black/10 transition hover:bg-zinc-700 disabled:opacity-60 dark:bg-white dark:text-zinc-900 dark:hover:bg-zinc-200"
        >
          {pending ? 'Sending…' : 'Send request for a quote'}
        </button>
        <p className="mt-3 text-center text-xs leading-relaxed text-zinc-500">
          Nothing is booked or charged. We use these details only to reply to your request. See our{' '}
          <Link href="/privacy" className="underline underline-offset-2">
            Privacy policy
          </Link>
          .
        </p>
      </div>
    </form>
  )
}

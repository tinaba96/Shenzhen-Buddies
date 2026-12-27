'use client'

import { useActionState } from 'react'
import { submitDraftForm, type DraftFormState } from './actions'

const input =
  'mt-1 block w-full rounded-xl border border-zinc-300 bg-white px-3.5 py-2.5 text-sm focus:border-zinc-500 focus:outline-none dark:border-zinc-700 dark:bg-zinc-950'

const ERRORS: Record<NonNullable<DraftFormState['error']>, string> = {
  name: 'Please tell us your name.',
  email: 'That email address does not look right.',
  message: 'Please write a message.',
  long: 'One of the fields is a bit too long.',
  generic: 'Something went wrong on our side and your message did not reach us. Please try again.',
}

export function DraftForm({ token }: { token: string }) {
  const [state, formAction, pending] = useActionState<DraftFormState, FormData>(
    submitDraftForm,
    {},
  )

  if (state.sent) {
    return (
      <div className="rounded-2xl border border-emerald-200 bg-emerald-50 p-6 text-emerald-900 dark:border-emerald-900/40 dark:bg-emerald-950/30 dark:text-emerald-200">
        Thanks, we got your message.
      </div>
    )
  }

  const v = state.values ?? {}
  const error = state.error ? ERRORS[state.error] : null

  return (
    <form action={formAction} className="space-y-5">
      <input type="hidden" name="token" value={token} />
      {/* Honeypot — hidden from people, filled by bots. */}
      <div className="hidden" aria-hidden>
        <label>
          Website
          <input type="text" name="website" tabIndex={-1} autoComplete="off" />
        </label>
      </div>

      <label className="block text-sm font-medium">
        Name
        <input name="name" required maxLength={80} defaultValue={v.name} className={input} />
      </label>

      <label className="block text-sm font-medium">
        Email <span className="font-normal text-zinc-500">(optional)</span>
        <input
          name="email"
          type="email"
          maxLength={120}
          defaultValue={v.email}
          className={input}
        />
      </label>

      <label className="block text-sm font-medium">
        Message
        <textarea
          name="message"
          required
          rows={6}
          maxLength={2000}
          defaultValue={v.message}
          className={input}
        />
      </label>

      {error && (
        <p role="alert" className="text-sm text-red-600 dark:text-red-400">
          {error}
        </p>
      )}

      <button
        type="submit"
        disabled={pending}
        className="w-full rounded-full bg-zinc-900 px-6 py-3 text-sm font-semibold text-white transition hover:bg-zinc-700 disabled:opacity-60 dark:bg-white dark:text-zinc-900"
      >
        {pending ? 'Sending…' : 'Send'}
      </button>
    </form>
  )
}

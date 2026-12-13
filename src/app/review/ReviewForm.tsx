'use client'

import { useActionState } from 'react'
import { ImageUpload } from '@/components/ImageUpload'
import { StarRatingInput } from '@/components/StarRating'
import { SubmitButton } from '@/components/SubmitButton'
import type { Dictionary } from '@/i18n'
import { submitOpenReview, type OpenReviewState } from './actions'

type Labels = Omit<Dictionary['openReview'], 'errors' | 'thankYouEmail'> & {
  email: string
  password: string
  minLength: string
  stars: { one: string; other: string }
}

const INPUT =
  'mt-1 block w-full rounded-md border border-zinc-300 bg-white px-3 py-2 text-sm focus:border-zinc-500 focus:outline-none dark:border-zinc-700 dark:bg-zinc-950'

export function ReviewForm({
  labels: l,
  signedIn,
  defaultName,
  linkKey,
  hasPhoto,
}: {
  // Filled by the server page (the guide's name is already in `rating`).
  labels: Labels
  signedIn: boolean
  defaultName: string
  linkKey: string
  // A signed-in reviewer who already has a profile photo keeps it.
  hasPhoto: boolean
}) {
  const initial: OpenReviewState = {
    error: null,
    values: { name: defaultName, email: '', thumb: '', stars: 0, body: '' },
    attempt: 0,
  }
  const [state, action] = useActionState(submitOpenReview, initial)
  const v = state.values

  return (
    // Remounts after a failed submit so the fields show what was sent.
    <form
      key={state.attempt}
      action={action}
      className="mt-8 space-y-5 rounded-2xl border border-zinc-200 bg-white p-6 shadow-sm dark:border-zinc-800 dark:bg-zinc-900"
    >
      <input type="hidden" name="k" value={linkKey} />

      {state.error && (
        <p className="rounded-md bg-red-50 px-3 py-2 text-sm text-red-700 dark:bg-red-950 dark:text-red-400">
          {state.error}
        </p>
      )}

      <fieldset>
        <legend className="text-sm font-medium">{l.thumb}</legend>
        <div className="mt-2 grid grid-cols-2 gap-3">
          {(['up', 'down'] as const).map((value) => (
            <label key={value} className="relative cursor-pointer">
              {/* Kept in the layout (not display:none) so the browser's
                  "please select" bubble has somewhere to point. */}
              <input
                type="radio"
                name="thumb"
                value={value}
                required
                defaultChecked={v.thumb === value}
                aria-label={value === 'up' ? l.thumbUp : l.thumbDown}
                className="peer absolute inset-0 opacity-0"
              />
              <span
                className={`block rounded-xl border border-zinc-300 px-4 py-4 text-center text-2xl transition dark:border-zinc-700 ${
                  value === 'up'
                    ? 'hover:border-emerald-400 peer-checked:border-emerald-500 peer-checked:bg-emerald-50 dark:peer-checked:bg-emerald-950'
                    : 'hover:border-red-300 peer-checked:border-red-400 peer-checked:bg-red-50 dark:peer-checked:bg-red-950'
                } peer-focus-visible:ring-2 peer-focus-visible:ring-amber-400`}
              >
                {value === 'up' ? '👍' : '👎'}
              </span>
            </label>
          ))}
        </div>
      </fieldset>

      <div>
        <p className="text-sm font-medium">
          {l.rating}
          <span className="ml-1 text-xs font-normal text-zinc-500">{l.starsOptional}</span>
        </p>
        <div className="mt-2">
          <StarRatingInput
            name="stars"
            defaultValue={v.stars}
            size={32}
            labels={l.stars}
          />
        </div>
      </div>

      <label className="block">
        <span className="text-sm font-medium">{l.words}</span>
        <span className="ml-1 text-xs text-zinc-500">{l.wordsHint}</span>
        <textarea
          name="body"
          required
          rows={4}
          maxLength={600}
          defaultValue={v.body}
          placeholder={l.placeholder}
          className={INPUT}
        />
      </label>

      <hr className="border-zinc-200 dark:border-zinc-800" />

      <label className="block">
        <span className="text-sm font-medium">{l.name}</span>
        <input
          name="name"
          required
          maxLength={60}
          autoComplete="name"
          defaultValue={v.name}
          className={INPUT}
        />
        <span className="mt-1 block text-xs text-zinc-500">{l.nameHint}</span>
      </label>

      <label className="block">
        <span className="text-sm font-medium">{l.photo}</span>
        <span className="ml-1 text-xs text-zinc-500">
          {hasPhoto ? l.photoKeep : l.starsOptional}
        </span>
        <ImageUpload
          name="photo"
          className="mt-1 block w-full text-sm text-zinc-600 file:mr-3 file:rounded-full file:border-0 file:bg-zinc-100 file:px-4 file:py-2 file:text-sm file:font-medium hover:file:bg-zinc-200 dark:text-zinc-400 dark:file:bg-zinc-800 dark:hover:file:bg-zinc-700"
        />
      </label>

      {/* Optional: filled in, they make an account; left empty, the review is
          posted as a guest. */}
      {!signedIn && (
        <fieldset className="space-y-5">
          <legend className="text-sm font-medium">
            {l.account}
            <span className="ml-1 text-xs font-normal text-zinc-500">{l.starsOptional}</span>
          </legend>
          {/* What an account adds, so skipping it is a choice made knowingly. */}
          <div className="-mt-3 text-sm text-zinc-600 dark:text-zinc-400">
            <p>{l.accountHint}</p>
            <ul className="mt-2 space-y-1">
              {l.accountPerks.map((perk) => (
                <li key={perk} className="flex gap-2">
                  <span aria-hidden className="text-emerald-600 dark:text-emerald-400">✓</span>
                  {perk}
                </li>
              ))}
            </ul>
          </div>
          <label className="block">
            <span className="text-sm font-medium">{l.email}</span>
            <input
              type="email"
              name="email"
              autoComplete="email"
              defaultValue={v.email}
              className={INPUT}
            />
          </label>
          <label className="block">
            <span className="text-sm font-medium">{l.password}</span>
            <input
              type="password"
              name="password"
              minLength={8}
              autoComplete="new-password"
              className={INPUT}
            />
            <span className="mt-1 block text-xs text-zinc-500">
              {l.minLength}
            </span>
          </label>
          <label className="block">
            <span className="text-sm font-medium">{l.passwordConfirm}</span>
            <input
              type="password"
              name="password_confirm"
              minLength={8}
              autoComplete="new-password"
              className={INPUT}
            />
          </label>
        </fieldset>
      )}

      {/* Honeypot: hidden from people, filled in by bots. */}
      <input
        type="text"
        name="website"
        tabIndex={-1}
        autoComplete="off"
        aria-hidden
        className="absolute -left-[9999px] h-0 w-0 opacity-0"
      />

      <SubmitButton
        pendingLabel={l.pending}
        className="w-full rounded-md bg-zinc-900 px-4 py-2.5 text-sm font-medium text-white shadow-sm transition hover:bg-zinc-700 dark:bg-white dark:text-zinc-900 dark:hover:bg-zinc-200"
      >
        {l.submit}
      </SubmitButton>
      <p className="text-xs text-zinc-500">{l.consent}</p>
    </form>
  )
}

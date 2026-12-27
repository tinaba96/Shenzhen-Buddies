'use server'

import { headers } from 'next/headers'
import { adminEmails } from '@/lib/config'
import { sendEmail } from '@/lib/email'
import { isDraftToken } from './access'

export type DraftFormState = {
  sent?: boolean
  error?: 'name' | 'email' | 'message' | 'long' | 'generic'
  values?: { name?: string; email?: string; message?: string }
}

const MAX = { name: 80, email: 120, message: 2000 } as const

// Draft form on the unlisted page (see page.tsx and access.ts). Email-only, admins only: no
// database row, and no confirmation mail to the visitor, so the form cannot
// be used to send mail to an address someone typed in.
export async function submitDraftForm(
  _prev: DraftFormState,
  formData: FormData,
): Promise<DraftFormState> {
  // Only someone who has the link can submit: the action is a public
  // endpoint, so it checks the same secret as the page.
  if (!isDraftToken(String(formData.get('token') ?? ''))) return { error: 'generic' }

  // Honeypot: real browsers leave this hidden field empty.
  if (String(formData.get('website') ?? '') !== '') return { sent: true }

  const name = String(formData.get('name') ?? '').replace(/\s+/g, ' ').trim()
  const email = String(formData.get('email') ?? '').replace(/\s+/g, ' ').trim()
  const message = String(formData.get('message') ?? '').trim()
  const values = { name, email, message }

  if (!name) return { error: 'name', values }
  if (email && !/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/.test(email)) {
    return { error: 'email', values }
  }
  if (!message) return { error: 'message', values }
  if (
    name.length > MAX.name ||
    email.length > MAX.email ||
    message.length > MAX.message
  ) {
    return { error: 'long', values }
  }

  const ip = (await headers()).get('x-forwarded-for')?.split(',')[0]?.trim() ?? 'unknown'
  const details = [`Name: ${name}`, `Email: ${email || '(not given)'}`, '', message]

  const result = await sendEmail({
    to: adminEmails(),
    subject: `Draft form: ${name}`,
    text: [
      'Someone submitted the draft form on the unlisted page.',
      'NOT SAVED to the database: this email is the record.',
      '',
      ...details,
    ].join('\n'),
  })

  if (!result.ok) {
    // No database row to fall back on, so keep the submission in the server
    // log where it can be recovered from the Vercel logs.
    console.error(`draft form NOT DELIVERED (${result.error}). ip=${ip}\n${details.join('\n')}`)
    return { error: 'generic', values }
  }

  return { sent: true }
}

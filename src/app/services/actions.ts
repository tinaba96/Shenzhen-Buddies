'use server'

import { headers } from 'next/headers'
import { redirect } from 'next/navigation'
import {
  getService,
  serviceLengthLabel,
  SERVICE_RATE_FROM_USD,
  SERVICE_RATE_LABEL,
} from '@/content/services'
import { getI18n } from '@/i18n/server'
import { adminEmails, siteUrl } from '@/lib/config'
import { sendEmail } from '@/lib/email'
import { describeGuideNotify, notifyGuide } from '@/lib/notify'

export type ServiceRequestError =
  | 'service'
  | 'name'
  | 'contact'
  | 'email'
  | 'hours'
  | 'help'
  | 'long'
  | 'generic'

export type ServiceRequestState = {
  error?: ServiceRequestError
  // What they typed, echoed back on an error. React resets an uncontrolled
  // form after every action, so without this a typo in the email would wipe
  // the whole form.
  values?: Partial<Record<keyof typeof MAX | 'hours', string>>
}

const MAX = {
  name: 80,
  email: 120,
  phone: 40,
  whatsapp: 40,
  wechat: 80,
  preferred_dates: 200,
  line_of_work: 120,
  product_category: 160,
  location: 200,
  message: 1500,
} as const

// One line, whitespace collapsed. The message is the exception and keeps its
// line breaks.
function field(formData: FormData, key: keyof typeof MAX): string {
  return String(formData.get(key) ?? '')
    .replace(/\s+/g, ' ')
    .trim()
}

// Business service request (Factory Visit / Market Sourcing): no account, no
// slot, no payment. The guide replies with a quote.
//
// NOT STORED. The tour requests table (0020_tour_requests) has columns for a
// tour, not for this, and this first draft deliberately ships without a
// migration. Email is the record: the guide and the admins are emailed
// separately, like tour requests. Because there is no row to fall back on, a
// request that reached neither inbox is reported to the visitor as an error
// (so they can message us instead) and written to the server log in full, so
// it can still be recovered from the Vercel logs.
export async function submitServiceRequest(
  _prev: ServiceRequestState,
  formData: FormData,
): Promise<ServiceRequestState> {
  const slug = String(formData.get('service') ?? '')

  // Honeypot: real browsers leave this hidden field empty. Bots that fill
  // every input get a silent "success" and nothing is sent.
  if (String(formData.get('website') ?? '') !== '') {
    redirect(`/services/${encodeURIComponent(slug)}?sent=1`)
  }

  const service = getService(slug)
  if (!service) return { error: 'service' }

  const values: NonNullable<ServiceRequestState['values']> = {
    name: field(formData, 'name'),
    email: field(formData, 'email'),
    phone: field(formData, 'phone'),
    whatsapp: field(formData, 'whatsapp'),
    wechat: field(formData, 'wechat'),
    preferred_dates: field(formData, 'preferred_dates'),
    line_of_work: field(formData, 'line_of_work'),
    product_category: field(formData, 'product_category'),
    location: field(formData, 'location'),
    message: String(formData.get('message') ?? '').trim(),
    hours: String(formData.get('hours') ?? ''),
  }
  const fail = (error: ServiceRequestError): ServiceRequestState => ({ error, values })

  const name = values.name ?? ''
  const email = values.email ?? ''
  const phone = values.phone ?? ''
  const whatsapp = values.whatsapp ?? ''
  const wechat = values.wechat ?? ''
  const message = values.message ?? ''
  const hours = values.hours ?? ''

  if (!name) return fail('name')
  if (!email && !phone && !whatsapp && !wechat) return fail('contact')
  if (email && !/^[^\s@,]+@[^\s@,]+\.[^\s@,]+$/.test(email)) return fail('email')
  // Only the listed choices; '' is "not sure yet".
  const lengthLabel = serviceLengthLabel(hours)
  if (lengthLabel === undefined) return fail('hours')
  if (!message) return fail('help')
  for (const key of Object.keys(MAX) as (keyof typeof MAX)[]) {
    if ((values[key] ?? '').length > MAX[key]) return fail('long')
  }

  const { locale } = await getI18n()
  const h = await headers()
  const ip = h.get('x-forwarded-for')?.split(',')[0]?.trim() ?? 'unknown'

  const base = siteUrl()
  const pageUrl = `${base}/services/${service.slug}`
  const contactLines = [
    whatsapp && `WhatsApp: ${whatsapp}`,
    wechat && `WeChat: ${wechat}`,
    phone && `Phone: ${phone}`,
    email && `Email: ${email}`,
  ].filter(Boolean) as string[]

  const details = [
    `Service: ${service.title} (${service.cn})`,
    `Expected length: ${lengthLabel}`,
    `When: ${values.preferred_dates || 'not given — ask them'}`,
    `Name: ${name}`,
    ...contactLines,
    `Line of work: ${values.line_of_work || 'not given'}`,
    `Product category: ${values.product_category || 'not given'}`,
    `${service.form.locationLabel}: ${values.location || 'not given'}`,
    `Language they used: ${locale}`,
    '',
    'What they need help with:',
    message,
  ]

  const subject = `New service request — ${service.title} — ${name}`

  const guideResult = await notifyGuide(
    subject,
    [
      `${name} asked for ${service.title}. This is a quote request, not a booking: nothing was paid and no time is held. Please reply on the contact below with your quote (the page advertises ${SERVICE_RATE_LABEL}).`,
      '',
      ...details,
      '',
      `Service page: ${pageUrl}`,
    ].join('\n'),
  )

  const adminResult = await sendEmail({
    to: adminEmails(),
    subject,
    text: [
      'A visitor sent a business service request from the website (no account).',
      '',
      ...details,
      '',
      describeGuideNotify(guideResult),
      'NOT SAVED to the database — service requests are email-only for now, so this email is the record.',
      `Service page: ${pageUrl}`,
    ].join('\n'),
  })

  if (!guideResult.sent && !adminResult.ok) {
    // Nobody got it and there is no database row. Keep the whole request in
    // the server log so it is not lost, and tell the visitor to reach us
    // another way rather than showing a "sent" page for a request no one has.
    console.error(
      `service request NOT DELIVERED (${describeGuideNotify(guideResult)}; admin email: ${adminResult.error}). ip=${ip}\n${subject}\n${details.join('\n')}`,
    )
    return fail('generic')
  }

  console.log(
    `service request delivered: service=${service.slug} guide=${guideResult.sent ? 'sent' : 'failed'} admin=${adminResult.ok ? 'sent' : 'failed'}`,
  )

  if (email) {
    await sendEmail({
      to: email,
      subject: `We got your request — ${service.title}`,
      text: [
        `Hi ${name},`,
        '',
        `Thanks for your ${service.title} request. Your buddy will reply on the contact you gave with a quote. Rates start from US$${SERVICE_RATE_FROM_USD} an hour, and the final price depends on what you need.`,
        '',
        'Nothing has been booked or charged. You only agree once you have seen the quote.',
        `Questions in the meantime: ${base}/contact`,
        '',
        '— Shenzhen Buddies',
      ].join('\n'),
    })
  }

  redirect(`/services/${encodeURIComponent(service.slug)}?sent=1#request`)
}

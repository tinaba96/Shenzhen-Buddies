import type { Metadata } from 'next'

import { ServiceCard } from '@/components/ServiceCard'
import { ServiceHeroMark } from '@/components/ServiceHeroMark'
import {
  SERVICE_RATE_FROM_USD,
  SERVICE_RATE_LABEL,
  SERVICE_RATE_NOTE,
  services,
} from '@/content/services'
import { getI18n } from '@/i18n/server'
import { DEFAULT_OG_IMAGE } from '@/lib/config'

const TITLE = 'Business services in Shenzhen — Shenzhen Buddies'
const DESCRIPTION =
  `Factory visits and market sourcing with a local who speaks English and Mandarin. You choose where to go; we help you ask, understand and negotiate. From US$${SERVICE_RATE_FROM_USD} an hour.`

export async function generateMetadata(): Promise<Metadata> {
  const { meta } = await getI18n()
  return {
    title: TITLE,
    description: DESCRIPTION,
    alternates: { canonical: '/services' },
    openGraph: {
      locale: meta.ogLocale,
      title: TITLE,
      description: DESCRIPTION,
      url: '/services',
      images: [DEFAULT_OG_IMAGE],
    },
    twitter: {
      card: 'summary_large_image',
      title: TITLE,
      description: DESCRIPTION,
    },
  }
}

export default async function ServicesPage() {
  const { locale } = await getI18n()

  return (
    // English only for now — see src/content/services.ts.
    <main lang={locale === 'en' ? undefined : 'en'} className="flex flex-1 flex-col">
      {/* HERO */}
      <section className="sb-grain relative overflow-hidden border-b border-zinc-200 bg-zinc-950 dark:border-zinc-800">
        <ServiceHeroMark mark="采购" />
        <div className="relative mx-auto max-w-4xl px-6 py-24 text-center text-white sm:py-32">
          <p className="inline-flex items-center gap-2 rounded-full bg-white/95 px-3 py-1 text-[11px] font-semibold uppercase tracking-wider text-zinc-900 shadow-lg">
            <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-rose-500" />
            New: business services
          </p>
          <h1 className="sb-display mt-5 text-5xl leading-[1.05] drop-shadow-xl sm:text-7xl">
            Buying in Shenzhen?
          </h1>
          <p className="mx-auto mt-6 max-w-2xl text-base text-white/85 sm:text-lg">
            In places like Huaqiangbei, plenty of foreign buyers struggle to
            ask a price, negotiate, or even find out what a product does.
            Bring a local who speaks English and Mandarin. You choose where to
            go; Bryan helps you ask, understand and negotiate.
          </p>
          <div className="mt-8 flex flex-wrap items-center justify-center gap-3 text-sm">
            <span className="rounded-full border border-white/25 bg-white/10 px-4 py-1.5 backdrop-blur">
              {SERVICE_RATE_LABEL}
            </span>
            <span className="rounded-full border border-white/25 bg-white/10 px-4 py-1.5 backdrop-blur">
              {SERVICE_RATE_NOTE}
            </span>
          </div>
        </div>
      </section>

      {/* THE CARDS */}
      <section className="mx-auto w-full max-w-6xl px-4 py-16 sm:px-6 sm:py-20">
        <ul className="grid gap-6 md:grid-cols-2">
          {services.map((s) => (
            <li key={s.slug} className="sb-rise">
              <ServiceCard service={s} />
            </li>
          ))}
        </ul>
      </section>

      {/* HOW IT WORKS */}
      <section className="border-t border-zinc-200 dark:border-zinc-800">
        <div className="mx-auto max-w-6xl px-4 py-16 sm:px-6">
          <h2 className="sb-display text-3xl">How it works</h2>
          <ol className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {STEPS.map((step, i) => (
              <li
                key={step.title}
                className="rounded-3xl border border-zinc-200 bg-white p-6 dark:border-zinc-800 dark:bg-zinc-900"
              >
                <span className="font-mono text-xs tabular-nums text-zinc-400">
                  {String(i + 1).padStart(2, '0')}
                </span>
                <h3 className="mt-2 font-semibold">{step.title}</h3>
                <p className="mt-1.5 text-sm leading-relaxed text-zinc-600 dark:text-zinc-400">
                  {step.body}
                </p>
              </li>
            ))}
          </ol>
        </div>
      </section>
    </main>
  )
}

const STEPS = [
  {
    title: 'Send a request',
    body: 'Pick a service and tell us where, when, what you are after and roughly how long you need.',
  },
  {
    title: 'Get a quote',
    body: `Bryan replies on the contact you gave with a price. Rates start from US$${SERVICE_RATE_FROM_USD} an hour.`,
  },
  {
    title: 'Confirm',
    body: 'Agree the price, the time and where to meet. Nothing is paid on this website.',
  },
  {
    title: 'Go together',
    body: 'Meet up and go. Bryan translates, asks your questions and helps you negotiate.',
  },
]

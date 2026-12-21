import type { Metadata } from 'next'
import Link from 'next/link'

import { ServiceHeroMark } from '@/components/ServiceHeroMark'
import { focusFor } from '@/content/gallery'
import {
  SERVICE_RATE_FROM_USD,
  SERVICE_RATE_LABEL,
  SERVICE_RATE_NOTE,
  services,
  type BusinessService,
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
    // Unlisted until the guide signs off on the copy: reachable by link,
    // kept out of search and out of the sitemap.
    robots: { index: false, follow: false },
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
            go; your buddy helps you ask, understand and negotiate.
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

      {/* NOT A TOUR — above the cards, like the disclaimer on /tours. */}
      <section className="border-b border-zinc-200 bg-zinc-50/60 dark:border-zinc-800 dark:bg-zinc-950/40">
        <div className="mx-auto max-w-3xl px-6 py-12 text-center">
          <h2 className="sb-display text-2xl sm:text-3xl">Not a tour, and not an agency</h2>
          <p className="mx-auto mt-3 max-w-2xl text-sm leading-relaxed text-zinc-600 dark:text-zinc-400">
            There is no itinerary. You bring the factory or pick the market,
            and your buddy comes along to translate, ask questions and help
            you negotiate. Your buddy is a bilingual local, not a certified
            interpreter or a sourcing agent, and you always deal with the
            seller directly.
          </p>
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
    body: `Your buddy replies on the contact you gave with a price. Rates start from US$${SERVICE_RATE_FROM_USD} an hour.`,
  },
  {
    title: 'Confirm',
    body: 'Agree the price, the time and where to meet. Nothing is paid on this website.',
  },
  {
    title: 'Go together',
    body: 'Meet up and go. Your buddy translates, asks your questions and helps you negotiate.',
  },
]

function ServiceCard({ service: s }: { service: BusinessService }) {
  const focus = s.photo ? focusFor(s.photo.src) : undefined
  return (
    <article className="sb-lift group flex h-full flex-col overflow-hidden rounded-3xl border border-zinc-200 bg-white shadow-sm hover:shadow-2xl dark:border-zinc-800 dark:bg-zinc-900">
      <Link href={`/services/${s.slug}`} className="flex h-full flex-col">
        <div className="relative aspect-[16/9] overflow-hidden bg-zinc-950">
          {s.photo ? (
            // eslint-disable-next-line @next/next/no-img-element
            <img
              src={s.photo.src}
              alt={s.photo.alt}
              loading="lazy"
              style={focus ? { objectPosition: focus } : undefined}
              className="absolute inset-0 h-full w-full object-cover transition duration-700 group-hover:scale-105"
            />
          ) : (
            <ServiceHeroMark mark={s.heroMark} />
          )}
          <div className="absolute inset-x-0 bottom-0 h-24 bg-gradient-to-t from-black/60 to-transparent" />
          <span
            lang="zh-Hans"
            className="absolute bottom-4 left-5 text-2xl font-semibold text-white drop-shadow-lg"
          >
            {s.cn}
          </span>
        </div>
        <div className="flex flex-1 flex-col p-7">
          <div className="flex flex-wrap items-center gap-2">
            <span className="rounded-full bg-amber-100 px-2.5 py-1 text-[11px] font-semibold uppercase tracking-wider text-amber-900 dark:bg-amber-950 dark:text-amber-300">
              {s.kicker}
            </span>
            <span className="rounded-full border border-zinc-200 px-2.5 py-1 text-[11px] font-medium text-zinc-500 dark:border-zinc-700">
              {SERVICE_RATE_LABEL}
            </span>
          </div>
          <h2 className="sb-display mt-4 text-3xl leading-tight">{s.title}</h2>
          <p className="mt-2 text-zinc-600 dark:text-zinc-400">{s.tagline}</p>
          <ul className="mt-5 space-y-1.5 border-t border-zinc-100 pt-4 text-sm text-zinc-600 dark:border-zinc-800 dark:text-zinc-400">
            {s.includes.slice(0, 3).map((line) => (
              <li key={line} className="flex gap-2">
                <span aria-hidden className="text-emerald-600 dark:text-emerald-400">✓</span>
                {line}
              </li>
            ))}
          </ul>
          <span className="mt-auto inline-flex items-center gap-1.5 pt-6 text-sm font-medium">
            See what’s included and request a quote
            <span aria-hidden className="transition group-hover:translate-x-0.5">→</span>
          </span>
        </div>
      </Link>
    </article>
  )
}

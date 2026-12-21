import type { Metadata } from 'next'
import Link from 'next/link'
import { notFound } from 'next/navigation'

import { ServiceHeroMark } from '@/components/ServiceHeroMark'
import { ServiceRequestForm } from '@/components/ServiceRequestForm'
import { focusFor } from '@/content/gallery'
import {
  getService,
  SERVICE_LENGTH_OPTIONS,
  SERVICE_RATE_FROM_USD,
  SERVICE_RATE_LABEL,
  SERVICE_RATE_NOTE,
  services,
} from '@/content/services'
import { getI18n } from '@/i18n/server'
import { DEFAULT_OG_IMAGE, isWhatsAppConfigured, siteUrl, WECHAT_ID } from '@/lib/config'

type Props = {
  params: Promise<{ slug: string }>
  searchParams: Promise<{ sent?: string }>
}

export function generateStaticParams() {
  return services.map((s) => ({ slug: s.slug }))
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  const { meta } = await getI18n()
  const service = getService(slug)
  if (!service) return {}

  const title = `${service.title} (${service.cn}) — Shenzhen Buddies`
  return {
    title,
    description: service.tagline,
    alternates: { canonical: `/services/${service.slug}` },
    // Unlisted until the guide signs off on the copy: reachable by link,
    // kept out of search and out of the sitemap.
    robots: { index: false, follow: false },
    openGraph: {
      locale: meta.ogLocale,
      title,
      description: service.tagline,
      url: `/services/${service.slug}`,
      images: [DEFAULT_OG_IMAGE],
    },
    twitter: {
      card: 'summary_large_image',
      title,
      description: service.tagline,
    },
  }
}

export default async function ServiceDetailPage({ params, searchParams }: Props) {
  const { slug } = await params
  const { sent } = await searchParams
  const { locale } = await getI18n()
  const service = getService(slug)
  if (!service) notFound()

  const photoFocus = service.photo ? focusFor(service.photo.src) : undefined
  const other = services.find((s) => s.slug !== service.slug)
  const base = siteUrl()

  const serviceJsonLd = {
    '@context': 'https://schema.org',
    '@type': 'Service',
    name: service.title,
    description: service.tagline,
    url: `${base}/services/${service.slug}`,
    ...(service.photo ? { image: `${base}${service.photo.src}` } : {}),
    areaServed: { '@type': 'City', name: 'Shenzhen' },
    provider: { '@type': 'Organization', name: 'Shenzhen Buddies', url: base },
    offers: {
      '@type': 'Offer',
      priceSpecification: {
        '@type': 'UnitPriceSpecification',
        minPrice: SERVICE_RATE_FROM_USD,
        priceCurrency: 'USD',
        unitCode: 'HUR',
      },
    },
  }

  return (
    // Services copy is English only for now; tell screen readers and
    // translation tools so when the rest of the page is another language.
    <main lang={locale === 'en' ? undefined : 'en'} className="flex flex-1 flex-col">
      {/* JSON.stringify does not escape HTML, so `<` is scrubbed to its
          unicode form to close the XSS vector. */}
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify(serviceJsonLd).replace(/</g, '\\u003c'),
        }}
      />

      {/* HERO */}
      <section className="sb-grain relative overflow-hidden border-b border-zinc-200 bg-zinc-950 dark:border-zinc-800">
        {service.photo ? (
          <>
            <div className="absolute inset-0 overflow-hidden">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={service.photo.src}
                alt={service.photo.alt}
                style={photoFocus ? { objectPosition: photoFocus } : undefined}
                className="sb-drift h-full w-full object-cover"
              />
            </div>
            <div className="absolute inset-0 bg-gradient-to-b from-black/50 via-black/60 to-black/90" />
          </>
        ) : (
          <ServiceHeroMark mark={service.heroMark} />
        )}
        <div className="relative mx-auto w-full max-w-4xl px-6 py-20 text-white sm:py-28">
          <Link
            href="/services"
            className="inline-flex items-center gap-1.5 text-xs font-medium uppercase tracking-wider text-white/70 transition hover:text-white"
          >
            <span aria-hidden>←</span>
            All business services
          </Link>

          <p className="mt-8 text-xs font-semibold uppercase tracking-[0.2em] text-white/70">
            {service.kicker}
          </p>
          <h1 className="sb-display mt-3 text-5xl leading-[1.05] drop-shadow-xl sm:text-7xl">
            {service.title}
          </h1>
          <p lang="zh-Hans" className="mt-2 text-2xl text-white/60 sm:text-3xl">
            {service.cn}
          </p>
          <p className="mt-6 max-w-2xl text-lg text-white/90">{service.tagline}</p>

          <div className="mt-8 flex flex-wrap gap-2 text-sm">
            <Pill>{SERVICE_RATE_LABEL}</Pill>
            <Pill>English ⇄ Mandarin</Pill>
            <Pill>You choose where</Pill>
            <Pill>No itinerary</Pill>
          </div>
        </div>
      </section>

      <div className="mx-auto grid w-full max-w-6xl gap-10 px-4 py-14 sm:px-6 lg:grid-cols-[minmax(0,1fr)_20rem] lg:gap-14">
        {/* MAIN COLUMN */}
        <div className="min-w-0">
          <p className="whitespace-pre-line text-lg leading-relaxed text-zinc-700 dark:text-zinc-300">
            {service.summary}
          </p>

          {/* INCLUDES / EXCLUDES */}
          <section className="mt-14 grid gap-6 sm:grid-cols-2">
            <div className="rounded-3xl border border-emerald-200 bg-emerald-50/50 p-6 dark:border-emerald-900/50 dark:bg-emerald-950/20">
              <h2 className="text-sm font-semibold uppercase tracking-wide text-emerald-800 dark:text-emerald-300">
                What’s included
              </h2>
              <ul className="mt-4 space-y-2.5 text-sm text-zinc-700 dark:text-zinc-300">
                {service.includes.map((line) => (
                  <li key={line} className="flex items-start gap-2.5">
                    <svg
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      strokeWidth="2.5"
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      aria-hidden
                      className="mt-0.5 h-4 w-4 shrink-0 text-emerald-600 dark:text-emerald-400"
                    >
                      <polyline points="20 6 9 17 4 12" />
                    </svg>
                    <span>{line}</span>
                  </li>
                ))}
              </ul>
            </div>

            <div className="rounded-3xl border border-zinc-200 bg-zinc-50/60 p-6 dark:border-zinc-800 dark:bg-zinc-950/40">
              <h2 className="text-sm font-semibold uppercase tracking-wide text-zinc-600 dark:text-zinc-400">
                Not included
              </h2>
              <ul className="mt-4 space-y-2.5 text-sm text-zinc-600 dark:text-zinc-400">
                {service.notIncluded.map((line) => (
                  <li key={line} className="flex items-start gap-2.5">
                    <svg
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      strokeWidth="2.5"
                      strokeLinecap="round"
                      aria-hidden
                      className="mt-0.5 h-4 w-4 shrink-0 text-zinc-400"
                    >
                      <path d="M18 6 6 18" />
                      <path d="m6 6 12 12" />
                    </svg>
                    <span>{line}</span>
                  </li>
                ))}
              </ul>
            </div>
          </section>

          {/* GOOD FOR */}
          <section className="mt-12">
            <h2 className="text-sm font-semibold uppercase tracking-wide text-zinc-500">
              Good for
            </h2>
            <ul className="mt-4 flex flex-wrap gap-2">
              {service.goodFor.map((who) => (
                <li
                  key={who}
                  className="rounded-full border border-zinc-200 bg-white px-3.5 py-1.5 text-sm text-zinc-700 dark:border-zinc-700 dark:bg-zinc-900 dark:text-zinc-300"
                >
                  {who}
                </li>
              ))}
            </ul>
          </section>

          {/* HOW IT WORKS */}
          <section className="mt-14">
            <h2 className="sb-display text-3xl">How it works</h2>
            <ol className="mt-6 grid gap-4 sm:grid-cols-2">
              {service.howItWorks.map((step, i) => (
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
          </section>

          {/* HONEST NOTE */}
          <section className="mt-12 overflow-hidden rounded-3xl border border-amber-200 bg-gradient-to-br from-amber-50 to-rose-50 p-7 dark:border-amber-900/40 dark:from-amber-950/20 dark:to-rose-950/20">
            <p className="text-xs font-semibold uppercase tracking-[0.18em] text-amber-800 dark:text-amber-300">
              Good to know
            </p>
            <p className="mt-3 text-base leading-relaxed text-zinc-800 dark:text-zinc-200">
              <strong className="font-semibold">A bilingual local, not an agency.</strong>{' '}
              Your buddy speaks English and Mandarin and knows how things work
              here, but is not a certified interpreter, a sourcing agent or a
              quality inspector. You make the decisions and deal with the
              seller directly; your buddy makes sure you understand each other.
            </p>
          </section>

          {/* FAQ */}
          <section className="mt-14">
            <h2 className="sb-display text-3xl">Questions</h2>
            <div className="mt-6 divide-y divide-zinc-200 border-y border-zinc-200 dark:divide-zinc-800 dark:border-zinc-800">
              {service.faq.map((item) => (
                <details key={item.q} className="group py-4">
                  <summary className="flex cursor-pointer list-none items-center justify-between gap-4 font-medium">
                    {item.q}
                    <span
                      aria-hidden
                      className="text-zinc-400 transition group-open:rotate-45"
                    >
                      +
                    </span>
                  </summary>
                  <p className="mt-3 text-sm leading-relaxed text-zinc-600 dark:text-zinc-400">
                    {item.a}
                  </p>
                </details>
              ))}
            </div>
          </section>

          {/* REQUEST */}
          <section id="request" className="mt-14 scroll-mt-24">
            {sent ? (
              <div className="rounded-3xl border border-emerald-200 bg-emerald-50/50 p-7 dark:border-emerald-900/50 dark:bg-emerald-950/20">
                <h2 className="sb-display text-3xl">Request sent!</h2>
                <p className="mt-3 text-zinc-700 dark:text-zinc-300">
                  Your buddy will reply on the contact you gave with a quote.
                  Nothing is booked or charged until you agree to it.
                </p>
                <p className="mt-5 text-sm font-medium">Want a faster reply? Message us directly:</p>
                <div className="mt-3 flex flex-wrap gap-2">
                  {isWhatsAppConfigured() && (
                    <a
                      href="/whatsapp"
                      target="_blank"
                      rel="noopener noreferrer nofollow"
                      className="inline-flex items-center rounded-full border border-zinc-300 px-4 py-2 text-sm font-medium transition hover:bg-zinc-100 dark:border-zinc-700 dark:hover:bg-zinc-800"
                    >
                      WhatsApp
                    </a>
                  )}
                  <Link
                    href="/contact#wechat"
                    className="inline-flex items-center rounded-full border border-zinc-300 px-4 py-2 text-sm font-medium transition hover:bg-zinc-100 dark:border-zinc-700 dark:hover:bg-zinc-800"
                  >
                    WeChat: {WECHAT_ID}
                  </Link>
                </div>
              </div>
            ) : (
              <>
                <h2 className="sb-display text-3xl">Request a quote</h2>
                <p className="mt-3 text-zinc-600 dark:text-zinc-400">
                  No account needed. Tell us what you have in mind and your
                  buddy replies with a price. The more you tell us, the more
                  accurate the quote.
                </p>
                <div className="mt-5 rounded-2xl border border-dashed border-zinc-300 px-5 py-4 text-sm dark:border-zinc-700">
                  <p className="font-medium">A useful request mentions:</p>
                  <ul className="mt-2 list-disc space-y-1 pl-5 text-zinc-600 dark:text-zinc-400">
                    {service.whatToInclude.map((line) => (
                      <li key={line}>{line}</li>
                    ))}
                  </ul>
                </div>
                <div className="mt-8">
                  <ServiceRequestForm
                    serviceSlug={service.slug}
                    serviceTitle={service.title}
                    locationLabel={service.form.locationLabel}
                    locationPlaceholder={service.form.locationPlaceholder}
                    productPlaceholder={service.form.productPlaceholder}
                    lengthOptions={SERVICE_LENGTH_OPTIONS}
                  />
                </div>
              </>
            )}
          </section>
        </div>

        {/* PRICING RAIL */}
        <aside className="lg:sticky lg:top-20 lg:self-start">
          <div className="rounded-3xl border border-zinc-200 bg-white p-6 shadow-xl shadow-black/5 dark:border-zinc-800 dark:bg-zinc-900">
            <p className="text-xs font-semibold uppercase tracking-wide text-zinc-500">
              Price
            </p>
            <p className="mt-1 text-4xl font-semibold tracking-tight">
              US${SERVICE_RATE_FROM_USD}
              <span className="text-base font-normal text-zinc-500"> / hour</span>
            </p>
            <p className="mt-1 text-xs text-zinc-500">
              From · {SERVICE_RATE_NOTE.toLowerCase()}
            </p>

            <dl className="mt-6 space-y-3 border-t border-zinc-100 pt-5 text-sm dark:border-zinc-800">
              <Row label="Where">{service.where}</Row>
              <Row label="Language">English ⇄ Mandarin</Row>
              <Row label="Length">Up to you</Row>
              <Row label="Booking">Request, then quote</Row>
            </dl>

            <a
              href="#request"
              className="mt-6 block w-full rounded-full bg-zinc-900 px-6 py-3.5 text-center text-sm font-medium text-white shadow-lg shadow-black/10 transition hover:bg-zinc-700 dark:bg-white dark:text-zinc-900 dark:hover:bg-zinc-200"
            >
              Request a quote
            </a>
            <p className="mt-3 text-center text-xs leading-relaxed text-zinc-500">
              {service.pricingNote}
            </p>
            <p className="mt-2 text-center text-xs leading-relaxed text-zinc-500">
              Nothing is paid on this website.
            </p>
          </div>

          {other && (
            <Link
              href={`/services/${other.slug}`}
              className="mt-4 block rounded-3xl border border-zinc-200 p-5 text-sm transition hover:border-zinc-300 hover:bg-zinc-50 dark:border-zinc-800 dark:hover:border-zinc-700 dark:hover:bg-zinc-900"
            >
              <span className="text-xs font-semibold uppercase tracking-wide text-zinc-500">
                Also available
              </span>
              <span className="mt-1 block font-semibold">{other.title}</span>
              <span className="mt-1 block text-zinc-600 dark:text-zinc-400">{other.tagline}</span>
            </Link>
          )}
        </aside>
      </div>
    </main>
  )
}

function Pill({ children }: { children: React.ReactNode }) {
  return (
    <span className="rounded-full border border-white/25 bg-white/10 px-4 py-1.5 backdrop-blur">
      {children}
    </span>
  )
}

function Row({
  label,
  children,
}: {
  label: string
  children: React.ReactNode
}) {
  return (
    <div className="flex gap-3">
      <dt className="w-24 shrink-0 text-zinc-500">{label}</dt>
      <dd className="min-w-0 flex-1 text-zinc-800 dark:text-zinc-200">
        {children}
      </dd>
    </div>
  )
}

import Link from 'next/link'

import { ServiceHeroMark } from '@/components/ServiceHeroMark'
import { focusFor } from '@/content/gallery'
import { SERVICE_RATE_LABEL, type BusinessService } from '@/content/services'

// A business service as a card, linking to /services/<slug>. Shared by the
// /services index and the homepage's Business Services section.
//
// The copy is English only (see src/content/services.ts), so `lang` lets a
// caller on another locale mark the whole card as English. `headingLevel`
// keeps the outline right: an h2 on /services, an h3 under the homepage
// section's own h2.
export function ServiceCard({
  service: s,
  lang,
  headingLevel = 'h2',
}: {
  service: BusinessService
  lang?: string
  headingLevel?: 'h2' | 'h3'
}) {
  const focus = s.photo ? focusFor(s.photo.src) : undefined
  const Heading = headingLevel
  return (
    <article
      lang={lang}
      className="sb-lift group flex h-full flex-col overflow-hidden rounded-3xl border border-zinc-200 bg-white shadow-sm hover:shadow-2xl dark:border-zinc-800 dark:bg-zinc-900"
    >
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
          <Heading className="sb-display mt-4 text-3xl leading-tight">{s.title}</Heading>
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

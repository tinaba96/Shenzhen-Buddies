import Link from 'next/link'
import { Avatar } from '@/components/Avatar'
import { StarRating } from '@/components/StarRating'
import { fill } from '@/i18n'
import { getI18n } from '@/i18n/server'
import { officialGuideId } from '@/lib/config'
import type { LatestReview } from '@/lib/latest-reviews'

// Review cards plus a link to all of them on the guide's profile. Long
// reviews are cut off after a few lines; the profile has the full text.
export async function ReviewCards({ reviews }: { reviews: LatestReview[] }) {
  const { locale, t, meta } = await getI18n()
  const guideId = officialGuideId()
  return (
    <>
      <ul className="mt-12 flex flex-wrap justify-center gap-6 text-left">
        {reviews.map((r) => {
          const name = r.name ?? t.buddy.traveler
          return (
            <li
              key={r.id}
              className="flex w-full flex-col rounded-2xl border border-zinc-200 bg-white p-6 shadow-sm md:max-w-sm md:flex-1 dark:border-zinc-800 dark:bg-zinc-900"
            >
              <div className="flex items-center gap-3">
                <Avatar src={r.avatarUrl} name={name} size={40} className="object-cover" />
                <div className="min-w-0">
                  <p className="truncate font-medium">{name}</p>
                  <p className="text-xs text-zinc-500">
                    {new Date(r.createdAt).toLocaleDateString(meta.intlLocale)}
                  </p>
                </div>
              </div>
              <div className="mt-4 flex items-center gap-2">
                {r.thumb && (
                  <span
                    role="img"
                    aria-label={r.thumb === 'up' ? t.stars.thumbUp : t.stars.thumbDown}
                  >
                    {r.thumb === 'up' ? '👍' : '👎'}
                  </span>
                )}
                {r.stars != null && (
                  <StarRating
                    value={r.stars}
                    size={14}
                    label={fill(t.stars.outOf, { value: r.stars.toFixed(1) }, locale)}
                  />
                )}
              </div>
              <p className="mt-3 line-clamp-6 whitespace-pre-wrap break-words text-sm leading-relaxed text-zinc-700 dark:text-zinc-300">
                {r.body}
              </p>
            </li>
          )
        })}
      </ul>
      {guideId && (
        <Link
          href={`/u/${guideId}`}
          className="mt-8 inline-block text-sm font-medium underline underline-offset-4 hover:no-underline"
        >
          {t.home.testimonials.cta}
        </Link>
      )}
    </>
  )
}

import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import { isDraftToken } from './access'
import { DraftForm } from './DraftForm'

// Unlisted draft form, for people we send the link to. Any other /f/<token>
// is a 404. The page is not linked anywhere, not in the sitemap and
// noindexed. It is deliberately NOT listed in robots.txt, because a Disallow
// line there would point anyone reading robots.txt at it.
export const metadata: Metadata = {
  title: 'Draft',
  robots: { index: false, follow: false },
}

export default async function DraftPage({
  params,
}: {
  params: Promise<{ token: string }>
}) {
  const { token } = await params
  if (!isDraftToken(token)) notFound()

  return (
    <main className="flex flex-1 flex-col">
      <section className="mx-auto w-full max-w-xl px-6 py-16 sm:py-24">
        <p className="text-xs font-medium uppercase tracking-wider text-zinc-500">Draft</p>
        <h1 className="sb-display mt-2 text-3xl sm:text-4xl">Send us a message</h1>
        <p className="mt-3 text-zinc-600 dark:text-zinc-400">
          Tell us what you have in mind and we will get back to you.
        </p>
        <div className="mt-10">
          <DraftForm token={token} />
        </div>
      </section>
    </main>
  )
}

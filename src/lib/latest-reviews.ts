import { avatarPublicUrl } from '@/lib/avatars'
import { officialGuideId } from '@/lib/config'
import { createSupabaseAdminClient } from '@/lib/supabase/admin'

export type LatestReview = {
  id: string
  // null when the reviewer's profile is private: the card says "Traveler".
  name: string | null
  avatarUrl: string | null
  stars: number | null
  thumb: 'up' | 'down' | null
  body: string
  createdAt: string
}

type Row = {
  id: string
  reviewer_id: string | null
  guest_name: string | null
  guest_avatar_path: string | null
  stars: number | null
  thumb: 'up' | 'down' | null
  body: string
  created_at: string
}

type Reviewer = {
  id: string
  display_name: string
  avatar_path: string | null
  updated_at: string
}

// A slow database costs the page its reviews, not its load time.
const TIMEOUT_MS = 3000

// The official guide's newest written reviews, for the homepage and /welcome.
// Newest first and nothing else: no filter on the rating, so the pages can say
// these are simply the latest. Any failure returns an empty list and the
// section is left out — a marketing page must not go down with the database.
export async function latestReviews(limit = 3): Promise<LatestReview[]> {
  const guideId = officialGuideId()
  if (!guideId) return []
  try {
    // Service role, because RLS only shows reviews to signed-in users. The
    // same reviews are already public on the guide's profile (/u/[id]).
    const admin = createSupabaseAdminClient()
    const signal = AbortSignal.timeout(TIMEOUT_MS)

    // /u/[id] hides a private profile from visitors, reviews included.
    const { data: guide, error: guideError } = await admin
      .from('profiles')
      .select('id')
      .eq('id', guideId)
      .eq('role', 'guide')
      .eq('visibility', 'public')
      .abortSignal(signal)
      .maybeSingle<{ id: string }>()
    if (guideError) throw guideError
    if (!guide) return []

    const { data, error } = await admin
      .from('reviews')
      .select('id, reviewer_id, guest_name, guest_avatar_path, stars, thumb, body, created_at')
      .eq('reviewee_id', guideId)
      .not('body', 'is', null)
      .neq('body', '')
      .order('created_at', { ascending: false })
      .limit(limit)
      .abortSignal(signal)
      .returns<Row[]>()
    if (error) throw error

    const ids = data.flatMap((r) => (r.reviewer_id ? [r.reviewer_id] : []))
    const reviewers = new Map<string, Reviewer>()
    if (ids.length > 0) {
      // Service role skips RLS, so private profiles are filtered out here.
      const { data: profiles, error: profilesError } = await admin
        .from('profiles')
        .select('id, display_name, avatar_path, updated_at')
        .in('id', ids)
        .eq('visibility', 'public')
        .abortSignal(signal)
        .returns<Reviewer[]>()
      if (profilesError) throw profilesError
      for (const p of profiles) reviewers.set(p.id, p)
    }

    return data.map((r) => {
      const reviewer = r.reviewer_id ? reviewers.get(r.reviewer_id) : undefined
      return {
        id: r.id,
        name: reviewer?.display_name ?? r.guest_name,
        avatarUrl: reviewer
          ? avatarPublicUrl(reviewer.avatar_path, reviewer.updated_at)
          : avatarPublicUrl(r.guest_avatar_path),
        stars: r.stars,
        thumb: r.thumb,
        body: r.body,
        createdAt: r.created_at,
      }
    })
  } catch (error) {
    console.error('Latest reviews could not be loaded:', error)
    return []
  }
}

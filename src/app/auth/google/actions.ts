'use server'

import { headers } from 'next/headers'
import { redirect } from 'next/navigation'
import { siteUrl } from '@/lib/config'
import { nextParam, safeNextPath } from '@/lib/redirects'
import { createSupabaseServerClient } from '@/lib/supabase/server'

// "Continue with Google", shared by /login and /signup. A first Google sign-in
// creates the account, so the two pages need no separate handling.
//
// signInWithOAuth only builds Google's consent URL. With @supabase/ssr it uses
// PKCE, so it also stores a code verifier in a cookie, and /auth/callback needs
// that cookie to finish the sign-in.
export async function continueWithGoogle(formData: FormData) {
  const next = safeNextPath(String(formData.get('next') ?? ''))
  // Which page to send the visitor back to if this fails before reaching Google.
  const from = formData.get('from') === 'signup' ? '/signup' : '/login'

  // The callback has to come back to the origin that set the verifier cookie,
  // or the code exchange fails. So the callback uses the origin the form was
  // posted from (localhost in dev, a preview deploy, or production) rather
  // than siteUrl(), which is the production domain everywhere. Next.js checks
  // that Origin matches Host before running a server action, so a forged value
  // never gets this far. The fallback covers clients that send no Origin header.
  const origin = (await headers()).get('origin') ?? siteUrl()
  const callback = new URL('/auth/callback', origin)
  if (next) callback.searchParams.set('next', next)

  const supabase = await createSupabaseServerClient()
  const { data, error } = await supabase.auth.signInWithOAuth({
    provider: 'google',
    options: { redirectTo: callback.toString() },
  })

  if (error || !data.url) {
    redirect(`${from}?error=oauth${nextParam(next)}`)
  }

  redirect(data.url)
}

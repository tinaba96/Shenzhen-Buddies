import { type NextRequest, NextResponse } from 'next/server'
import { nextParam, safeNextPath } from '@/lib/redirects'
import { createSupabaseServerClient } from '@/lib/supabase/server'

// Google (through Supabase) sends the visitor here after they approve or
// cancel. The code is exchanged for a session using the PKCE verifier cookie
// that continueWithGoogle set. If the visitor cancels, Google sends ?error=
// and no code; that is sent back to /login as the generic `oauth` error code.
export async function GET(request: NextRequest) {
  const { searchParams } = new URL(request.url)
  const code = searchParams.get('code')
  // Only allow same-origin relative paths to defend against open-redirect.
  const next = safeNextPath(searchParams.get('next'))

  if (code) {
    const supabase = await createSupabaseServerClient()
    const { error } = await supabase.auth.exchangeCodeForSession(code)
    if (!error) {
      return NextResponse.redirect(new URL(next ?? '/profile', request.url))
    }
  }

  return NextResponse.redirect(
    new URL(`/login?error=oauth${nextParam(next)}`, request.url),
  )
}

import { createHash, timingSafeEqual } from 'node:crypto'

// The repo is public, so the secret URL segment itself must never be in the
// source. Only its SHA-256 is stored; the page and the form action both hash
// whatever token they are given and compare. To rotate the link, generate a
// new random token and replace this hash.
const TOKEN_SHA256 = 'ac5b3fe37e2374a34f192428b0492faacd6e1a34a5c6dc7d28386149800a320f'

export function isDraftToken(token: string): boolean {
  if (!/^[0-9a-f]{32}$/.test(token)) return false
  const given = createHash('sha256').update(token).digest()
  return timingSafeEqual(given, Buffer.from(TOKEN_SHA256, 'hex'))
}

// The business services: a bilingual local who goes with a client to a
// factory or a market they have already chosen. Same typed-module pattern as
// src/content/packages.ts — the content ships with the code, the type is the
// schema, and assertServicesValid() runs at module load so a broken entry
// fails `npm run build` instead of production.
//
// NOT TOURS. There is no itinerary (the client picks where to go), no online
// checkout and no slot: a visitor sends a request, the guide replies with a
// quote. That is why these do not live in TourPackage, which requires
// itineraries and prices itself from the booking engine.
//
// PRICE. Display-only and quoted per request. It is deliberately separate from
// the tour checkout (CAD, HOURLY_RATE_CENTS in lib/booking) and from the
// FREE_TOURS pilot: nothing here is charged on the site.
//
// ENGLISH ONLY. The site's Dictionary type requires every key in every
// locale, so this copy stays out of the dictionaries until it has real
// translations. Pages render it with lang="en" for other locales.
//
// HONESTY. The guide is a bilingual local, not a certified or licensed
// interpreter, and we have no factory relationships of our own. Copy here
// must not suggest otherwise — no invented factories, vendors, numbers or
// testimonials.
//
// PHOTO RULE — same as packages.ts: a `photo` must be one of the founder's
// own photographs from /public/gallery and must actually show the thing the
// service is about. A service without one falls back to a typographic
// treatment rather than borrowing a picture of somewhere else.

export const SERVICE_RATE_FROM_USD = 25

// "From US$25 / hour". USD on purpose, and written out with the country
// prefix so nobody reads a bare "$" as their own dollar.
export const SERVICE_RATE_LABEL = `From US$${SERVICE_RATE_FROM_USD} / hour`
export const SERVICE_RATE_NOTE = 'Final quote depends on your request'

export type ServiceStep = { title: string; body: string }
export type ServiceFaq = { q: string; a: string }

export type BusinessService = {
  // Stable kebab id. It is the URL (/services/<slug>) and the value the
  // request form posts, so renaming one breaks live links and open forms.
  slug: string
  title: string
  // The Chinese name of the service, shown as a subtitle. Handy to show a
  // factory or vendor what the visitor has booked.
  cn: string
  kicker: string
  tagline: string
  summary: string
  // Absent when no photograph in the library genuinely fits (PHOTO RULE).
  photo?: { src: string; alt: string }
  // One line for the "Where" row of the price box.
  where: string
  // Big faint characters behind the hero when there is no photo.
  heroMark: string
  includes: string[]
  notIncluded: string[]
  goodFor: string[]
  howItWorks: ServiceStep[]
  // What a useful request mentions, so the guide can quote without a round
  // of follow-up questions.
  whatToInclude: string[]
  pricingNote: string
  faq: ServiceFaq[]
  // Per-service wording for the request form's place and product fields.
  form: {
    locationLabel: string
    locationPlaceholder: string
    productPlaceholder: string
  }
}

const NOT_AN_INTERPRETER: ServiceFaq = {
  q: 'Is Bryan a certified interpreter?',
  a: 'No. Bryan is a local who speaks English and Mandarin, not a certified or court interpreter. That is a good fit for a visit, a negotiation and everyday questions. For contracts or anything legally binding, please use a certified translator.',
}

const HOW_TO_PAY: ServiceFaq = {
  q: 'How do I pay?',
  a: 'Not on this website. Bryan explains how payment works when sending your quote, and you only agree once you have seen the price.',
}

const NO_CUT: ServiceFaq = {
  q: 'Do you take a cut of what I buy?',
  a: 'No. You pay for Bryan’s time and that is all. You deal with the factory or the vendor directly, and nothing you buy passes through us.',
}

export const services: BusinessService[] = [
  {
    slug: 'factory-visit',
    title: 'Factory Visit',
    cn: '工厂考察陪同',
    kicker: 'Business service',
    tagline:
      'You found the factory. Bring a local who speaks both languages to the meeting.',
    summary:
      'You already have a factory to visit: a supplier you found online, a contact from a trade fair, a friend’s recommendation. Bryan comes along for the visit, translates on the factory floor and in the meeting room, and helps you ask the questions that are easy to skip. Bryan also helps you make sense of the prices you are quoted and push back where it makes sense.\n\nThis is not a sourcing agency, and we have no factories of our own to recommend. You bring the contact. We help you get more out of the visit.',
    photo: {
      src: '/gallery/factory-prototype-workbench.webp',
      alt: 'A hardware prototype opened up on a workbench, its circuit board and ports exposed among tools and camera modules',
    },
    where: 'A factory you already have',
    heroMark: '工厂',
    includes: [
      'A local who speaks English and Mandarin, with you for the hours you book',
      'Spoken translation on the factory tour and in the meeting',
      'Help preparing your questions: price, minimum order, lead time, samples, payment terms',
      'A second opinion on the prices and terms you are offered',
      'Help negotiating price, quantities and samples. You make the final call',
      'A quick run-through afterwards of what was said and what to follow up on',
    ],
    notIncluded: [
      'Finding or vetting factories. You bring your own contact',
      'Booking the visit. You confirm the appointment with the factory',
      'Transport to and from the factory (your quote says how travel is handled)',
      'Certified, legal or contract translation',
      'Quality inspection, factory audits or certification',
      'Purchases, deposits, shipping, customs and logistics',
      'Meals and drinks',
    ],
    goodFor: [
      '📦 First-time importers',
      '🛒 Small online sellers and shop owners',
      '💼 Business travellers with a day to spare in Shenzhen',
      '🔧 Founders checking a supplier before a first order',
    ],
    howItWorks: [
      {
        title: 'Send a request',
        body: 'Tell us about the factory, where it is, what you want made, your dates and roughly how long you need.',
      },
      {
        title: 'Get a quote',
        body: 'Bryan replies on the contact you gave with a price for your visit. It depends on the length, the distance and how technical the meeting will be.',
      },
      {
        title: 'Confirm',
        body: 'Agree the price, the time and where to meet. You arrange the appointment with the factory.',
      },
      {
        title: 'Go together',
        body: 'Meet up, visit the factory, and Bryan stays with you from the gate to the end of the meeting.',
      },
    ],
    whatToInclude: [
      'The factory’s name and the city or district it is in',
      'What the factory makes, and what you want from it',
      'Your dates, and how many hours you expect to need',
      'Your line of work, for example online seller, retailer or product designer',
      'Anything you already have: quoted prices, minimum order, samples',
    ],
    pricingNote:
      'From US$25 an hour. Your final quote depends on how long you need, how far away the factory is and how technical the conversation will be.',
    faq: [
      NOT_AN_INTERPRETER,
      {
        q: 'Can you find a factory for me?',
        a: 'Not at the moment. This service is for people who already have a factory to visit. If you are still looking, Market Sourcing may suit you better: go to a market, see what is out there and talk to the vendors.',
      },
      {
        q: 'What if the factory is outside Shenzhen?',
        a: 'Tell us where it is in your request. Your quote will say whether we can go and how the travel time is counted.',
      },
      NO_CUT,
      HOW_TO_PAY,
    ],
    form: {
      locationLabel: 'Factory name and location',
      locationPlaceholder: 'e.g. factory name, Bao’an District, Shenzhen',
      productPlaceholder: 'e.g. silicone kitchenware, PCB assembly',
    },
  },
  {
    slug: 'market-sourcing',
    title: 'Market Sourcing',
    cn: '市场采购陪同',
    kicker: 'Business service',
    tagline:
      'Go round the wholesale markets with someone who can ask the vendors what you actually want to know.',
    summary:
      'Huaqiangbei and Shenzhen’s wholesale markets are full of things to buy, run by vendors who mostly speak Chinese. A lot of foreign buyers end up pointing at a calculator, unsure what a product does, which part it uses, or whether the price is fair.\n\nYou choose the market. Bryan comes along, asks the vendors your questions about price, specs, what a product or part does, minimum quantities and samples, and translates the answers so you can ask more. Bryan helps you compare stalls and negotiate. There is no set route: you decide where to go and how long to stay.',
    photo: {
      src: '/gallery/huaqiangbei-bluetooth-stalls.webp',
      alt: 'Shoppers at the electronics stalls inside a Huaqiangbei mall, under signs for Bluetooth OEM and phone screen protectors',
    },
    where: 'A market you choose',
    heroMark: '市场',
    includes: [
      'A local who speaks English and Mandarin, with you for the hours you book',
      'Asking vendors about prices, specs, minimum quantities and what a product or part does',
      'Translating the answers on the spot, so you can ask follow-up questions',
      'Comparing prices between stalls, and a second opinion on whether a price is fair',
      'Help negotiating price, quantities and samples. You make the final call',
      'Finding the buildings and floors you want to visit',
    ],
    notIncluded: [
      'Choosing the market for you. You tell us where you want to go',
      'Your purchases. You pay vendors directly',
      'Shipping, customs and logistics',
      'Testing products or checking whether parts are genuine',
      'Certified, legal or contract translation',
      'Transport, meals and drinks',
    ],
    goodFor: [
      '🔌 Hardware makers and engineers',
      '🛒 Small online sellers and shop owners',
      '📦 First-time importers',
      '💼 Business travellers with a few free hours',
    ],
    howItWorks: [
      {
        title: 'Send a request',
        body: 'Tell us which market you want to go to, what you are looking for, your dates and roughly how long you need.',
      },
      {
        title: 'Get a quote',
        body: 'Bryan replies on the contact you gave with a price for your visit, based mostly on how many hours you need.',
      },
      {
        title: 'Confirm',
        body: 'Agree the price, the time and where to meet.',
      },
      {
        title: 'Go together',
        body: 'Meet up and work through the market at your own pace. Bryan talks to the vendors with you the whole time.',
      },
    ],
    whatToInclude: [
      'Which market or building you want to visit, and the area it is in',
      'What you are looking for: components, phone accessories, lighting, toys…',
      'Your line of work, for example engineer, online seller or retailer',
      'Your dates, and how many hours you expect to need',
      'Part numbers or target prices, if you have them (photos can follow by message)',
    ],
    pricingNote:
      'From US$25 an hour. Your final quote depends mostly on how long you need and how much ground you want to cover.',
    faq: [
      NOT_AN_INTERPRETER,
      {
        q: 'Which markets can we go to?',
        a: 'The one you choose. Huaqiangbei’s electronics malls are the best known, and there are wholesale markets for things like clothing, accessories and homeware too. Name the market and the area in your request.',
      },
      {
        q: 'Can you tell me whether a part is genuine?',
        a: 'No. Bryan can ask the vendor and translate the answer, but cannot test or certify anything. If it matters, buy samples and test them yourself before you order more.',
      },
      {
        q: 'Is this the same as the Huaqiangbei tour?',
        a: 'No. The tour is a walk round the market for visitors. Market Sourcing is for buying: you set the route, and the time goes on the stalls you care about and the vendors you want to talk to.',
      },
      NO_CUT,
      HOW_TO_PAY,
    ],
    form: {
      locationLabel: 'Market or building, and area',
      locationPlaceholder: 'e.g. an electronics mall in Huaqiangbei, Futian',
      productPlaceholder: 'e.g. LED strips, phone accessories, sensors',
    },
  },
]

export function getService(slug: string): BusinessService | undefined {
  return services.find((s) => s.slug === slug)
}

// The "expected length" choices on the request form. A rough guess is all
// the guide needs to quote; 'full' covers a day or more.
export const SERVICE_LENGTH_OPTIONS: ReadonlyArray<{ value: string; label: string }> = [
  { value: '', label: 'Not sure yet' },
  ...[1, 2, 3, 4, 5, 6, 7, 8].map((n) => ({
    value: String(n),
    label: n === 1 ? '1 hour' : `${n} hours`,
  })),
  { value: 'full', label: 'A full day or longer' },
]

export function serviceLengthLabel(value: string): string | undefined {
  return SERVICE_LENGTH_OPTIONS.find((o) => o.value === value)?.label
}

// ---------------------------------------------------------------------------
// Invariants
// ---------------------------------------------------------------------------

function fail(slug: string, problem: string): never {
  throw new Error(`services: "${slug}" ${problem}`)
}

export function assertServicesValid(
  all: readonly BusinessService[] = services,
): void {
  const seen = new Set<string>()
  for (const s of all) {
    const { slug } = s
    if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug)) {
      fail(slug, 'is not a valid kebab-case slug')
    }
    if (seen.has(slug)) fail(slug, 'has a duplicate slug')
    seen.add(slug)

    for (const key of ['title', 'cn', 'kicker', 'tagline', 'summary', 'where', 'heroMark', 'pricingNote'] as const) {
      if (!s[key].trim()) fail(slug, `has an empty ${key}`)
    }

    if (s.photo) {
      if (!s.photo.src.startsWith('/gallery/') || !s.photo.src.endsWith('.webp')) {
        fail(slug, `points at "${s.photo.src}"; service photos come from the /public/gallery library`)
      }
      if (!s.photo.alt.trim()) fail(slug, 'has an empty alt text')
    }

    // Same rule as the tours: what is not included is what stops a few
    // hours of help being mistaken for an agency that handles everything.
    if (s.includes.length === 0) fail(slug, 'lists nothing under includes')
    if (s.notIncluded.length === 0) {
      fail(slug, 'lists nothing under notIncluded — every service has to say what it is not')
    }
    if (s.goodFor.length === 0) fail(slug, 'lists nobody under goodFor')
    if (s.howItWorks.length < 3) fail(slug, 'needs at least 3 howItWorks steps')
    if (s.whatToInclude.length === 0) fail(slug, 'lists nothing under whatToInclude')
    if (s.faq.length === 0) fail(slug, 'has no FAQ')
  }
}

assertServicesValid()

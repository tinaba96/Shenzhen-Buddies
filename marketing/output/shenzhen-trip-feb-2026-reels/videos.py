"""36 short videos from the founders' Feb 2026 trip (Shenzhen + a Hong Kong day).

Facts used on screen were checked against each file's GPS + timestamp:
- Feb 15 2026 (evening): flew in from Kansai (KIX) to Shenzhen Bao'an airport.
- Feb 16 2026 = Lunar New Year's Eve: Sea World, Shekou (Nanshan) from ~15:20 to dark.
- Feb 17 2026 = Lunar New Year (Year of the Horse): Luohu self-driving minibus,
  Futian, Shenzhen Bay waterfront at night.
- Feb 18 2026: street snacks by Luohu, crossed into Hong Kong (MTR), cha chaan teng
  in Tsim Sha Tsui, Star Ferry TST -> Wan Chai (ticket), Golden Bauhinia Square,
  Lunar New Year fireworks over Victoria Harbour (~20:05, seen from TST by the Space Museum).
Left out on purpose: passport, chat screenshot, receipts, TV broadcast clips (copyright),
the luggage clip, capsule toys showing licensed characters, close-up bystander-crowd clip.
"""
from engine import P, V, G, C, L

def p(n):
    return n if n.startswith(('IMG', 'DM')) else f'IMG_{n}'

def ph(n, t, motion='in', layers=(), **kw):
    return P(p(n), t, motion, layers, **kw)

def vd(n, ss, t, layers=(), **kw):
    return V(p(n), ss, t, layers, **kw)

def hide(item):
    return item.replace('class="', 'class="h ', 1)

def stage(items, pos='top', at=0.12, step=0.25, anim='up', scrim=True, wrap_cls=''):
    """Reveal items one after another; hidden siblings keep layout identical."""
    sc = {'top': '<div class="scrim-top"></div>', 'bot': '<div class="scrim-bot"></div>',
          'mid': '<div class="scrim-all"></div>'}.get(pos, '') if scrim else ''
    out = []
    for i in range(len(items)):
        inner = ''.join(it if j == i else hide(it) for j, it in enumerate(items))
        out.append(L((sc if i == 0 else '') + f'<div class="{pos} {wrap_cls}">{inner}</div>', at + i * step, anim))
    return out

def title(h1=None, sub=None, kick=None, pos='top', **kw):
    items = []
    if kick: items.append(f'<div class="kick"><span class="dot"></span>{kick}</div>')
    if h1: items.append(f'<h1 class="">{h1}</h1>')
    if sub: items.append(f'<p class="sub">{sub}</p>')
    return stage(items, pos, **kw)

def boxes(lines, pos='top', sub=None, **kw):
    """TikTok-style highlighted caption boxes, one line at a time."""
    items = [f'<h1 class=""><span class="box {c}">{t}</span></h1>' for t, c in lines]
    if sub: items.append(f'<p class="sub">{sub}</p>')
    return stage(items, pos, step=kw.pop('step', 0.3), **kw)

def end_layers(lead, sub_tag='Local buddies · free during our pilot', cta='Link in bio ↗'):
    lead_h = f'<p class="lead">{lead}</p>'
    rest = (f'<div class=""><div class="brand">Shenzhen Buddies</div><div class="tag">{sub_tag}</div>'
            f'<div class="cta">{cta}</div><div class="url">shenzhen-buddies.com</div></div>')
    return [L(f'<div class="scrim-all"></div><div class="end"><div>{lead_h}{hide(rest)}</div></div>', 0.2, 'up', out=False),
            L(f'<div class="end"><div>{hide(lead_h)}{rest}</div></div>', 1.0, 'up', out=False)]

def END(lead, bg='2543', t=3.6, kind='p', ss=0, **kw):
    ly = end_layers(lead, **kw)
    if kind == 'v':
        return vd(bg, ss, t, ly, blur=24, vol=0.4)
    return ph(bg, t, 'in', ly, blur=24, z=1.08)

def stamp(date):
    return L(f'<div class="rec"><i></i>REC</div><div class="stamp">{date}</div>', 0.0, 'fade', out=False)

def sticker(text, cls='', pos='bot', at=0.25, rot=-4):
    return L(f'<div class="{pos}"><span class="sticker {cls}" style="transform:rotate({rot}deg)">{text}</span></div>', at, 'drop')

def bubbles(msgs, start=0.2, gap=1.1):
    """iMessage-style thread; each message pops in. msgs = [(who, text)]."""
    items = []
    for who, text in msgs:
        if who == 'me':
            items.append(f'<div class="bubble me">{text}</div>')
        else:
            items.append(f'<div class=""><div class="who">Your Shenzhen buddy</div><div class="bubble them">{text}</div></div>')
    out = []
    for i in range(len(items)):
        inner = ''.join(it if j == i else hide(it) for j, it in enumerate(items))
        out.append(L(('<div class="scrim-all" style="background:rgba(0,0,0,.35)"></div>' if i == 0 else '') +
                     f'<div class="mid" style="right:130px">{inner}</div>', start + i * gap, 'up', out=True))
    return out

def rating(name, n, sub=''):
    bars = ''.join(f'<b class="{"on" if i < n else ""}"></b>' for i in range(5))
    items = [f'<h1 class="" style="font-size:96px">{name}</h1>', f'<div class=""><div class="rate">{bars}</div><p class="sub">{sub}</p></div>']
    return stage(items, 'bot', step=0.45)

TAGS = '#Shenzhen #ShenzhenTravel #ChinaTravel #VisitChina #ShenzhenBuddies'
FOOT = '\n\nFree 2–3 hour experiences with a local while we pilot → link in bio (shenzhen-buddies.com)'

def cap(text, tags, x, facts, sound='Add a trending sound in-app before posting (the file has ambient audio + subtle SFX only).'):
    return (f"CAPTION (Instagram Reels / TikTok / YouTube Shorts / Threads)\n\n{text.strip()}{FOOT}\n\n{tags} {TAGS}\n\n"
            f"---\nX (short version)\n{x.strip()}\n\n---\nWHAT'S ON SCREEN (fact check)\n{facts.strip()}\n\nPOSTING TIP\n{sound}\n")

VIDEOS = []
def add(id, theme, shots, caption, **kw):
    VIDEOS.append(dict(id=id, theme=theme, shots=shots, caption=caption, **kw))

# 01 ─ brand anthem ───────────────────────────────────────────────────────────
add('01-dont-tour-shenzhen', 'editorial', [
    vd('2536', 1.0, 3.4, title("Don't tour<br><em>Shenzhen.</em>", kick='Shenzhen · Feb 2026'), vol=0.6),
    ph('2519L', 2.8, 'in', title(None, 'Lunar New Year’s Eve at Sea World, Shekou.', pos='bot')),
    vd('2535', 5.0, 2.8, title(None, 'A beer bar with a stock-ticker menu board.', pos='bot'), vol=0.6),
    vd('2561', 4.0, 2.8, title(None, 'A self-driving minibus in Luohu.', pos='bot'), vol=0.5),
    ph('2539', 2.6, 'in', title(None, 'Skewers off the grill.', pos='bot')),
    ph('2543', 2.8, 'in', title(None, 'Sea World, after dark.', pos='bot')),
    ph('2531', 2.8, 'inL', title('Have a friend<br><em>there.</em>', pos='bot')),
    END("Don't tour Shenzhen.<br><em>Have a friend there.</em>", '2533', 4.0),
], cap("""Don't tour Shenzhen. Have a friend there. 🇨🇳

We spent Lunar New Year 2026 in Shenzhen: a self-driving minibus in Luohu, a beer bar whose menu board looks like a stock ticker, and BBQ in Shekou on New Year's Eve.

The best bits weren't in any guidebook. That's why we built Shenzhen Buddies: book a local who's into the same things as you.""",
 '#Shekou #LunarNewYear #TravelChina #ChinaTrip',
 """Don't tour Shenzhen. Have a friend there.
A self-driving minibus, a stock-ticker beer bar, BBQ on Lunar New Year's Eve. Free 2–3 hours with a local while we pilot 👇""",
 """Golden-hour clip + Minghua ship + beer bar + BBQ + night shots: Sea World, Shekou, Feb 16 2026 (Lunar New Year's Eve).
Minibus: Luohu, Feb 17 2026 (the sign on the bus reads 罗湖无人驾驶小巴, "Luohu driverless minibus").
Founders' selfie: Sea World, Feb 16 2026."""))

# 02 ─ POV, bold TikTok captions ─────────────────────────────────────────────
add('02-pov-landing-for-new-year', 'bold', [
    ph('2490', 2.2, 'in', boxes([('POV:', ''), ('you land in', 'alt'), ('Shenzhen for', 'alt'), ('Lunar New Year', 'red')], step=0.22)),
    ph('2495', 1.9, 'panR', boxes([('Bao’an Airport ✈️', '')], pos='bot')),
    ph('2498', 1.9, 'in', boxes([('snack-fridge selfie', 'alt')], pos='bot')),
    ph('2514', 1.9, 'in', boxes([('even the floor says 你好', '')], pos='bot')),
    ph('2519L', 2.1, 'in', boxes([('New Year’s Eve,', 'alt'), ('Sea World Shekou', '')], pos='bot')),
    vd('2544', 26.0, 2.1, boxes([('pour-your-own beer 🍺', '')], pos='bot'), vol=0.8),
    ph('2539', 1.9, 'in', boxes([('BBQ skewers', 'red')], pos='bot')),
    ph('2542', 1.9, 'inUp', boxes([('light-up trees', 'alt')], pos='bot')),
    END('Your first night<br>shouldn’t be<br>a guess.', '2543', 3.6),
], cap("""POV: you land in Shenzhen for Lunar New Year 🧧

Airport → snack-fridge selfie → New Year's Eve at Sea World in Shekou → pour-your-own beer → BBQ → light-up trees after dark.

Your first night shouldn't be a guess. Have a local show you around.""",
 '#POV #LunarNewYear #YearOfTheHorse #Shekou',
 "POV: you land in Shenzhen for Lunar New Year. Airport → Sea World → pour-your-own beer → BBQ. Have a local plan night one 👇",
 """Airport + snack-fridge selfie: Shenzhen Bao'an International Airport, Feb 15 2026.
"你好 26 Happy New Year" floor: Nanshan, Feb 16 2026.
Ship, beer, BBQ, light trees: Sea World, Shekou, Feb 16 2026 (Lunar New Year's Eve)."""))

# 03 ─ stock-ticker beer bar ──────────────────────────────────────────────────
add('03-beer-bar-like-a-stock-exchange', 'tech', [
    vd('2535', 0.2, 3.0, title('This beer bar<br>looks like a<br><em>stock exchange.</em>', kick='Shekou, Shenzhen'), vol=0.7),
    vd('2535', 5.4, 3.4, [L('<div class="top"><div class="term"><b>$</b> board.columns<br>→ stock code<br>→ stock name<br>→ price / 500 ml<br>→ volume<br><b>$</b> every “stock” is a <b>beer</b></div></div>', 0.2, 'up')], punch=0.08, vol=0.7),
    vd('2544', 0.0, 3.0, title(None, 'Pick a tap.<br>Pour it yourself.', pos='bot'), vol=1.0),
    vd('2544', 26.5, 2.6, [], vol=1.0),
    ph('2545', 2.4, 'inUp', title(None, 'Lunar New Year’s Eve, cup in hand.', pos='bot')),
    END('Want the spots<br>locals <em>actually</em> go?', '2535', 3.6, kind='v', ss=6.5),
], cap("""This beer bar in Shekou looks like a stock exchange 📈🍺

The menu board is styled like a trading screen: stock code, stock name, price per 500 ml, volume. Every "stock" is a beer. You pick a tap and pour it yourself.

Found it on Lunar New Year's Eve at Sea World, Shekou. This is the kind of spot a local buddy knows about.""",
 '#Shekou #CraftBeer #BeerBar #ChinaTravelTips',
 "A beer bar in Shekou whose menu board looks like a stock ticker: code, name, price per 500 ml, volume. Then you pour it yourself 📈🍺",
 """All clips: Sea World, Shekou, Feb 16 2026. The board's column headers read 股票代码/股票名称 (stock code/name), 单价/500ml (price per 500 ml) and 成交量 (volume).
We don't claim prices change live. We only show the board's layout."""))

# 04 ─ self-driving minibus, neon ────────────────────────────────────────────
add('04-self-driving-minibus-luohu', 'neon', [
    ph('2553', 2.8, 'panR', title('A minibus that<br><em>drives itself</em>', kick='Luohu, Shenzhen')),
    vd('2561', 18.0, 2.6, title(None, 'A staff member rides along up front…', pos='bot'), vol=0.6),
    vd('2561', 4.0, 3.4, title(None, '…but nobody’s hands are on the wheel.', pos='bot'), vol=0.6),
    ph('2565', 2.4, 'in', title(None, 'The wheel’s there, just in case.', pos='bot')),
    vd('2563', 20.0, 3.0, title(None, 'It stops. Doors open. Hop on.', pos='bot'), vol=0.6),
    END('Ride the future<br><em>with a local.</em>', '2554', 3.6),
], cap("""We rode a self-driving minibus in Shenzhen 🤖🚐

Luohu runs a self-driving minibus. A staff member rides along up front, but nobody's hands are on the wheel.

This was Lunar New Year's Day 2026. Shenzhen is full of things like this. Ask a local what's worth trying.""",
 '#SelfDriving #Autonomous #FutureCity #Luohu #TechTravel',
 "Lunar New Year's Day in Shenzhen: we rode Luohu's self-driving minibus. A staff member rides up front, but nobody's hands are on the wheel 🤖",
 """Bus exterior + Shenzhen Station: Luohu, Feb 17 2026. The bus livery reads 罗湖无人驾驶小巴.
Ride clips: Feb 17 2026, Luohu. A staff member is visible in the front seat, which the video says.
We don't claim "no one on board" or any autonomy level."""))

# 05 ─ Sea World travel diary ─────────────────────────────────────────────────
add('05-sea-world-shekou-diary', 'diary', [
    ph('2526', 2.6, 'inUp', stage(['<div class="day">FEB 16 · NEW YEAR’S EVE</div>', '<h1 class="">Sea World,<br>Shekou</h1>', '<p class="pin">📍 Nanshan, Shenzhen</p>'])),
    ph('2519L', 2.4, 'in', title(None, 'A retired cruise ship anchors the plaza.', pos='bot')),
    ph('2523', 2.2, 'in', title(None, 'Iced coffee under the palms.', pos='bot')),
    vd('2530', 3.2, 3.0, title(None, 'The lawn by the bay.', pos='bot'), vol=0.6),
    vd('2535', 1.0, 2.4, title(None, 'A self-pour beer bar.', pos='bot'), vol=0.6),
    ph('2539', 2.2, 'in', title(None, 'BBQ for dinner.', pos='bot')),
    ph('2543', 2.6, 'in', title(None, 'Then the lights come on.', pos='bot')),
    END('Your Shekou day,<br>planned by<br>a local.', '2533', 3.6),
], cap("""One afternoon at Sea World, Shekou 📍 (Lunar New Year's Eve 2026)

☕ iced coffee under the palms
🚢 the retired cruise ship that anchors the plaza
🌿 the lawn by the bay
🍺 a self-pour beer bar
🍢 BBQ for dinner
✨ the lights after dark

Shekou is one of our free experiences, with a local who knows the waterfront.""",
 '#Shekou #SeaWorldShekou #Nanshan #ShenzhenItinerary',
 "One afternoon at Sea World, Shekou: iced coffee, the cruise-ship plaza, a self-pour beer bar, BBQ, night lights. Save for your Shenzhen trip 📍",
 """Everything here is Sea World, Shekou (Nanshan district), Feb 16 2026, 15:20 to after dark.
The ship is the Minghua, the landmark at the centre of Sea World."""))

# 06 ─ golden hour, luxury ───────────────────────────────────────────────────
add('06-golden-hour-shekou', 'lux', [
    vd('2536', 0.6, 4.2, title('Golden<br><em>hour.</em>', kick='Shekou · Shenzhen'), speed=0.75, vol=0.4),
    ph('2533', 3.2, 'in', title(None, 'Sea World, Lunar New Year’s Eve.', pos='bot')),
    ph('2529', 3.2, 'panR', title(None, 'The bay, quiet for a minute.', pos='bot')),
    ph('2527', 3.0, 'inL', title(None, 'Sculpture by the water.', pos='bot')),
    vd('2530', 6.3, 3.2, [], speed=0.8, vol=0.4),
    END('Some cities are<br>best <em>at dusk.</em>', '2543', 4.0),
], cap("""Golden hour in Shekou ✨

Lunar New Year's Eve 2026, Sea World: the sun dropping behind the towers, the ship's reflection, and the bay going quiet.

Some cities are best at dusk. Shekou is one of them.""",
 '#GoldenHour #Shekou #Sunset #CinematicTravel',
 "Golden hour in Shekou, Shenzhen, on Lunar New Year's Eve ✨",
 """All shots: Sea World / Shekou waterfront, Feb 16 2026, late afternoon to dusk."""))

# 07 ─ Shekou after dark, neon ───────────────────────────────────────────────
add('07-shekou-after-dark', 'neon', [
    ph('2543', 2.8, 'in', title('Shenzhen<br><em>after dark</em>', kick='Shekou')),
    ph('2542', 2.2, 'inUp', title(None, 'Light-up trees.', pos='bot')),
    vd('2544', 40.0, 2.2, [], vol=0.6),
    ph('2545', 2.0, 'in', title(None, 'Cold one.', pos='bot')),
    ph('2539', 2.0, 'in', title(None, 'Skewers off the grill.', pos='bot')),
    ph('2568', 2.6, 'panR', title(None, 'Next night: Shenzhen Bay waterfront.', pos='bot')),
    END('Night plans?<br><em>Ask a local.</em>', '2569', 3.6),
], cap("""Shenzhen after dark 🌃

Sea World in Shekou lights up: the ship reflected in the water, trees made of stars, a cold beer and skewers off the grill. The next night we walked the Shenzhen Bay waterfront.

Our Shekou waterfront experience is free during the pilot. Night plans? Ask a local.""",
 '#ShenzhenNight #Nightlife #CityLights #Shekou',
 "Shenzhen after dark: Sea World lights, light-up trees, cold beer, skewers 🌃",
 """Ship, trees, beer, BBQ: Sea World, Shekou, Feb 16 2026 evening.
Waterfront: Shenzhen Bay (Nanshan), Feb 17 2026 night."""))

# 08 ─ food photo dump, polaroids on cream ───────────────────────────────────
CREAM = '0xF3EFE6'
def pol(n, label, t=1.9, mot='polaroid'):
    return ph(n, t, mot, [L(f'<div class="top" style="top:200px"><p class="cap" style="font-size:40px;font-weight:600">{label}</p></div>', 0.15, 'up')], bg=CREAM, grade='eq=contrast=1.03:saturation=1.08')
add('08-what-we-ate-in-shenzhen', 'clean', [
    C(CREAM, 2.0, [L('<div class="mid"><h1 class="" style="color:#151515;text-shadow:none;font-size:118px">What we ate<br>in <b>Shenzhen</b></h1><p class="cap" style="margin-top:24px;font-size:38px">Lunar New Year 2026 · a photo dump</p></div>', 0.1, 'up')]),
    pol('2502', 'Noodles, night one'),
    pol('2505', 'Milk tea'),
    pol('2539', 'BBQ skewers, Shekou', mot='cardtilt'),
    pol('2541', 'The garlic-loaded grill tray'),
    pol('2523', 'Iced coffee by the water', mot='cardtilt'),
    pol('2574', 'Veggie bun, Luohu'),
    pol('2575', 'Tea egg'),
    pol('2576', 'Xianbing (stuffed flatbread)', mot='cardtilt'),
    pol('2513', 'Desk lunch'),
    END('Eat like a local.<br><b>Not like a tourist.</b>', '2539', 3.6),
], cap("""What we ate in Shenzhen over Lunar New Year 🥢

noodles on night one → milk tea → BBQ skewers in Shekou → a garlic-loaded grill tray → iced coffee by the water → veggie bun, tea egg and xianbing near Luohu → desk lunch

Eat like a local, not like a tourist. Dongmen street food is one of our free experiences.""",
 '#ShenzhenFood #ChineseFood #StreetFood #FoodDump #PhotoDump',
 "What we ate in Shenzhen over Lunar New Year: noodles, BBQ skewers, tea eggs, xianbing, milk tea 🥢",
 """Noodles + milk tea: Bao'an hotel, night of Feb 15 2026.
BBQ + grill tray + coffee: Sea World, Shekou, Feb 16.
Bun, tea egg, xianbing: by Luohu, Feb 18. The bag reads 馅饼专用袋 ("xianbing bag").
Desk lunch: Feb 16.""", sound='Pairs well with a soft lo-fi trending sound.'), X=0.3, tr=['slideleft', 'slideright', 'slideup'])

# 09 ─ BBQ night, camcorder film ─────────────────────────────────────────────
add('09-new-years-eve-bbq', 'film', [
    ph('2538', 2.8, 'panR', [stamp('FEB 16 2026')] + title('New Year’s Eve<br>BBQ, Shekou', pos='bot')),
    ph('2539', 2.6, 'inUp', [stamp('FEB 16 2026')] + title(None, 'Skewers, straight to the table.', pos='bot')),
    ph('2541', 2.4, 'in', [stamp('FEB 16 2026')] + title(None, 'Garlic. Chilli. More garlic.', pos='bot')),
    ph('2540', 2.6, 'inL', [stamp('FEB 16 2026')] + title(None, 'Verdict: 👍', pos='bot')),
    END('Find the good grill.<br>Skip the guesswork.', '2538', 3.6),
], cap("""Lunar New Year's Eve BBQ in Shekou 🔥

Skewers straight to the table, a grill tray buried in garlic and chilli, and a big thumbs up from the founders.

The hard part isn't eating. It's knowing which place to walk into. That's what a local buddy is for.""",
 '#ChineseBBQ #Shaokao #Shekou #NewYearsEve',
 "Lunar New Year's Eve BBQ in Shekou. Skewers, garlic, chilli. Verdict: 👍🔥",
 """All photos: Sea World, Shekou, Feb 16 2026 (Lunar New Year's Eve), ~18:00–18:10."""))

# 10 ─ iced coffee walk, handwritten stickers ───────────────────────────────
add('10-coffee-walk-shekou', 'hand', [
    ph('2523', 2.6, 'inR', [L('<div class="scrim-top"></div><div class="top"><h1 class="">Coffee walk,<br>Shekou</h1></div>', 0.1, 'up'), sticker('palm trees ✓', 'g', at=0.7, rot=3)]),
    ph('2524', 2.1, 'inUp', [sticker('skyline ✓', 'y', rot=-3)]),
    ph('2525', 2.1, 'in', [sticker('plaza ✓', '', rot=4)]),
    vd('2536', 1.2, 2.6, [sticker('sunset ✓', 'p', rot=-2)], vol=0.5),
    END('Walk it with<br>someone who knows.', '2524', 3.6),
], cap("""Coffee walk through Shekou ☕🌴

Iced coffee in hand, then palm trees, skyline, plaza and sunset, all within a few minutes' walk at Sea World.

Want a route like this? Our Shekou waterfront experience is free during the pilot.""",
 '#CoffeeWalk #Shekou #CafeHopping #ShenzhenCafe',
 "Coffee walk through Shekou: palm trees ✓ skyline ✓ sunset ✓ ☕",
 """All shots: Sea World, Shekou, Feb 16 2026, ~15:50–17:26."""))

# 11 ─ Luohu street snacks, camcorder ───────────────────────────────────────
add('11-street-snacks-by-luohu', 'film', [
    ph('2577', 2.6, 'inUp', [stamp('FEB 18 2026')] + title('Street snacks<br>by Luohu', pos='top')),
    ph('2574', 2.1, 'inUp', [stamp('FEB 18 2026')] + title(None, 'Veggie bun.', pos='bot')),
    ph('2575', 2.1, 'in', [stamp('FEB 18 2026')] + title(None, 'Tea egg.', pos='bot')),
    ph('2576', 2.1, 'in', [stamp('FEB 18 2026')] + title(None, 'Xianbing in a paper sleeve.', pos='bot')),
    END('Know what<br>to point at.', '2577', 3.6),
], cap("""Street snacks by Luohu, Shenzhen 🥟

A veggie bun, a tea egg and a xianbing (stuffed flatbread), grabbed on the walk.

Menus here are in Chinese and you pay by phone. A local buddy helps you set up Alipay/WeChat Pay and knows what to point at.""",
 '#StreetFood #ChineseStreetFood #Luohu #TeaEgg',
 "Street snacks by Luohu: veggie bun, tea egg, xianbing. Know what to point at 🥟",
 """All photos: Luohu, Shenzhen, Feb 18 2026, ~12:15–12:30. The QR payment stand is visible on the stall.
Help setting up phone payments is listed on our site as part of the experience."""))

# 12 ─ Year of the Horse, red & gold ─────────────────────────────────────────
add('12-year-of-the-horse-in-shenzhen', 'cny', [
    ph('DMFU7005', 2.8, 'inUp', stage(['<div class="kick">2026 · Year of the Horse</div>', '<h1 class="">Lunar New Year<br>in Shenzhen</h1>', '<p class="sub zh" style="font-size:64px">马年大吉</p>'])),
    ph('2514', 2.2, 'in', title(None, 'Even the floor says 你好 ’26.', pos='bot')),
    ph('2519L', 2.4, 'in', title(None, 'Red bows on the ship at Sea World.', pos='bot')),
    ph('2567', 2.4, 'in', title(None, 'Lanterns up in Futian.', pos='bot')),
    ph('2620', 2.4, 'inUp', title(None, 'And fireworks across the border on day two.', pos='bot')),
    END('Spend the next<br>New Year <em>with locals.</em>', '2567', 3.6),
], cap("""Lunar New Year 2026 in Shenzhen 🐎🧧 马年大吉 (good fortune in the Year of the Horse)

Year of the Horse: red and gold everywhere, a ship wrapped in bows at Sea World, lanterns in Futian, and Hong Kong's fireworks one border away on day two.

Spending the next one in Shenzhen? Spend it with locals.""",
 '#LunarNewYear #ChineseNewYear #YearOfTheHorse',
 "Lunar New Year 2026 in Shenzhen 🐎 Year of the Horse: red bows, lanterns, then fireworks one border away 🧧",
 """Founders' photo by the 马年大吉 banner: Shenzhen, Feb 16 2026.
你好 26 floor: Nanshan, Feb 16. Ship: Sea World, Feb 16. Lanterns: Futian, Feb 17 (New Year's Day).
Fireworks: Victoria Harbour, Hong Kong, Feb 18 2026 (day two). The video says "across the border"."""))

# 13 ─ chat story ────────────────────────────────────────────────────────────
add('13-chat-where-do-i-start', 'clean', [
    ph('2495', 3.6, 'panR', bubbles([('me', 'Just landed in Shenzhen 🛬 where do I even start?'), ('them', 'Welcome! Coffee first ☕ then Shekou')], gap=1.3),
       sfx=[('tick', 0.2, 0.6), ('ding', 1.5, 0.4)]),
    ph('2523', 2.8, 'in', bubbles([('them', 'Iced coffee + palm trees. You’re welcome 😌')]), sfx=[('ding', 0.2, 0.4)]),
    vd('2535', 5.0, 3.4, bubbles([('me', 'wait, is this a STOCK MARKET for beer?'), ('them', 'Pour your own 🍺')], gap=1.3), vol=0.5,
       sfx=[('tick', 0.2, 0.6), ('ding', 1.5, 0.4)]),
    ph('2539', 3.0, 'in', bubbles([('me', 'dinner?'), ('them', 'BBQ. Trust me.')], gap=1.1), sfx=[('tick', 0.2, 0.6), ('ding', 1.3, 0.4)]),
    ph('2543', 3.0, 'in', bubbles([('me', 'ok this city is unreal'), ('them', 'Told you ✨')], gap=1.1), sfx=[('tick', 0.2, 0.6), ('ding', 1.3, 0.4)]),
    END('Have a friend<br>in Shenzhen.', '2543', 3.6),
], cap("""What having a friend in Shenzhen feels like 💬 (dramatised)

"Just landed, where do I even start?"
→ coffee under the palms
→ a beer bar that looks like a stock market
→ BBQ ("trust me")
→ Sea World at night

That's Shenzhen Buddies: a local who's into the same things you are, for 2–3 hours.""",
 '#TravelBuddy #ShenzhenTips #FirstTimeInChina #Shekou',
 "\"Just landed in Shenzhen, where do I start?\" Coffee → stock-ticker beer bar → BBQ → Sea World at night. Have a friend there 💬",
 """The text thread is a dramatization (labelled "Your Shenzhen buddy"). The places are real:
Airport: Bao'an, Feb 15 2026. Coffee, beer bar, BBQ, night: Sea World, Shekou, Feb 16 2026."""), X=0.3)

# 14 ─ notes app list ────────────────────────────────────────────────────────
NOTE_ITEMS = ['A beer bar with a stock-ticker menu', 'A self-driving minibus in Luohu', 'A retired cruise ship in Shekou',
              'Vending fridges with built-in screens', 'Hong Kong is one border crossing away']
def note(upto, ghost=False, only=None):
    lis = ''.join(f'<li class="done{"" if (only is None or i == only) else " h"}">{t}</li>' if i <= upto else f'<li class="dim">{t}</li>' for i, t in enumerate(NOTE_ITEMS))
    return f'<div class="top" style="top:170px;left:56px;right:56px"><div class="note{" ghost" if ghost else ""}"><div class="nh">‹ Notes</div><div class="nt">Things nobody told me about Shenzhen</div><ul>{lis}</ul></div></div>'
add('14-notes-app-things-nobody-told-me', 'clean', [
    vd('2535', 5.2, 2.8, [], vol=0.5), ph('2553', 2.8, 'panR'), ph('2519L', 2.8, 'in'),
    ph('2496', 2.8, 'in'), ph('2554', 2.8, 'panR'),
    END('Want the list<br><b>in person?</b>', '2533', 3.6),
], cap("""Things nobody told me about Shenzhen 📝

✔️ there's a beer bar with a stock-ticker menu
✔️ Luohu has a self-driving minibus
✔️ a retired cruise ship sits in Shekou
✔️ vending fridges with built-in screens
✔️ Hong Kong is one border crossing away

Want the rest of the list in person? Book a local.""",
 '#ThingsToKnow #ChinaTravelTips #ShenzhenTips #TravelHacks',
 "Things nobody told me about Shenzhen: a stock-ticker beer bar, a self-driving minibus, a cruise ship in Shekou, HK one border away 📝",
 """Beer bar, ship: Sea World, Shekou, Feb 16 2026. Vending fridges: Bao'an airport, Feb 15 2026.
Minibus + Shenzhen Station: Luohu, Feb 17 2026. Luohu Port, the crossing to Hong Kong, is next to the station."""),
    persist=[dict(body=note(-1), shot=0, at=0.1, until=5, anim='up')] +
            [dict(body=note(i, ghost=True, only=i), shot=i, at=0.35, until=5) for i in range(5)],
    sfx=[], X=0.35, tr=['slideup'])

# 15 ─ guess the city ────────────────────────────────────────────────────────
add('15-guess-the-city', 'chalk', [
    ph('2543', 2.6, 'in', [L('<div class="mid center abs"><span class="q">Guess the city 👀</span></div>', 0.15, 'drop')]),
    ph('2524', 2.2, 'inUp', title(None, 'Clue 1: palm trees + skyscrapers', pos='bot')),
    vd('2561', 6.0, 2.4, title(None, 'Clue 2: a self-driving minibus', pos='bot'), vol=0.5),
    vd('2535', 6.0, 2.4, title(None, 'Clue 3: beer, stock-market style', pos='bot'), vol=0.5),
    ph('2526', 2.6, 'in', [L('<div class="scrim-all"></div><div class="mid center abs"><h1 style="font-size:150px">It’s<br>Shenzhen!</h1></div>', 0.25, 'drop')],
       sfx=[('ding', 0.25, 0.7), ('hit', 0.2, 0.6)]),
    END('Did you get it?<br>Come see it for real.', '2533', 3.6),
], cap("""Guess the city 👀 Comment before the reveal!

Clue 1: palm trees + skyscrapers
Clue 2: a self-driving minibus
Clue 3: beer, stock-market style

… it's Shenzhen 🇨🇳 Come see it for real, with a local.""",
 '#GuessTheCity #TravelQuiz #WhereIsThis',
 "Guess the city 👀 Palm trees + skyscrapers, a self-driving bus, a stock-market beer bar… (answer in the video)",
 """Skyline, beer bar, I♥SK sign: Shekou, Feb 16 2026. Minibus: Luohu, Feb 17 2026."""))

# 16 ─ Shenzhen | Hong Kong split screen ─────────────────────────────────────
def split(top, bot):
    return L(f'<div class="abs" style="left:48px;top:120px"><span class="box" style="background:#ffd23f;color:#111;font:700 34px/1.5 -apple-system;padding:8px 18px">SHENZHEN · {top}</span></div>'
             f'<div class="abs" style="left:48px;top:1085px"><span class="box" style="background:#fff;color:#111;font:700 34px/1.5 -apple-system;padding:8px 18px">HONG KONG · {bot}</span></div>', 0.15, 'left')
add('16-shenzhen-and-hong-kong-one-border', 'bold', [
    G([p('2554'), p('2584')], 3.0, [split('Luohu', 'Tsim Sha Tsui'), L('<div class="mid center abs"><h1><span class="box red">One border apart</span></h1></div>', 0.7, 'drop')]),
    G([p('2526'), p('2593')], 2.4, [split('Shekou', 'Golden Bauhinia')]),
    G([p('2539'), p('2580')], 2.4, [split('BBQ skewers', 'Cha chaan teng toast')]),
    G([p('2553'), p('2605')], 2.4, [split('Self-driving minibus', 'Harbour ferry')]),
    G([p('2543'), p('2617')], 2.4, [split('Sea World at night', 'New Year fireworks')]),
    ph('2554', 2.6, 'panR', boxes([('Shenzhen Station', 'alt'), ('sits by the', 'alt'), ('Luohu crossing', '')], pos='bot')),
    END('Start on the<br>Shenzhen side.<br>We’ll show you around.', '2554', 3.8),
], cap("""Shenzhen vs Hong Kong: one border apart

We did both over Lunar New Year 2026. Shenzhen Station sits right by the Luohu crossing, so a Hong Kong day is easy.

On the Shenzhen side, book a local buddy (free during our pilot).""",
 '#HongKong #ShenzhenVsHongKong #DayTrip #GreaterBayArea',
 "Shenzhen and Hong Kong are one border apart. Shenzhen Station sits right by the Luohu crossing.",
 """Shenzhen: Luohu (Feb 17), Shekou (Feb 16), Sea World BBQ + night (Feb 16), minibus (Feb 17).
Hong Kong (Feb 18 2026): Tsim Sha Tsui waterfront, Golden Bauhinia Square, cha chaan teng in TST, a ferry at the Wan Chai pier, fireworks over Victoria Harbour.
Our tours run in Shenzhen only. The captions don't suggest we guide in Hong Kong."""))

# 17 ─ Hong Kong Lunar New Year fireworks ────────────────────────────────────
add('17-hong-kong-new-year-fireworks', 'neon', [
    ph('2615', 2.4, 'in', title('Lunar New Year<br><em>fireworks</em>', kick='Hong Kong · Feb 18 2026')),
    ph('2617', 1.5, 'in'), ph('2618', 1.5, 'out'), ph('2619', 1.5, 'in'),
    ph('2620', 1.7, 'inUp', title(None, 'Victoria Harbour, day two of the Year of the Horse.', pos='bot')),
    ph('2621', 1.6, 'inUp'), ph('2625', 1.5, 'in'), ph('2626', 1.6, 'out'),
    ph('2627', 2.4, 'in', title(None, 'Worth the crowd.', pos='bot')),
    END('Start your trip<br>in <em>Shenzhen.</em>', '2626', 3.8, sub_tag='Local buddies in Shenzhen · free during our pilot'),
], cap("""Hong Kong's Lunar New Year fireworks, 2026 🎆

Day two of the Year of the Horse, over Victoria Harbour, watched from Tsim Sha Tsui with what felt like the whole city.

We crossed over from Shenzhen for it. Start your trip on the Shenzhen side with a local buddy, and Hong Kong is one border away.""",
 '#HongKong #Fireworks #LunarNewYear #VictoriaHarbour #YearOfTheHorse',
 "Hong Kong's Lunar New Year fireworks over Victoria Harbour, Feb 18 2026 🎆 We crossed from Shenzhen for it.",
 """All photos: Tsim Sha Tsui, Hong Kong (by the Space Museum dome), Feb 18 2026, ~20:05 HKT. Feb 18 = day two of the Lunar New Year.
Our service is in Shenzhen. The end card says so."""), X=0.25, tr=['fadewhite', 'zoomin', 'circleopen', 'fadewhite'])

# 18 ─ Shenzhen → Hong Kong day trip diary ───────────────────────────────────
add('18-shenzhen-to-hong-kong-day', 'diary', [
    ph('2554', 2.6, 'panR', stage(['<div class="day">DAY TRIP · FEB 2026</div>', '<h1 class="">Shenzhen<br>→ Hong Kong</h1>', '<p class="pin">📍 Start: Luohu, Shenzhen</p>'])),
    ph('2578', 2.1, 'inUp', title(None, 'Over the border, onto the MTR.', pos='bot')),
    ph('2581', 2.2, 'in', title(None, 'Cha chaan teng stop.', pos='bot')),
    ph('2584', 2.4, 'panR', title(None, 'Victoria Harbour from Tsim Sha Tsui.', pos='bot')),
    ph('2585', 2.0, 'panL', title(None, 'Star Ferry across to Wan Chai.', pos='bot')),
    vd('2595', 6.0, 2.4, title(None, 'Golden Bauhinia Square.', pos='bot'), vol=0.5),
    ph('2606', 2.2, 'panR', title(None, 'Lights on.', pos='bot')),
    ph('2617', 2.4, 'in', title(None, 'Fireworks to finish.', pos='bot')),
    END('Day trips start<br>on the <em>Shenzhen</em> side.', '2607', 3.6),
], cap("""Shenzhen → Hong Kong in one day 🚇⛴️🎆

📍 Luohu, Shenzhen
🚇 over the border, onto the MTR
🍞 cha chaan teng stop
🌇 Victoria Harbour from Tsim Sha Tsui
⛴️ Star Ferry to Wan Chai
🏛️ Golden Bauhinia Square
🎆 Lunar New Year fireworks

Spending a few days in Shenzhen? Book a local buddy on the Shenzhen side.""",
 '#HongKong #DayTrip #StarFerry #TsimShaTsui #CrossBorder',
 "Shenzhen → Hong Kong in a day: Luohu, MTR, cha chaan teng, Star Ferry, Golden Bauhinia, fireworks 🚇⛴️🎆",
 """Opening photo: Shenzhen Station, Luohu (taken Feb 17 2026, so the card says "Feb 2026", not a day). MTR ticket + HK$: Feb 18.
Cha chaan teng: Tsim Sha Tsui. Star Ferry (ticket stub, not shown: Tsim Sha Tsui → Wan Chai, 17:15, Feb 18 2026); the shot is the TST pier.
Golden Bauhinia Square clip + lights: Wan Chai waterfront. Fireworks: seen from TST, ~20:05.
Our tours run in Shenzhen only."""))

# 19 ─ harbour at sunset, luxury ─────────────────────────────────────────────
add('19-victoria-harbour-golden-hour', 'lux', [
    ph('2584', 3.4, 'panR', title('Golden hour,<br><em>Hong Kong</em>', kick='Victoria Harbour')),
    vd('2601', 1.6, 3.2, title(None, 'Wan Chai waterfront, Lunar New Year.', pos='bot'), speed=0.8, vol=0.4),
    ph('2600', 3.0, 'in', title(None, 'Everyone came out for the sunset.', pos='bot')),
    ph('2605', 3.0, 'inR', title(None, 'Ferry lights.', pos='bot')),
    ph('2607', 3.0, 'panL', title(None, 'Blue hour.', pos='bot')),
    END('Shenzhen first.<br><em>Then the harbour.</em>', '2608', 4.0, sub_tag='Local buddies in Shenzhen · free during our pilot'),
], cap("""Golden hour → blue hour on Victoria Harbour 🌅

Lunar New Year 2026, from the Tsim Sha Tsui pier and the Wan Chai waterfront.

We came over from Shenzhen for the day: Shenzhen first, then the harbour.""",
 '#HongKong #VictoriaHarbour #GoldenHour #BlueHour #StarFerry',
 "Golden hour → blue hour on Victoria Harbour, Lunar New Year 2026 🌅",
 """Opening pan: Tsim Sha Tsui Star Ferry pier, Feb 18 2026, ~17:06.
Clip + crowd + ferry + blue hour: Wan Chai waterfront, Feb 18 2026, ~18:30–18:37 HKT."""))

# 20 ─ meet the founders, stickers ───────────────────────────────────────────
add('20-meet-the-founders', 'hand', [
    ph('5983', 2.8, 'in', [L('<div class="scrim-bot"></div><div class="bot"><h1 class="">We’re the founders<br>of Shenzhen Buddies</h1></div>', 0.1, 'up'), sticker('hi 👋', 'y', pos='top', at=0.9, rot=-6)]),
    ph('2498', 2.3, 'inL', [sticker('just landed ✈️', 'p')]),
    ph('DMFU7005', 2.4, 'inUp', [sticker('Lunar New Year 🧧', 'y', rot=3)]),
    ph('2531', 2.4, 'inR', [sticker('Shekou, sunny ☀️', 'g')]),
    ph('2540', 2.4, 'inL', [sticker('BBQ approved 👍', '', rot=3)]),
    END('We want you to have<br>a friend there too.', '5982', 3.8),
], cap("""Hi 👋 we're the founders of Shenzhen Buddies.

Lunar New Year 2026 we flew into Shenzhen, ate too much BBQ in Shekou, and remembered why we started this: a city is better when you have a friend there.

So we're matching travellers with locals who share their interests. Free while we pilot.""",
 '#Founders #StartupLife #BehindTheScenes #TravelStartup',
 "Hi 👋 we're the founders of Shenzhen Buddies. Lunar New Year 2026 in Shenzhen reminded us why we built it.",
 """Hotel selfies: Feb 15 2026 (arrival night). Snack fridge: Bao'an airport, Feb 15.
New Year banner: Shenzhen, Feb 16. Sunny selfie + BBQ: Sea World, Shekou, Feb 16."""))

# 21 ─ trip on film, date-stamped ────────────────────────────────────────────
add('21-our-shenzhen-trip-on-film', 'film', [
    ph('2495', 2.2, 'panR', [stamp('FEB 15 2026')] + title('Shenzhen,<br>on film', 'Lunar New Year 2026')),
    ph('2519L', 2.0, 'in', [stamp('FEB 16 2026')] + title(None, 'Shekou', pos='bot')),
    vd('2535', 6.0, 2.0, [stamp('FEB 16 2026')], vol=0.5),
    ph('2539', 1.9, 'in', [stamp('FEB 16 2026')]),
    ph('2553', 2.0, 'panR', [stamp('FEB 17 2026')] + title(None, 'Luohu', pos='bot')),
    vd('2561', 6.0, 2.0, [stamp('FEB 17 2026')], vol=0.5),
    ph('2567', 2.0, 'in', [stamp('FEB 17 2026')] + title(None, 'Futian', pos='bot')),
    ph('2568', 2.0, 'panR', [stamp('FEB 17 2026')] + title(None, 'Shenzhen Bay', pos='bot')),
    ph('2577', 2.0, 'inUp', [stamp('FEB 18 2026')] + title(None, 'Luohu, again', pos='bot')),
    END('Got a few days?<br>Spend 2–3 hours<br>with a local.', '2533', 3.6),
], cap("""Our Shenzhen trip, on film 🎞️

Feb 15: land at Bao'an
Feb 16: Shekou (New Year's Eve)
Feb 17: Luohu, Futian, Shenzhen Bay
Feb 18: street snacks in Luohu, then Hong Kong

Got a few days in Shenzhen? Spend one with a local.""",
 '#TravelDiary #CamcorderAesthetic #FilmLook #ShenzhenItinerary',
 "Our Shenzhen trip on film 🎞️ Bao'an → Shekou → Luohu → Futian → Shenzhen Bay",
 """Every date stamp matches the file's own capture date (China time):
Bao'an Feb 15, Sea World Shekou Feb 16, Luohu minibus Feb 17, Futian lanterns Feb 17, Shenzhen Bay Feb 17 night, Luohu snacks Feb 18."""))

# 22 ─ rating everything ─────────────────────────────────────────────────────
add('22-rating-everything-we-tried', 'chalk', [
    ph('2543', 2.4, 'in', title('Rating everything<br>we tried', '(totally biased)', pos='mid', scrim=True)),
    vd('2544', 26.5, 2.8, rating('Pour-your-own beer', 5), vol=0.7),
    ph('2539', 2.6, 'in', rating('New Year’s Eve BBQ', 5)),
    ph('2523', 2.6, 'in', rating('Iced coffee by the bay', 4)),
    vd('2561', 6.0, 2.8, rating('Self-driving minibus', 5), vol=0.5),
    ph('2542', 2.6, 'inUp', rating('Light-up trees at night', 4)),
    END('Your turn.<br>We’ll bring the list.', '2533', 3.6),
], cap("""Rating everything we tried in Shenzhen (totally biased) ⭐

🍺 pour-your-own beer: 5/5
🍢 New Year's Eve BBQ: 5/5
☕ iced coffee by the bay: 4/5
🚐 self-driving minibus: 5/5
🌟 light-up trees at night: 4/5

What should we rate next? 👇""",
 '#Rating #HonestReview #ShenzhenFood #TravelRanking',
 "Rating everything we tried in Shenzhen (totally biased): pour-your-own beer 5/5, NYE BBQ 5/5, self-driving minibus 5/5 ⭐",
 """Ratings are our opinion, labelled "totally biased".
Beer, BBQ, coffee, light-up trees: Sea World, Shekou, Feb 16 2026. Minibus: Luohu, Feb 17 2026."""))

# 23 ─ window seat to Shenzhen ───────────────────────────────────────────────
add('23-window-seat-to-shenzhen', 'editorial', [
    ph('2484', 2.8, 'inUp', title('Window seat<br>to <em>Shenzhen</em>', kick='Kansai → Shenzhen')),
    ph('2490', 2.6, 'in', title(None, 'Above the clouds.', pos='bot')),
    ph('2491', 2.6, 'inUp', title(None, 'Coming in over the coast.', pos='bot')),
    ph('2495', 2.6, 'panR', title(None, 'Shenzhen Bao’an International.', pos='bot')),
    ph('5983', 2.6, 'in', title('Made it.', pos='bot')),
    END('Landing soon?<br><em>Say hi to a local.</em>', '2491', 3.8),
], cap("""Window seat to Shenzhen ✈️

Kansai → Shenzhen Bao'an for Lunar New Year 2026. Clouds, the coast, then the airport's honeycomb ceiling.

Landing soon? Say hi to a local. Book a free 2–3 hour experience with a Shenzhen buddy.""",
 '#WindowSeat #AvGeek #FlyingToChina #ShenzhenAirport',
 "Window seat to Shenzhen ✈️ Kansai → Bao'an for Lunar New Year 2026",
 """Plane at the gate: Kansai International Airport (KIX), Feb 15 2026.
In-flight window shots: Feb 15 2026. Terminal: Shenzhen Bao'an International, Feb 15 2026 evening.
Hotel selfie: Feb 15 2026."""))

# 24 ─ black & white to colour ───────────────────────────────────────────────
add('24-shenzhen-in-colour', 'clean', [
    ph('2533', 3.0, 'in', title('Shenzhen<br>in <b>colour.</b>', pos='top'), bw2color=1.0),
    ph('2519L', 2.4, 'in', [], bw2color=0.7),
    ph('2542', 2.4, 'inUp', [], bw2color=0.7),
    ph('2526', 2.4, 'in', title(None, 'I ♥ SK, Shekou', pos='bot'), bw2color=0.7),
    ph('2539', 2.4, 'in', [], bw2color=0.7),
    ph('2567', 2.4, 'in', title(None, 'Lanterns, Futian', pos='bot'), bw2color=0.7),
    END('Some places you<br>have to <b>see in person.</b>', '2543', 3.6),
], cap("""Shenzhen in colour 🎨

Sea World at golden hour, the Minghua ship in red bows, light-up trees, the I ♥ SK sign in Shekou, BBQ, and Lunar New Year lanterns in Futian.

Some places you have to see in person. Better with a local.""",
 '#BlackAndWhiteToColor #Transition #Shekou #Futian',
 "Shenzhen in colour 🎨 Shekou + Futian over Lunar New Year 2026",
 """Shekou / Sea World: Feb 16 2026. Futian lanterns: Feb 17 2026."""), tr=['fadeblack', 'fade'], X=0.4, grade='pop')

# 25 ─ magazine covers ───────────────────────────────────────────────────────
def mast(lbl, lines=None, h1=None):
    cov = ''.join(f'<p class="cov">{l}</p>' for l in (lines or []))
    body = (f'<div class="scrim-bot" style="height:900px"></div><div class="mast"><div class="m">SHENZHEN</div><div style="margin-top:14px"><span class="lbl">{lbl}</span></div></div>'
            + (f'<div class="bot">{f"<h1>{h1}</h1>" if h1 else ""}{cov}</div>'))
    return [L(body, 0.1, 'fade')]
add('25-the-new-year-issue', 'mag', [
    ph('2519L', 3.2, 'in', mast('The New Year Issue · Feb 2026', ['<span>Shekou</span> Sea World, sunset to neon', '<span>Luohu</span> the self-driving minibus', '<span>Eat</span> BBQ, buns &amp; tea eggs'])),
    ph('2543', 2.6, 'in', mast('Feature', h1='After Dark')),
    ph('2553', 2.6, 'panR', mast('Tech', h1='The Self-Driving Minibus')),
    ph('2539', 2.6, 'in', mast('Food', h1='Where to Eat')),
    ph('2526', 2.6, 'in', mast('Guide', h1='Shekou in a Day')),
    END('Read less.<br>See more.', '2543', 3.6),
], cap("""SHENZHEN: The New Year Issue 📰 (Feb 2026)

Inside:
→ Shekou: Sea World, sunset to neon
→ Luohu: the self-driving minibus
→ Eat: BBQ, buns & tea eggs
→ Guide: Shekou in a day

Read less. See more. With a local.""",
 '#MagazineCover #Editorial #TravelMagazine #Shekou',
 "SHENZHEN: The New Year Issue 📰 Shekou after dark, the self-driving minibus, where to eat.",
 """A styled "magazine cover" format; no real magazine is referenced.
Shekou covers: Sea World, Feb 16 2026. Minibus: Luohu, Feb 17 2026."""))

# 26 ─ 5 things to do in Shekou, listicle ───────────────────────────────────
def num(n, text):
    return stage([f'<div class="num">{n}</div>', f'<h1 class=""><span class="box">{text}</span></h1>'], 'bot', step=0.25, anim='left')
add('26-5-things-to-do-in-shekou', 'bold', [
    ph('2526', 2.4, 'inUp', boxes([('5 things', ''), ('to do in', 'alt'), ('Shekou', 'red')])),
    ph('2519L', 2.6, 'in', num(1, 'see the ship at Sea World')),
    ph('2523', 2.4, 'in', num(2, 'iced coffee under the palms')),
    vd('2535', 5.0, 2.6, num(3, 'pour your own beer'), vol=0.6),
    vd('2530', 4.0, 2.6, num(4, 'chill on the waterfront lawn'), vol=0.6),
    ph('2542', 2.4, 'inUp', num(5, 'stay for the lights')),
    END('Save this.<br>Or bring a local.', '2533', 3.6),
], cap("""5 things to do in Shekou, Shenzhen 📌

1️⃣ See the ship at Sea World
2️⃣ Iced coffee under the palms
3️⃣ Pour your own beer at the stock-ticker bar
4️⃣ Chill on the waterfront lawn
5️⃣ Stay for the lights

Save this for your trip, or do it with a local. Our Shekou waterfront experience is free during the pilot.""",
 '#ThingsToDo #Shekou #ShenzhenItinerary #TravelGuide #SaveForLater',
 "5 things to do in Shekou: the Sea World ship, coffee under palms, pour-your-own beer, the waterfront lawn, night lights 📌",
 """All five: Sea World, Shekou (Nanshan), Feb 16 2026."""))

# 27 ─ future city glitch ────────────────────────────────────────────────────
def term(lines):
    return [L(f'<div class="bot"><div class="term">{lines}</div></div>', 0.12, 'fade')]
add('27-future-city-glitch', 'tech', [
    ph('2524', 1.9, 'inUp', [L('<div class="scrim-top"></div><div class="top"><h1><em>SHENZHEN</em></h1><p class="sub">&gt; loading future_city...</p></div>', 0.05, 'fade')]),
    vd('2561', 6.0, 1.7, term('<b>✓</b> self-driving minibus'), vol=0.5),
    vd('2535', 6.0, 1.7, term('<b>✓</b> stock-ticker beer board'), vol=0.5),
    ph('2496', 1.6, 'in', term('<b>✓</b> vending fridges with screens')),
    ph('2542', 1.6, 'in', term('<b>✓</b> light-up trees')),
    ph('2567', 1.7, 'in', term('<b>✓</b> metro hub, Futian')),
    ph('2524', 1.6, 'out', term('<b>✓</b> palm trees, somehow')),
    END('Explore it<br>with a <em>local.</em>', '2524', 3.4),
], cap("""> loading future_city... 🤖

✓ self-driving minibus
✓ a beer board styled like a stock ticker
✓ vending fridges with screens
✓ light-up trees
✓ a giant metro hub in Futian
✓ palm trees, somehow

Shenzhen. Explore it with a local (Huaqiangbei electronics market is one of our free experiences).""",
 '#FutureCity #TechCity #Cyberpunk #SmartCity #Huaqiangbei',
 "> loading future_city... ✓ self-driving minibus ✓ stock-ticker beer ✓ light-up trees. Shenzhen 🤖",
 """Minibus: Luohu, Feb 17 2026. Beer board, light trees, tower: Shekou, Feb 16. Fridges: Bao'an airport, Feb 15.
Metro hub: Futian, Feb 17 2026."""), X=0.22)

# 28 ─ pour your own, ASMR minimal ───────────────────────────────────────────
add('28-pour-your-own', 'clean', [
    vd('2544', 26.0, 4.2, [L('<div class="scrim-bot"></div><div class="bot"><p class="sub" style="font-family:Helvetica Neue;font-weight:700;font-size:64px">Pour your own.</p></div>', 0.6, 'fade')], speed=0.8, vol=1.3),
    vd('2544', 0.0, 3.2, [], vol=1.3),
    ph('2545', 2.6, 'inUp', [L('<div class="bot"><p class="small">Shekou, Shenzhen</p></div>', 0.3, 'fade')]),
    END('Cheers from<br><b>Shenzhen.</b>', '2545', 3.2),
], cap("""Pour your own. 🍺 (sound on)

Self-pour taps at a beer bar in Shekou, Shenzhen, on Lunar New Year's Eve.

Cheers from Shenzhen.""",
 '#ASMR #BeerPour #SatisfyingVideo #Shekou',
 "Pour your own. 🍺 Self-pour beer in Shekou, sound on.",
 """Clips + cup: the self-pour beer bar at Sea World, Shekou, Feb 16 2026 evening.""",
 sound='Keep the original pour sound. This one is an ASMR-style post, so add music quietly if at all.'), amb=1.0)

# 29 ─ minibus ride-along POV log ────────────────────────────────────────────
add('29-minibus-ride-along', 'tech', [
    vd('2563', 0.0, 5.0, [L('<div class="top"><div class="term"><b>ride.log</b><br>&gt; Luohu self-driving minibus<br>&gt; Lunar New Year’s Day, 2026</div></div>', 0.2, 'up')], vol=0.8),
    vd('2561', 4.0, 5.0, [L('<div class="top"><div class="term">&gt; staff on board: <b>1</b><br>&gt; route: Luohu streets</div></div>', 0.3, 'up')], speed=1.6, vol=0.6),
    vd('2563', 20.0, 4.4, [L('<div class="top"><div class="term">&gt; stop reached<br>&gt; doors: <b>open</b></div></div>', 0.3, 'up')], vol=0.8),
    END('Next stop:<br><em>your trip.</em>', '2553', 3.6),
], cap("""Ride along: Luohu's self-driving minibus 🚐 (POV)

Lunar New Year's Day 2026. A staff member rides up front, and the doors open at the stop.

Next stop: your trip. Ask a local what's worth trying in Shenzhen.""",
 '#POV #RideAlong #SelfDrivingCar #Luohu #FutureTech',
 "POV: riding Luohu's self-driving minibus on Lunar New Year's Day 🚐",
 """All clips: Luohu, Shenzhen, Feb 17 2026, 16:03–16:15 China time.
The middle clip plays at 1.6× speed. A staff member is visible in the front seat during the ride."""), X=0.3)

# 30 ─ harbour sunset to lights, stop-motion ─────────────────────────────────
add('30-sunset-to-lights-on', 'editorial', [
    ph('2598', 2.2, 'inUp', title('Sunset<br>→ <em>lights on</em>', kick='Victoria Harbour')),
    ph('2599', 1.4, 'in'), ph('2600', 1.4, 'in'), ph('2602', 1.4, 'in'), ph('2603', 1.4, 'in'),
    ph('2604', 1.4, 'in'), ph('2606', 1.4, 'in'), ph('2607', 1.6, 'in'),
    ph('2608', 2.4, 'in', title(None, 'A few minutes on the Wan Chai waterfront.', pos='bot')),
    END('Hong Kong is one border<br>from <em>Shenzhen.</em>', '2608', 3.6, sub_tag='Local buddies in Shenzhen · free during our pilot'),
], cap("""Sunset → lights on, in a few minutes 🌆

Wan Chai waterfront, Hong Kong, Lunar New Year 2026. We crossed over from Shenzhen for the evening.

Hong Kong is one border from Shenzhen. Base your days on the Shenzhen side with a local buddy.""",
 '#HongKong #Timelapse #CityLights #VictoriaHarbour',
 "Sunset → lights on in a few minutes, Victoria Harbour 🌆",
 """Photos taken 18:32–18:37 HKT on Feb 18 2026 on the Wan Chai waterfront (about five minutes apart, hence "a few minutes")."""),
    X=0.35, tr=['fade'])

# 31 ─ holiday afternoon, stickers on video ──────────────────────────────────
add('31-new-years-eve-afternoon', 'hand', [
    vd('2530', 3.2, 3.2, [sticker('New Year’s Eve, 4pm ☀️', 'y', pos='top'), sticker('everyone’s out on the lawn', 'g', pos='top', at=1.5, rot=3)], vol=0.8),
    vd('2530', 6.5, 3.0, [sticker('bay breeze 🌊', 'p', pos='top')], vol=0.8),
    vd('2536', 1.0, 3.4, [sticker('sun dropping behind the towers', '', pos='top', rot=2)], vol=0.8),
    END('This is how<br>Shenzhen relaxes.', '2536', 3.6, kind='v', ss=3.0),
], cap("""Lunar New Year's Eve, 4pm in Shekou ☀️

Everyone's out on the lawn by the bay, the breeze is up, and the sun drops behind the towers.

This is how Shenzhen relaxes. Our Shekou waterfront experience is free during the pilot.""",
 '#SlowTravel #Shekou #NewYearsEve #LunarNewYear',
 "Lunar New Year's Eve, 4pm, Shekou waterfront ☀️ This is how Shenzhen relaxes.",
 """Clips: Sea World waterfront, Shekou. Capture times 16:05 and 17:26 China time, Feb 16 2026 ("4pm" matches the first clip)."""))

# 32 ─ first meal ────────────────────────────────────────────────────────────
add('32-first-meal-in-shenzhen', 'chalk', [
    ph('2499', 2.6, 'in', [L('<div class="mid center abs"><span class="q">Our first meal in Shenzhen 🥢</span></div>', 0.15, 'drop')]),
    ph('2502', 2.4, 'inR', title(None, 'Noodles…', pos='bot')),
    ph('2504', 2.4, 'inL', title(None, '…and more noodles.', pos='bot')),
    ph('2505', 2.2, 'in', title(None, '+ milk tea.', pos='bot')),
    END('Hungry on night one?<br>Ask your buddy.', '2502', 3.4),
], cap("""Our first meal in Shenzhen 🥢

Landed, unpacked, then noodles… and more noodles… and a milk tea.

Hungry on night one? A local buddy knows where to go (Dongmen street food is one of our free experiences).""",
 '#FirstMeal #Noodles #ChineseFood #MilkTea',
 "Our first meal in Shenzhen: noodles… and more noodles 🥢",
 """All photos: hotel in Bao'an, Shenzhen, night of Feb 15 2026, shortly after landing."""))

# 33 ─ Shenzhen in 15 seconds, beat montage ──────────────────────────────────
add('33-shenzhen-in-15-seconds', 'bold', [
    ph('2533', 1.5, 'in', boxes([('Shenzhen', ''), ('in 15 seconds', 'red')], pos='mid', step=0.2)),
    ph('2519L', 0.95, 'in'), vd('2535', 6.0, 0.95, [], vol=0.5), ph('2523', 0.95, 'in'), ph('2526', 0.95, 'inUp'),
    ph('2539', 0.95, 'in'), ph('2542', 0.95, 'in'), ph('2543', 0.95, 'out'), ph('2553', 0.95, 'panR'),
    vd('2561', 7.0, 0.95, [], vol=0.5), ph('2567', 0.95, 'in'), ph('2568', 0.95, 'panL'), ph('2577', 0.95, 'inUp'),
    ph('2524', 1.2, 'inUp', boxes([('Your turn.', 'alt')], pos='bot')),
    END('Shenzhen is<br>better with<br>a local.', '2543', 3.2),
], cap("""Shenzhen in 15 seconds ⚡

Sea World ship · stock-ticker beer · coffee under palms · I ♥ SK · BBQ · light-up trees · Shekou at night · self-driving minibus · Futian lanterns · Shenzhen Bay · street snacks

Your turn. Shenzhen is better with a local.""",
 '#ShenzhenIn15Seconds #FastCuts #TravelReel #Montage',
 "Shenzhen in 15 seconds ⚡ Your turn.",
 """Shekou: Feb 16 2026. Luohu + Futian + Shenzhen Bay: Feb 17 2026. Luohu snacks: Feb 18 2026. All in Shenzhen."""),
    X=0.12, tr=['fadefast', 'slideup', 'fadewhite', 'zoomin'])

# 34 ─ why a local buddy, 3 reasons ──────────────────────────────────────────
add('34-why-a-local-buddy', 'editorial', [
    ph('2577', 3.0, 'inUp', title('Reason 1:<br>the signs are<br><em>in Chinese.</em>', kick='Why a local buddy?')),
    ph('2577', 2.4, 'out', title(None, 'A buddy knows what to point at.', pos='bot')),
    ph('2496', 3.0, 'in', title('Reason 2:<br>you pay by<br><em>QR code.</em>')),
    ph('2575', 2.4, 'in', title(None, 'A buddy helps you set up Alipay & WeChat Pay.', pos='bot')),
    ph('2543', 3.0, 'in', title('Reason 3:<br>the good stuff is<br><em>after dark.</em>')),
    ph('2542', 2.4, 'inUp', title(None, 'A buddy knows where to go.', pos='bot')),
    END('2–3 hours with a local.<br><em>Free while we pilot.</em>', '2533', 3.8),
], cap("""3 reasons to have a local buddy in Shenzhen 🤝

1. Street-stall signs and menus are in Chinese. A buddy knows what to point at.
2. You pay by QR code. A buddy helps you set up Alipay & WeChat Pay.
3. The good stuff is after dark. A buddy knows where to go.

2–3 hours with someone who shares your interests. Free while we pilot. No card, no deposit.""",
 '#ChinaTravelTips #Alipay #WeChatPay #FirstTimeInChina',
 "3 reasons to have a local buddy in Shenzhen: Chinese-only signs, QR payments, the good stuff is after dark 🤝",
 """Stall + snacks: Luohu, Feb 18 2026. The QR payment stand is visible on the stall.
Airport fridges: Bao'an, Feb 15. Night shots: Sea World, Shekou, Feb 16.
Payment setup help, 2–3 hours, "free while we pilot" and "no card, no deposit" all match the live site copy."""))

# 35 ─ 8-second loop teaser ──────────────────────────────────────────────────
add('35-come-see-it-loop', 'lux', [
    ph('2543', 4.4, 'in', title('Come see it<br><em>with a local.</em>', kick='Shenzhen'), z=1.22),
    END('See you in<br><em>Shenzhen.</em>', '2543', 3.6, sub_tag='Free during our pilot'),
], cap("""Come see it with a local. ✨

Sea World, Shekou, Shenzhen, on Lunar New Year's Eve 2026.""",
 '#Shenzhen #Shekou #NightView',
 "Come see it with a local ✨ Shekou, Shenzhen.",
 """Photo: Sea World, Shekou, Feb 16 2026, dusk.""", sound='Made to loop. Pair it with a slow, atmospheric trending sound.'),
    noletterbox=True)

# 36 ─ free pilot offer ──────────────────────────────────────────────────────
add('36-free-tours-during-our-pilot', 'bold', [
    vd('2536', 1.0, 2.4, boxes([('Free tours', ''), ('in Shenzhen?', 'alt')], step=0.3), vol=0.5),
    ph('2519L', 1.9, 'in', boxes([('Yes, during', 'alt'), ('our pilot.', '')], pos='bot')),
    vd('2535', 5.0, 1.9, boxes([('2 or 3 hours', '')], pos='bot'), vol=0.5),
    ph('2539', 1.9, 'in', boxes([('with a local', 'alt'), ('who gets you', '')], pos='bot')),
    ph('2553', 1.9, 'panR', boxes([('no card,', 'alt'), ('no deposit', 'red')], pos='bot')),
    ph('2543', 1.9, 'in', boxes([('6 experiences', ''), ('to pick from', 'alt')], pos='bot')),
    END('Book your free<br>2–3 hours while<br>the pilot lasts.', '2533', 3.8),
], cap("""Free tours in Shenzhen? Yes, during our pilot. 🎉

2 or 3 hours with a local who shares your interests. No card, no deposit. Pick from 6 experiences: Huaqiangbei electronics market, Dongmen street food, Futian after dark, Talent Park, the Shekou waterfront, or a bike ride along Shenzhen Bay.

Book your free 2–3 hours while the pilot lasts → link in bio.""",
 '#FreeTour #ShenzhenTour #LocalGuide #TravelChina',
 "Free tours in Shenzhen during our pilot: 2–3 hours with a local, no card, no deposit 🎉",
 """Offer details match the live site (FREE_TOURS = true; 2 or 3 hours; six experiences; "no card, no deposit").
Footage: Shekou (Feb 16 2026) and Luohu (Feb 17 2026)."""), noglitch=True)

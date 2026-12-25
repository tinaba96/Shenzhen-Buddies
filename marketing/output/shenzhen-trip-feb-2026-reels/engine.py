"""Shenzhen Buddies short-video engine.

Builds 1080x1920 vertical videos from the founders' Feb 2026 trip media.
Overlays are HTML rendered to transparent PNGs by headless Chrome; ffmpeg does
motion (Ken Burns, pans, polaroid cards, grids), grades, xfade transitions,
glitch hits at cuts, letterbox, grain and synthesized whoosh/hit SFX.

Usage: python3 engine.py [video-id ...]   (no args = build everything)
"""
import hashlib, json, os, subprocess, sys, shutil
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser('~/Downloads/shenzhen_trip_2026feb')
WORK = os.environ.get('SZB_WORK', os.path.expanduser('~/Library/Caches/szb-reels'))
UP = os.path.join(WORK, 'up')          # upright JPEGs baked from HEIC
OUT = os.path.expanduser('~/Downloads/shenzhen-buddies-sns-videos')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
W, H, FPS = 1080, 1920, 30
for d in (WORK, UP, OUT, f'{WORK}/png', f'{WORK}/seg', f'{WORK}/html', f'{WORK}/sfx'):
    os.makedirs(d, exist_ok=True)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(' '.join(cmd)[:600] + '\n' + r.stderr[-2500:])
    return r.stdout

def h(*a):
    return hashlib.md5(json.dumps(a, sort_keys=True, default=str).encode()).hexdigest()[:14]

# ---------------------------------------------------------------- source prep
import threading
_photo_lock = threading.Lock()
def photo(name):
    """Upright JPEG for a photo id like 'IMG_2519' (HEIC/JPG/PNG source)."""
    with _photo_lock:
        return _photo(name)

# Derived crops: (source photo, ffmpeg crop) — e.g. cut a third-party character out of frame
DERIVED = {
    'IMG_2519L': ('IMG_2519', 'crop=1640:ih:0:0'),   # Minghua ship without the pink bear statue (x>=1688)
}

def _photo(name):
    dst = f'{UP}/{name}.jpg'
    if name in DERIVED and not os.path.exists(dst):
        base, vf = DERIVED[name]
        run(['ffmpeg', '-v', 'error', '-y', '-i', _photo(base), '-vf', vf, '-q:v', '2', dst])
    if not os.path.exists(dst):
        src = next(f'{SRC}/{name}.{e}' for e in ('HEIC', 'JPG', 'PNG', 'jpg') if os.path.exists(f'{SRC}/{name}.{e}'))
        tmp = f'{WORK}/{name}_tmp.jpg'
        if src.endswith('.HEIC'):
            run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '95', src, '--out', tmp])
        else:
            shutil.copy(src, tmp)
        run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-vf', "scale='min(3024,iw)':-2", '-q:v', '2', dst])  # ffmpeg applies EXIF rotation
        os.remove(tmp)
    return dst

def dims(path):
    w, hh = run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path]).strip().split(',')[:2]
    return int(w), int(hh)

# ---------------------------------------------------------------- SFX
def sfx():
    d = f'{WORK}/sfx'
    if not os.path.exists(f'{d}/hit.wav'):
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anoisesrc=d=0.7:c=pink:a=0.9',
             '-af', "highpass=f=300,lowpass=f=5200,afade=in:d=0.42:curve=exp,afade=out:st=0.42:d=0.28,volume=0.55,aformat=channel_layouts=stereo,aresample=48000", f'{d}/whoosh.wav'])
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.9*sin(2*PI*(38+90*exp(-9*t))*t)*exp(-4.5*t)':d=0.9",
             '-af', 'lowpass=f=900,aformat=channel_layouts=stereo,aresample=48000', f'{d}/hit.wav'])
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.5*sin(2*PI*1900*t)*exp(-60*t)':d=0.12",
             '-af', 'aformat=channel_layouts=stereo,aresample=48000', f'{d}/tick.wav'])
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.35*(sin(2*PI*880*t)+sin(2*PI*1320*t))*exp(-7*t)':d=0.6",
             '-af', 'aformat=channel_layouts=stereo,aresample=48000', f'{d}/ding.wav'])
    return d

# ---------------------------------------------------------------- overlay CSS
CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;background:transparent;overflow:hidden}
body{font-family:-apple-system,"SF Pro Display","Helvetica Neue",Arial,sans-serif;color:#f6f4ef;position:relative}
.abs{position:absolute}
.scrim-top{position:absolute;left:0;right:0;top:0;height:980px;background:linear-gradient(180deg,rgba(10,14,12,.78) 0%,rgba(10,14,12,.5) 50%,rgba(10,14,12,0) 100%)}
.scrim-bot{position:absolute;left:0;right:0;bottom:0;height:1000px;background:linear-gradient(0deg,rgba(10,14,12,.85) 0%,rgba(10,14,12,.55) 50%,rgba(10,14,12,0) 100%)}
.scrim-all{position:absolute;inset:0;background:rgba(10,14,12,.45)}
.top{position:absolute;left:72px;right:110px;top:250px}
.mid{position:absolute;left:72px;right:110px;top:50%;transform:translateY(-50%)}
.bot{position:absolute;left:72px;right:110px;bottom:420px}
.center{text-align:center;left:60px;right:60px}
.kick{display:inline-flex;align-items:center;gap:14px;font-size:30px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;padding:14px 26px;border-radius:999px;background:rgba(10,14,12,.6);border:1px solid rgba(246,244,239,.4);margin-bottom:26px}
.kick .dot{width:12px;height:12px;border-radius:50%;background:#e0664c;box-shadow:0 0 16px #e0664c}
h1{font-size:112px;line-height:1.02;letter-spacing:-.02em;text-shadow:0 4px 30px rgba(0,0,0,.75)}
h1 em{font-style:italic}
.sub{margin-top:24px;font-size:52px;line-height:1.24;font-weight:600;text-shadow:0 2px 16px rgba(0,0,0,.9);opacity:.95}
.small{font-size:32px;letter-spacing:.12em;text-transform:uppercase;opacity:.85;margin-top:18px}
.box{display:inline;padding:6px 18px;line-height:1.5;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.num{font-size:260px;line-height:.85}
.stamp{position:absolute;right:150px;bottom:440px;font-family:"Courier New",monospace;font-weight:700;font-size:46px;color:#ffb347;text-shadow:0 0 10px rgba(255,140,0,.8)}
.rec{position:absolute;left:80px;top:150px;font-family:"Courier New",monospace;font-weight:700;font-size:44px;color:#fff;text-shadow:0 0 8px #000}
.rec i{display:inline-block;width:30px;height:30px;border-radius:50%;background:#ff2a2a;margin-right:16px;vertical-align:-3px;box-shadow:0 0 14px #ff2a2a}
.bug{position:absolute;left:72px;top:120px;font-size:26px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;opacity:.9;text-shadow:0 2px 10px rgba(0,0,0,.8)}
.bubble{max-width:760px;font-size:44px;line-height:1.25;padding:26px 34px;border-radius:44px;margin:0 0 22px 0;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.bubble.me{margin-left:auto;background:#0a84ff;color:#fff;border-bottom-right-radius:12px}
.bubble.them{background:#ececf0;color:#111;border-bottom-left-radius:12px}
.who{font-size:28px;color:#eee;margin:0 0 8px 10px;text-shadow:0 2px 8px #000}
.note{background:#fffdf6;color:#1d1d1f;border-radius:36px;padding:44px 54px 54px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.note .nh{color:#e3a400;font-size:34px;font-weight:600;margin-bottom:18px}
.note .nt{font-size:58px;font-weight:800;margin-bottom:26px;letter-spacing:-.01em}
.note li{font-size:50px;line-height:1.3;margin:0 0 20px 0;list-style:none;padding-left:62px;position:relative}
.note li:before{content:"";position:absolute;left:0;top:6px;width:38px;height:38px;border-radius:50%;border:3px solid #c7c7cc}
.note li.done:before{background:#e3a400;border-color:#e3a400}
.note li.done{color:#8a8a8e}
.note li.dim{opacity:0}
.rate{margin-top:20px;display:flex;gap:16px}
.rate b{display:block;width:96px;height:30px;border-radius:15px;background:rgba(255,255,255,.25)}
.rate b.on{background:#ffd23f;box-shadow:0 0 20px rgba(255,210,63,.7)}
.sticker{display:inline-block;padding:18px 34px;font-size:56px;transform:rotate(-4deg);box-shadow:0 12px 30px rgba(0,0,0,.35)}
.end{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 80px}
.end .lead{font-size:92px;line-height:1.06}
.end .brand{margin-top:60px;font-size:62px}
.end .tag{margin-top:16px;font-size:34px;letter-spacing:.14em;text-transform:uppercase;opacity:.8}
.end .cta{display:inline-block;margin-top:50px;font-size:44px;font-weight:700;padding:24px 46px;border-radius:999px}
.end .url{margin-top:26px;font-size:38px;opacity:.85;letter-spacing:.04em}
.frame{position:absolute;inset:36px;border:3px solid rgba(255,255,255,.75)}
.mast{position:absolute;left:0;right:0;top:170px;text-align:center}
.h{visibility:hidden}
.note.ghost{background:transparent;box-shadow:none}.note.ghost .nh,.note.ghost .nt{visibility:hidden}
.lbl{display:inline-block;font-size:30px;letter-spacing:.18em;text-transform:uppercase;padding:10px 22px}

/* ---------- themes ---------- */
.t-editorial h1,.t-editorial .lead,.t-editorial .brand{font-family:Georgia,serif;font-weight:400}
.t-editorial h1 em,.t-editorial .lead em{color:#f6a58f}
.t-editorial .cta{background:#0d8f6f;box-shadow:0 12px 40px rgba(13,143,111,.55)}

.t-bold h1,.t-bold .lead{font-family:Impact,"DIN Condensed",sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.01em;font-size:128px;line-height:1.0}
.t-bold .box{background:#ffd23f;color:#111;text-shadow:none}
.t-bold .box.alt{background:#fff;color:#111}
.t-bold .box.red{background:#e63b2e;color:#fff}
.t-bold .sub{font-weight:800;font-size:46px}
.t-bold .cta{background:#ffd23f;color:#111}
.t-bold .brand{font-family:Impact;text-transform:uppercase;letter-spacing:.04em}
.t-bold .num{font-family:Impact;color:#ffd23f;text-shadow:0 8px 30px rgba(0,0,0,.6)}

.t-neon h1,.t-neon .lead{font-family:"Avenir Next Condensed";font-weight:800;text-transform:uppercase;font-style:italic;letter-spacing:.01em;color:#fff;
  text-shadow:0 0 8px #ff3df2,0 0 24px #ff3df2,0 0 60px #b100ff}
.t-neon h1 em,.t-neon .lead em{font-style:italic;color:#fff;text-shadow:0 0 8px #18f0ff,0 0 26px #18f0ff,0 0 60px #0077ff}
.t-neon .kick{border-color:#18f0ff;color:#18f0ff;box-shadow:0 0 18px rgba(24,240,255,.6);background:rgba(0,0,0,.55)}
.t-neon .sub{font-family:"Avenir Next";font-weight:600}
.t-neon .cta{background:transparent;border:4px solid #18f0ff;color:#fff;box-shadow:0 0 30px #18f0ff,inset 0 0 20px rgba(24,240,255,.5)}
.t-neon .brand{font-family:"Avenir Next Condensed";font-weight:800;text-transform:uppercase;letter-spacing:.06em;text-shadow:0 0 20px #ff3df2}

.t-film h1,.t-film .lead{font-family:"American Typewriter";font-weight:400;font-size:92px;color:#fff3df}
.t-film .sub{font-family:"American Typewriter";font-size:40px;color:#ffe9c7}
.t-film .cta{background:#e0664c;color:#fff}
.t-film .brand{font-family:"American Typewriter"}

.t-lux h1,.t-lux .lead{font-family:Didot,"Bodoni 72",serif;font-weight:400;font-size:118px;letter-spacing:.005em}
.t-lux h1 em,.t-lux .lead em{color:#e9c983}
.t-lux .kick{background:transparent;border:none;padding:0;letter-spacing:.42em;color:#e9c983;font-weight:500}
.t-lux .sub{font-family:Didot,serif;font-style:italic;font-weight:700;font-size:58px;text-shadow:0 2px 18px rgba(0,0,0,1),0 0 4px rgba(0,0,0,.9)}
.t-lux .cta{background:transparent;border:2px solid #e9c983;color:#e9c983;font-weight:500;letter-spacing:.2em;text-transform:uppercase;font-size:34px}
.t-lux .brand{font-family:Didot,serif;letter-spacing:.3em;text-transform:uppercase;font-size:50px;color:#e9c983}

.t-hand h1,.t-hand .lead{font-family:"Bradley Hand";font-weight:700;font-size:100px;color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.8)}
.t-hand .sticker{font-family:Noteworthy;font-weight:700;background:#fff;color:#222}
.t-hand .sticker.y{background:#ffe066}.t-hand .sticker.p{background:#ffb3c7}.t-hand .sticker.g{background:#b8f2c9}
.t-hand .sub{font-family:Noteworthy;font-weight:700}
.t-hand .cta{background:#ffe066;color:#222;font-family:Noteworthy;transform:rotate(-2deg)}
.t-hand .brand{font-family:"Bradley Hand";font-weight:700}

.t-tech h1,.t-tech .lead{font-family:Menlo,monospace;font-weight:700;font-size:84px;letter-spacing:-.02em;color:#eafff3}
.t-tech h1 em,.t-tech .lead em{font-style:normal;color:#38ff9c}
.t-tech .kick{font-family:Menlo;border-radius:6px;border-color:#38ff9c;color:#38ff9c;background:rgba(0,0,0,.7)}
.t-tech .sub{font-family:Menlo;font-size:36px;color:#c9ffe2}
.t-tech .cta{font-family:Menlo;border-radius:8px;background:#38ff9c;color:#04160c}
.t-tech .brand{font-family:Menlo;font-weight:700}
.t-tech .term{background:rgba(3,12,8,.82);border:2px solid #38ff9c;border-radius:14px;padding:34px 40px;font-family:Menlo;font-size:38px;line-height:1.45;color:#c9ffe2;box-shadow:0 0 40px rgba(56,255,156,.25)}
.t-tech .term b{color:#38ff9c}.t-tech .term s{color:#ff5a5a;text-decoration:none}

.t-cny h1,.t-cny .lead{font-family:"Bodoni 72","PingFang SC",serif;font-weight:700;color:#ffd77a;text-shadow:0 0 30px rgba(255,170,0,.45),0 6px 24px rgba(80,0,0,.9)}
.t-cny .kick{background:#c8102e;border-color:#ffd77a;color:#ffd77a}
.t-cny .zh{font-family:"PingFang SC";font-weight:600;color:#ffd77a;letter-spacing:.2em}
.t-cny .cta{background:#c8102e;color:#ffd77a;border:3px solid #ffd77a}
.t-cny .brand{font-family:"Bodoni 72";color:#ffd77a}

.t-mag .mast .m{font-family:Didot;font-size:168px;letter-spacing:.02em;color:#fff;line-height:1;text-shadow:0 6px 30px rgba(0,0,0,.4)}
.t-mag .lbl{background:#e63b2e;color:#fff;font-weight:800}
.t-mag h1{font-family:Didot;font-weight:400;font-size:96px}
.t-mag .cov{font-family:"Futura";font-weight:700;font-size:40px;line-height:1.25;text-transform:uppercase;letter-spacing:.04em;text-shadow:0 2px 14px rgba(0,0,0,.8)}
.t-mag .cov span{color:#ffd23f}
.t-mag .cta{background:#e63b2e}.t-mag .lead,.t-mag .brand{font-family:Didot}

.t-diary h1,.t-diary .lead{font-family:Futura;font-weight:700;font-size:104px;text-transform:uppercase;letter-spacing:.02em}
.t-diary .day{font-family:Futura;font-weight:700;font-size:44px;letter-spacing:.3em;color:#0d8f6f;background:#f6f4ef;display:inline-block;padding:10px 24px;margin-bottom:22px}
.t-diary .sub{font-family:Futura;font-weight:500}
.t-diary .pin{font-family:Futura;font-size:34px;letter-spacing:.12em;text-transform:uppercase;margin-top:20px}
.t-diary .cta{background:#0d8f6f}.t-diary .brand{font-family:Futura;font-weight:700;text-transform:uppercase;letter-spacing:.08em}

.t-clean h1,.t-clean .lead{font-family:"Helvetica Neue";font-weight:300;font-size:96px;letter-spacing:-.03em}
.t-clean h1 b{font-weight:700}
.t-clean .sub{font-family:"Helvetica Neue";font-weight:400}
.t-clean .cta{background:#fff;color:#111}.t-clean .brand{font-family:"Helvetica Neue";font-weight:700;letter-spacing:-.01em}
.t-clean .cap{font-family:"Helvetica Neue";font-size:36px;color:#222;letter-spacing:.02em}

.t-chalk h1,.t-chalk .lead{font-family:"Marker Felt";font-size:110px;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.35),0 8px 30px rgba(0,0,0,.6)}
.t-chalk .sub{font-family:"Marker Felt";font-size:48px}
.t-chalk .cta{background:#ff6b3d;font-family:"Marker Felt"}.t-chalk .brand{font-family:"Marker Felt"}
.t-chalk .q{display:inline-block;font-family:"Marker Felt";font-size:64px;background:#ff6b3d;padding:14px 30px;border-radius:20px;transform:rotate(-2deg)}
"""

def page(theme, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="t-{theme}">{body}</body></html>'

_png_jobs = {}
def png(theme, body):
    """Register an overlay; returns PNG path (rendered later in a batch)."""
    html = page(theme, body)
    k = h(html)
    p = f'{WORK}/png/{k}.png'
    if not os.path.exists(p):
        _png_jobs[k] = html
    return p

def render_pngs():
    jobs = list(_png_jobs.items())
    def one(kv):
        k, html = kv
        hp = f'{WORK}/html/{k}.html'
        open(hp, 'w').write(html)
        run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000',
             '--force-device-scale-factor=1', f'--screenshot={WORK}/png/{k}.png', f'--window-size={W},{H}', f'file://{hp}'])
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(one, jobs))
    _png_jobs.clear()

# ---------------------------------------------------------------- shot model
def L(body, at=0.15, anim='up', out=True, dur=None):
    """Overlay layer: body HTML (theme applied later), entrance time, animation."""
    return dict(body=body, at=at, anim=anim, out=out, dur=dur)

def P(name, t, motion='in', layers=(), **kw):
    return dict(kind='p', src=name, t=t, motion=motion, layers=list(layers), **kw)

def V(name, ss, t, layers=(), speed=1.0, vol=1.0, **kw):
    return dict(kind='v', src=name, ss=ss, t=t, layers=list(layers), speed=speed, vol=vol, **kw)

def G(names, t, layers=(), **kw):
    return dict(kind='g', src=list(names), t=t, layers=list(layers), **kw)

def C(color, t, layers=(), **kw):
    return dict(kind='c', src=color, t=t, layers=list(layers), **kw)

ANIM = {  # offset expressions; p = eased progress 0..1
    'up': ('0', '70*(1-p)'), 'down': ('0', '-70*(1-p)'), 'left': ('-120*(1-p)', '0'),
    'right': ('120*(1-p)', '0'), 'fade': ('0', '0'), 'drop': ('0', '-160*(1-p)'),
    'rise': ('0', '200*(1-p)'),
}

def overlay_chain(base, layers, t, theme, first_input_idx, fade_out=True):
    """Return (inputs, filter) overlaying layers onto label base."""
    ins, fc, cur = [], '', base
    for i, ly in enumerate(layers):
        p = png(theme, ly['body'])
        idx = first_input_idx + i
        ins += ['-loop', '1', '-t', f'{t:.3f}', '-i', p]
        at = ly['at']
        d = 0.5 if ly['anim'] != 'fade' else 0.4
        end = t if ly['dur'] is None else min(t, at + ly['dur'])
        f = f'format=rgba,fade=in:st={at:.2f}:d={min(d,0.35):.2f}:alpha=1'
        if ly['out'] and fade_out:
            f += f',fade=out:st={max(at+0.3, end-0.35):.2f}:d=0.3:alpha=1'
        elif ly['dur'] is not None:
            f += f',fade=out:st={max(at+0.3, end-0.25):.2f}:d=0.2:alpha=1'
        pe = f"(1-pow(1-min(1,max(0,(t-{at:.2f})/{d})),3))"
        ox, oy = ANIM.get(ly['anim'], ANIM['up'])
        ox, oy = ox.replace('p', pe), oy.replace('p', pe)
        fc += f"[{idx}:v]{f}[l{i}];[{cur}][l{i}]overlay=x='{ox}':y='{oy}':eval=frame[o{i}];"
        cur = f'o{i}'
    return ins, fc, cur

def cover(w, hh):
    return f'scale={w}:{hh}:force_original_aspect_ratio=increase,crop={w}:{hh}'

def seg_video(shot, theme, grade):
    """Render one shot to an mp4 segment (video + stereo audio); cached by params."""
    t = shot['t']
    key = h(shot, theme, grade, CSS)
    out = f'{WORK}/seg/{key}.mp4'
    if os.path.exists(out):
        return out
    frames = int(round(t * FPS))
    kind = shot['kind']
    extra_v = shot.get('vf', '')
    if kind == 'v':
        sp = shot.get('speed', 1.0)
        src_t = t * sp + 0.1
        inputs = ['-ss', str(shot['ss']), '-t', f'{src_t:.3f}', '-i', f"{SRC}/{shot['src']}.MOV"]
        v = f"[0:v]{cover(W,H)},setpts=PTS/{sp},fps={FPS}"
        if shot.get('punch'):   # slow push in on video (zoompan at 2x for sub-pixel smoothness)
            v += (f",scale={W*2}:{H*2},zoompan=z='1+{shot['punch']}*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  f":d=1:s={W}x{H}:fps={FPS}")
        if shot.get('rev'):
            v += ',reverse'
        tempo = []
        r = sp
        while r > 2.0: tempo.append('atempo=2.0'); r /= 2.0
        while r < 0.5: tempo.append('atempo=0.5'); r /= 0.5
        tempo.append(f'atempo={r:.4f}')
        a = (f"[0:a]{','.join(tempo)},aresample=48000,aformat=channel_layouts=stereo,volume={shot.get('vol',1.0)},"
             f"afade=in:d=0.25,afade=out:st={max(0,t-0.4):.2f}:d=0.4,apad[a]")
        nin = 1
    else:
        a = 'anullsrc=r=48000:cl=stereo[a]'
        if kind == 'p':
            src = photo(shot['src'])
            m = shot['motion']
            iw, ih = dims(src)
            if m in ('in', 'out', 'inL', 'inR', 'inUp'):
                z0, z1 = (1.0, shot.get('z', 1.16)) if m != 'out' else (shot.get('z', 1.16), 1.0)
                pre = cover(2160, 3840)
                xs = {'in': "iw/2-(iw/zoom/2)", 'out': "iw/2-(iw/zoom/2)", 'inL': "(iw-iw/zoom)*(1-on/{F})*0.5", 'inR': "(iw-iw/zoom)*(0.5+0.5*on/{F})", 'inUp': "iw/2-(iw/zoom/2)"}[m].replace('{F}', str(frames))
                ys = "(ih-ih/zoom)*(0.7-0.4*on/{F})".replace('{F}', str(frames)) if m == 'inUp' else "ih/2-(ih/zoom/2)"
                inputs = ['-i', src]
                v = (f"[0:v]{pre},zoompan=z='{z0}+({z1}-{z0})*on/{frames}':x='{xs}':y='{ys}':d={frames}:s={W}x{H}:fps={FPS},setsar=1")
            elif m in ('panL', 'panR'):   # landscape photo: move a 9:16 window across it
                inputs = ['-loop', '1', '-framerate', str(FPS), '-t', f'{t:.3f}', '-i', src]
                sc = f"scale=-2:{H*2}" if iw / ih > 9 / 16 else f"scale={W*2}:-2"
                ex = f"(iw-ow)*(t/{t})" if m == 'panR' else f"(iw-ow)*(1-t/{t})"
                v = f"[0:v]{sc},crop={W*2}:{H*2}:x='{ex}':y='(ih-oh)/2',scale={W}:{H},setsar=1"
            elif m in ('card', 'polaroid', 'cardtilt'):  # whole photo framed over blurred copy
                inputs = ['-loop', '1', '-framerate', str(FPS), '-t', f'{t:.3f}', '-i', src]
                fw = 940 if m != 'card' else 1000
                pad = ''
                if m in ('polaroid', 'cardtilt'):
                    pad = ",pad=iw+44:ih+150:22:22:color=white"
                rot = ",format=rgba,rotate=a='-0.035+0.02*t/{T}':c=none:ow=rotw(0.06):oh=roth(0.06)".replace('{T}', f'{t}') if m == 'cardtilt' else ''
                bgc = shot.get('bg')
                if bgc:
                    bg = f"color=c={bgc}:s={W}x{H}:r={FPS}:d={t:.3f}[bg];"
                    v = (bg + f"[0:v]scale={fw}:-2{pad}{rot},format=rgba[fg];"
                         f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2+40-60*t/{t}':eval=frame,setsar=1")
                else:
                    v = (f"[0:v]split[a][b];[a]{cover(W//4,H//4)},gblur=sigma=12,scale={W}:{H},eq=brightness=-0.12:saturation=1.1[bg];"
                         f"[b]scale={fw}:-2{pad}{rot},format=rgba[fg];[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2+40-60*t/{t}':eval=frame,setsar=1")
            else:
                raise ValueError(m)
            nin = 1
        elif kind == 'g':   # stacked grid of 2-3 photos
            n = len(shot['src'])
            th = (H - 10 * (n - 1)) // n // 2 * 2       # even tile height
            gap = (H - th * n) // (n - 1)
            inputs, parts = [], ''
            for i, s in enumerate(shot['src']):
                inputs += ['-loop', '1', '-framerate', str(FPS), '-t', f'{t:.3f}', '-i', photo(s)]
                dx = f"(iw-ow)*(0.5+0.35*sin(t/{t}*1.4+{i}))"
                parts += f"[{i}:v]{cover(int(W*1.15), int(th*1.15))},crop={W}:{th}:x='{dx}':y='(ih-oh)/2'[g{i}];"
            pads = ''.join(f'[g{i}]' for i in range(n))
            v = parts + f"{pads}vstack=inputs={n}" if gap == 0 else parts + ''.join(
                f"[g{i}]pad={W}:{th+gap}:0:0:black[gp{i}];" for i in range(n - 1)) + ''.join(
                f'[gp{i}]' for i in range(n - 1)) + f"[g{n-1}]vstack=inputs={n},pad={W}:{H}:0:0:black,setsar=1"
            nin = n
        elif kind == 'c':
            inputs = ['-f', 'lavfi', '-t', f'{t:.3f}', '-i', f"color=c={shot['src']}:s={W}x{H}:r={FPS}"]
            v = '[0:v]setsar=1'
            nin = 1
    g = shot.get('grade', grade)
    if shot.get('bw2color'):
        g = (g + ',' if g else '') + f"hue=s='min(1,max(0,(t-{shot['bw2color']})/0.5))'"
    if shot.get('blur'):
        g = (g + ',' if g else '') + f"gblur=sigma={shot['blur']},eq=brightness=-0.22:saturation=0.8"
    v = v + (',' + g if g else '') + (',' + extra_v if extra_v else '') + ',format=yuv420p[base]'
    oins, ofc, cur = overlay_chain('base', shot['layers'], t, shot.get('theme', theme), nin)
    fc = f"{v};{ofc}[{cur}]format=yuv420p[vo];{a}" if shot['layers'] else f"{v};[base]null[vo];{a}"
    cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + oins + ['-filter_complex', fc, '-map', '[vo]', '-map', '[a]',
           '-t', f'{t:.3f}', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p',
           '-c:a', 'pcm_s16le', '-ar', '48000', out + '.tmp.mov']
    run(cmd)
    os.replace(out + '.tmp.mov', out)
    return out

# ---------------------------------------------------------------- themes
GRADES = {
    'none': '',
    'clean': 'eq=contrast=1.04:saturation=1.08',
    'warm': "eq=contrast=1.06:saturation=1.05:gamma=1.02,colorbalance=rs=0.05:gs=0.01:bs=-0.06:rm=0.03:bm=-0.04,vignette=angle=PI/5",
    'teal': "eq=contrast=1.1:saturation=1.12,colorbalance=rs=-0.05:bs=0.08:rh=0.06:bh=-0.06,vignette=angle=PI/5",
    'neon': "eq=contrast=1.15:saturation=1.35:gamma=0.95,colorbalance=rs=0.04:bs=0.1:bm=0.05,vignette=angle=PI/4",
    'film': "eq=contrast=0.96:saturation=0.85:gamma=1.04,colorbalance=rs=0.08:gs=0.03:bs=-0.08:rh=0.05:bh=-0.04,curves=all='0/0.06 0.5/0.52 1/0.94',noise=alls=9:allf=t,vignette=angle=PI/4.4",
    'lux': "eq=contrast=1.08:saturation=0.9:gamma=1.0,colorbalance=rs=0.03:bs=-0.03:rh=0.04:gh=0.02:bh=-0.05,vignette=angle=PI/4.5",
    'cny': "eq=contrast=1.08:saturation=1.2,colorbalance=rs=0.06:rm=0.04:bm=-0.03,vignette=angle=PI/4.6",
    'tech': "eq=contrast=1.12:saturation=0.95,colorbalance=gs=0.03:bs=0.04:gm=0.03,vignette=angle=PI/4.6",
    'pop': "eq=contrast=1.1:saturation=1.25,vignette=angle=PI/5",
    'bw': "hue=s=0,eq=contrast=1.18",
}

THEMES = {
    #           grade     transitions                                   X     sfx      glitch letterbox grain
    'editorial': dict(grade='warm', tr=['fade', 'dissolve'], X=0.6, sfx='soft'),
    'bold':      dict(grade='pop', tr=['fadewhite', 'slideup', 'zoomin', 'wipeleft'], X=0.22, sfx='hard', glitch=True),
    'neon':      dict(grade='neon', tr=['circleopen', 'zoomin', 'radial', 'pixelize'], X=0.35, sfx='hard', glitch=True),
    'film':      dict(grade='film', tr=['fadeblack', 'fade', 'hblur'], X=0.5, sfx='soft', letterbox=True),
    'lux':       dict(grade='lux', tr=['fadeblack', 'smoothup', 'fade'], X=0.8, sfx='soft', letterbox=True),
    'hand':      dict(grade='warm', tr=['slideleft', 'slideright', 'squeezeh'], X=0.35, sfx='whoosh'),
    'tech':      dict(grade='tech', tr=['pixelize', 'wipeup', 'hlslice', 'fadefast'], X=0.3, sfx='hard', glitch=True),
    'cny':       dict(grade='cny', tr=['fadewhite', 'circleopen', 'zoomin'], X=0.4, sfx='hard'),
    'mag':       dict(grade='clean', tr=['wipedown', 'slideleft', 'fade'], X=0.35, sfx='whoosh'),
    'diary':     dict(grade='teal', tr=['smoothleft', 'smoothright', 'wipetl'], X=0.4, sfx='whoosh'),
    'clean':     dict(grade='clean', tr=['slideup', 'slidedown', 'fade'], X=0.35, sfx='whoosh'),
    'chalk':     dict(grade='pop', tr=['zoomin', 'fadewhite', 'slideleft'], X=0.3, sfx='hard'),
}

def build(vid):
    th = THEMES[vid['theme']]
    theme = vid['theme']
    grade = GRADES[vid.get('grade', th['grade'])]
    shots = vid['shots']
    for s in shots:   # register all overlays first, then batch-render them
        for ly in s['layers']:
            png(s.get('theme', theme), ly['body'])
    for b in vid.get('persist', []):
        png(theme, b if isinstance(b, str) else b['body'])
    render_pngs()
    with ThreadPoolExecutor(6) as ex:
        segs = list(ex.map(lambda s: seg_video(s, theme, grade), shots))
    X = vid.get('X', th['X'])
    trs = vid.get('tr', th['tr'])
    durs = [s['t'] for s in shots]
    total = sum(durs) - X * (len(shots) - 1)
    ins = []
    for s in segs:
        ins += ['-i', s]
    fc, vp, ap, off, cuts = '', '[0:v]', '[0:a]', 0.0, []
    for i in range(1, len(segs)):
        off += durs[i - 1] - X
        tr = shots[i].get('tr') or trs[(i - 1) % len(trs)]
        fc += f"{vp}[{i}:v]xfade=transition={tr}:duration={X}:offset={off:.3f}[v{i}];{ap}[{i}:a]acrossfade=d={X}[a{i}];"
        vp, ap = f'[v{i}]', f'[a{i}]'
        cuts.append(off + X / 2)
    if len(segs) == 1:
        fc += '[0:v]null[v0];[0:a]anull[a0];'; vp, ap = '[v0]', '[a0]'
    post = []
    if th.get('glitch') and not vid.get('noglitch'):
        en = '+'.join(f'between(t,{c-0.07:.2f},{c+0.09:.2f})' for c in cuts)
        if en:
            post.append(f"rgbashift=rh=-14:bh=14:gv=6:enable='{en}'")
    if th.get('letterbox') and not vid.get('noletterbox'):
        post.append('drawbox=x=0:y=0:w=iw:h=120:color=black:t=fill,drawbox=x=0:y=ih-120:w=iw:h=120:color=black:t=fill')
    post = [p for p in post if p]
    starts = [sum(durs[:i]) - X * i for i in range(len(durs))]
    vchain = vp + (','.join(post) if post else 'null') + '[vg];'
    # persistent overlays (brand bug, stamps) over the whole video
    pin = len(segs)
    cur = '[vg]'
    pins = []
    for j, b in enumerate(vid.get('persist', [])):
        if isinstance(b, str):
            b = dict(body=b)
        st = starts[b['shot']] + b.get('at', 0.0) if 'shot' in b else 0.3
        en = (starts[b['until']] + X / 2) if b.get('until') is not None else total - 1.6
        pins += ['-loop', '1', '-t', f'{total:.3f}', '-i', png(theme, b['body'])]
        pe = f"(1-pow(1-min(1,max(0,(t-{st:.2f})/0.45)),3))"
        oy = f"60*(1-{pe})" if b.get('anim', 'fade') == 'up' else '0'
        vchain += (f"[{pin+j}:v]format=rgba,fade=in:st={st:.2f}:d=0.3:alpha=1,fade=out:st={en:.2f}:d=0.3:alpha=1[pp{j}];"
                   f"{cur}[pp{j}]overlay=x=0:y='{oy}':eval=frame[pv{j}];")
        cur = f'[pv{j}]'
    vchain += f"{cur}fade=in:st=0:d=0.25,fade=out:st={total-0.5:.2f}:d=0.5[vout];"
    # SFX
    sd = sfx()
    sin_, amix = [], ''
    base_in = pin + len(vid.get('persist', []))
    events = []
    mode = th['sfx']
    for c in cuts:
        if mode in ('hard', 'whoosh'):
            events.append(('whoosh', c - 0.4, 0.8 if mode == 'hard' else 0.6))
        elif mode == 'soft':
            events.append(('whoosh', c - 0.4, 0.3))
    if mode == 'hard':
        events.append(('hit', 0.02, 0.9))
    for e in vid.get('sfx', []):
        events.append(e)
    for i, s in enumerate(shots):
        for name, at, vol in s.get('sfx', []):
            events.append((name, starts[i] + at, vol))
    labels = []
    for k, (name, at, vol) in enumerate(events):
        if at < 0: at = 0
        sin_ += ['-i', f'{sd}/{name}.wav']
        ms = int(at * 1000)
        amix += f"[{base_in+k}:a]adelay={ms}|{ms},volume={vol}[s{k}];"
        labels.append(f'[s{k}]')
    amb = vid.get('amb', 1.0)
    achain = f"{ap}volume={amb}[amb];"
    if labels:
        achain += amix + '[amb]' + ''.join(labels) + f"amix=inputs={len(labels)+1}:normalize=0:duration=first[am];[am]"
    else:
        achain += '[amb]'
    achain += f"loudnorm=I=-16:TP=-1.5:LRA=11,afade=in:d=0.2,afade=out:st={total-0.8:.2f}:d=0.8[aout]"
    fc += vchain + achain
    os.makedirs(OUT, exist_ok=True)
    dst = f"{OUT}/{vid['id']}.mp4"
    run(['ffmpeg', '-v', 'error', '-y'] + ins + pins + sin_ + ['-filter_complex', fc, '-map', '[vout]', '-map', '[aout]',
         '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS),
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', dst])
    with open(f"{OUT}/{vid['id']}.txt", 'w') as f:
        f.write(vid['caption'].strip() + '\n')
    return dst, total

if __name__ == '__main__':
    sys.path.insert(0, HERE)
    from videos import VIDEOS
    want = set(sys.argv[1:])
    todo = [v for v in VIDEOS if not want or v['id'] in want or v['id'][:2] in want]
    for v in todo:
        try:
            dst, tot = build(v)
            print(f"OK  {v['id']}  {tot:.1f}s", flush=True)
        except Exception as e:
            print(f"ERR {v['id']}: {e}", flush=True)

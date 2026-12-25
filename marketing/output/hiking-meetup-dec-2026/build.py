#!/usr/bin/env python3
"""Builds 5 design variants of the Dec 6 hiking meetup poster (1080x1080 HTML)."""
import random, pathlib

OUT = pathlib.Path(__file__).parent

ICONS = {
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "thermo": '<path d="M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z"/><path d="M12 10v7"/>',
 "hike": '<circle cx="12" cy="4" r="2"/><path d="M12 7.5l-2 5.5 3 3v5M10 13l-3 8M11.5 9l3.5 2.5h2.5M19 9v12"/>',
 "friends": '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 14.3c.6-.2 1.300-.3 2-.3 2.8 0 5 2.2 5 5"/>',
 "mount": '<path d="M2 20l7-12 4 6 2-3 7 9z"/><path d="M7.4 10.800l1.600 1.500 1.500-1.300"/>',
 "plane": '<path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/>',
 "heart": '<path d="M12 20s-7-4.500-7-10a4 4 0 0 1 7-2.500A4 4 0 0 1 19 10c0 5.500-7 10-7 10z"/>',
}
def icon(name, size=28, sw=2):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')

def skyline(w, base, maxh, seed=7, tower_x=0.5):
    """Generic city silhouette path (no real building reproduced)."""
    r = random.Random(seed); d = f"M0 {base}"; x = 0; tx = w * tower_x
    done = False
    while x < w:
        bw = r.randint(24, 58)
        if not done and x + bw > tx - 30:
            # tall tapered tower with spire
            d += f" L{x} {base-maxh*0.300:.0f} L{x+10} {base-maxh*0.860:.0f} L{x+26} {base-maxh*0.940:.0f} L{x+30} {base-maxh:.0f} L{x+34} {base-maxh*0.940:.0f} L{x+50} {base-maxh*0.860:.0f} L{x+60} {base-maxh*0.300:.0f}"
            x += 60; done = True; continue
        dist = abs((x + bw/2) - tx) / w
        h = maxh * (0.220 + r.random() * 0.420) * (1 - dist * 0.700)
        d += f" L{x} {base-h:.0f} L{x+bw} {base-h:.0f}"
        x += bw + r.choice([0, 0, 6, 10])
        d += f" L{x} {base-maxh*0.120:.0f}"
    d += f" L{w} {base} Z"
    return d

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px;overflow:hidden}
body{position:relative;-webkit-font-smoothing:antialiased;font-family:"Avenir Next","PingFang SC",sans-serif}
.cn{font-family:"PingFang SC","Hiragino Sans GB",sans-serif}
.abs{position:absolute}
.ic{flex:none;display:block}
.safe{position:absolute;left:0;top:0;width:1080px;height:1080px;transform:scale(.940);transform-origin:50% 50%}
"""
STORY_CSS = """
html,body{height:1920px}.safe{height:1920px;transform:translateY(38px) scale(.940)}
.foot{height:420px!important;align-items:flex-start!important;padding-top:18px}
"""
STORY = {
"01-sunrise": """.bg{top:600px!important}.foot{background:#086b53!important}
.brand{top:215px}.explore{top:219px}.t1{top:290px}.t2{top:390px}.swoosh{top:502px}.stick{top:386px}.tags{top:550px}.park{top:552px}.card{top:700px}.chips{top:1030px}.cta{top:1290px}""",
"02-trail-map": """.bg{top:420px!important}
.brand{top:215px}.t1{top:330px}.t2{top:392px}.tags{top:740px}.acts{top:960px;gap:28px}.wel{top:916px}.cta{top:1340px}
.panel{top:205px;height:1255px}.wps{top:150px;gap:130px}.trail{top:189px;height:624px}""",
"03-bold-type": """.bg{top:660px!important}
.brand{top:215px}.explore{top:217px}.t1{top:292px}.t2{top:350px;font-size:288px}.wel{top:866px;right:60px;width:172px;height:172px;font-size:25px}.wel .cn{font-size:20px}.park3{top:896px;right:auto;left:58px}.tags{top:966px;right:300px}.grid{top:1082px}.chips{top:1346px}.cta{top:1410px}""",
"04-ticket": """.bg{top:560px!important}
.brand{top:215px}.explore{top:213px}.ticket{top:340px;height:760px}.tags{margin-top:40px;padding-top:24px}.park4{margin-top:40px}.cta{top:1170px}""",
"05-vintage-poster": """.frame{top:205px;bottom:auto;height:1285px}
.art{height:570px}.brand{top:34px}.explore{top:70px}.t1{top:126px}.t2{top:176px}.park5{top:514px}.seal{top:478px}.tags{top:594px}.grid{top:700px;gap:28px 24px;padding:24px 6px}.acts{top:972px}.cta{top:1034px}""",
}

# ---------------------------------------------------------------- shared copy
BRAND = "Shenzhen Buddies"
EXPLORE = "Let’s explore Shenzhen together!"
T1, T2 = "International Friends", "Hiking Meetup"
TAG_EN = ["Good People", "Great Views", "New Friends"]
TAG_CN = "国际朋友一起徒步 · 结识新朋友 · 看见更美的深圳"
WEL_EN, WEL_CN = "All are welcome!", "欢迎所有朋友！"
INFO = [
 ("cal", "Date / 日期", "Sunday, Dec. 6", "12月6日（周日）"),
 ("clock", "Time / 时间", "9:00 AM – 12:00 PM", "(Meet at 8:50 AM 集合时间)"),
 ("pin", "Location / 地点", "莲花山公园", "Lianhuashan Park, Shenzhen"),
 ("thermo", "Temperature / 气温", "20–25°C", "Cool and comfortable 凉爽舒适"),
]
ACTS = [("hike", "Hiking", "徒步"), ("friends", "Make Friends", "结识朋友"), ("mount", "Enjoy the View", "欣赏美景")]
CTA_EN1, CTA_EN2, CTA_CN = "DM US", "for a reservation!", "私信我们 预约名额！"
FOOT_EN = "More than a tour · A local friend in Shenzhen"
FOOT_CN = "不只是旅行 · 你在深圳的本地朋友"
PARK_EN, PARK_CN = "Lianhuashan Park", "莲花山公园"

PINI = icon('pin',24,2.200).replace('class="ic"','class="ic" style="display:inline-block;vertical-align:-4px;margin-right:6px"')

def footer(bg, fg, h=88, extra="", cls="foot"):
    return f"""<div class="abs {cls}" style="left:0;right:0;bottom:0;height:{h}px;background:{bg};color:{fg};display:flex;align-items:center;justify-content:center;gap:30px;{extra}">
  <div style="display:flex;align-items:center;gap:14px;font:700 30px 'Avenir Next';letter-spacing:.5px">{icon('mount',40,1.800)}<span>{BRAND}</span></div>
  <div style="width:2px;height:46px;background:{fg};opacity:.35"></div>
  <div style="font:500 20px/1.450 'Avenir Next';opacity:.95">{FOOT_EN}<br><span class="cn" style="font-size:19px">{FOOT_CN}</span></div>
</div>"""

def page(name, css, bg, content, foot):
    for suffix, extra in (("", ""), ("-story", STORY_CSS + STORY[name])):
        html = (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{name}{suffix}</title>"
                f"<style>{BASE_CSS}{css}{extra}</style></head><body>{bg}<div class='safe'>{content}</div>{foot}</body></html>")
        (OUT / f"{name}{suffix}.html").write_text(html, encoding="utf-8")

# =============================================================== 1 · SUNRISE
def d1():
    cells = "".join(f"""<div class="cell"><div class="bub">{icon(i,30)}</div><div><div class="lb">{l}</div><div class="mn{' cn' if i=='pin' else ''}">{m}</div><div class="sb cn">{s}</div></div></div>""" for i,l,m,s in INFO)
    cols = ["#d1533a", "#0d8f6f", "#b7791f"]
    chips = "".join(f"""<div class="chip" style="background:{c}">{icon(i,30)}<span>{e} <span class="cn">{z}</span></span></div>""" for (i,e,z),c in zip(ACTS, cols))
    css = """
body{background:linear-gradient(180deg,#bfe4ea 0%,#dff0e6 44%,#fdeccb 68%,#fbd9a0 80%)}
.hand{font-family:"Marker Felt","PingFang SC"}
.brand{left:60px;top:40px;font:400 38px "Marker Felt";color:#086b53;display:flex;align-items:center;gap:10px}
.explore{right:56px;top:44px;font:700 29px "Bradley Hand";color:#0f1512;transform:rotate(-2deg)}
.t1{left:58px;top:100px;font:400 96px/1 "Marker Felt";color:#0f1512;white-space:nowrap}
.t2{left:58px;top:200px;font:400 110px/1 "Marker Felt";color:#0d8f6f;white-space:nowrap}
.swoosh{left:62px;top:312px}
.stick{right:54px;top:196px;background:#f6c453;color:#0f1512;padding:14px 26px 12px;border-radius:44% 56% 52% 48%/58% 46% 54% 42%;transform:rotate(5deg);text-align:center;font:400 31px/1.200 "Marker Felt";box-shadow:0 6px 0 rgba(8,107,83,.180)}
.stick .cn{font-size:26px;font-weight:600}
.tags{left:60px;top:350px;color:#0f1512}
.tags .en{font:400 35px "Marker Felt";letter-spacing:.5px}
.tags .en i{font-style:normal;color:#d1533a;margin:0 14px}
.tags .cn{font-size:26px;font-weight:500;margin-top:4px;letter-spacing:1px}
.card{left:56px;right:56px;top:448px;background:rgba(255,255,255,.960);border-radius:30px;padding:22px 32px;display:grid;grid-template-columns:1fr 1fr;gap:18px 22px;box-shadow:0 10px 30px rgba(8,107,83,.160)}
.cell{display:flex;gap:16px;align-items:center}
.bub{width:60px;height:60px;border-radius:50%;background:#0d8f6f;color:#fff;display:flex;align-items:center;justify-content:center;flex:none}
.lb{font:600 19px "Avenir Next","PingFang SC";color:#4a5a53;letter-spacing:.3px}
.mn{font:800 30px/1.200 "Avenir Next","PingFang SC";color:#0f1512}
.sb{font-size:22px;font-weight:600;color:#26332e}
.chips{left:0;right:0;top:744px;display:flex;justify-content:center;gap:16px}
.chip{display:flex;align-items:center;gap:10px;color:#fff;font:700 23px "Avenir Next";padding:11px 22px 11px 16px;border-radius:999px;box-shadow:0 4px 0 rgba(15,21,18,.180)}
.chip .cn{font-weight:600}
.cta{left:50%;top:832px;transform:translateX(-50%) rotate(-2deg);background:#f6c453;color:#0f1512;padding:14px 46px 14px 34px;border-radius:38% 62% 46% 54%/62% 44% 56% 38%;display:flex;align-items:center;gap:22px;box-shadow:0 8px 0 rgba(15,21,18,.220);white-space:nowrap}
.cta .l1{font:400 44px/1 "Marker Felt"}
.cta .l1 b{font-weight:400;font-size:54px;margin-right:10px}
.cta .cn{font-size:27px;font-weight:700;margin-top:6px;letter-spacing:1px}
.park{right:58px;top:352px;font:700 29px/1.250 "Bradley Hand","PingFang SC";color:#064f3d;transform:rotate(-3deg);text-align:center}
.park .cn{font-size:23px;font-weight:600}
"""
    scene = f"""<svg class="abs bg" style="left:0;top:0" width="1080" height="1080" viewBox="0 0 1080 1080">
<circle cx="900" cy="760" r="150" fill="#f9d77e"/><circle cx="900" cy="760" r="108" fill="#f6c453"/>
<path d="{skyline(1080,800,250,seed=11,tower_x=.420)}" fill="#086b53" opacity=".300"/>
<path d="M0 800 C140 730 260 760 400 790 S700 720 860 770 S1020 760 1080 740 V1080 H0Z" fill="#5fbf9f"/>
<path d="M0 860 C180 790 330 850 520 840 S860 800 1080 850 V1080 H0Z" fill="#0d8f6f"/>
<path d="M0 930 C220 880 420 930 640 910 S940 900 1080 925 V1080 H0Z" fill="#086b53"/>
</svg>"""
    body = f"""<div class="abs brand">{icon('mount',40,1.800)}{BRAND}</div>
<div class="abs explore">{EXPLORE} ♡</div>
<div class="abs t1">{T1}</div>
<div class="abs t2">{T2}</div>
<svg class="abs swoosh" width="640" height="26" viewBox="0 0 640 26"><path d="M6 16 C140 4 300 22 430 10 S600 8 634 14" fill="none" stroke="#f6c453" stroke-width="9" stroke-linecap="round"/></svg>
<div class="abs stick">{WEL_EN}<br><span class="cn">{WEL_CN}</span></div>
<div class="abs tags"><div class="en">{TAG_EN[0]}<i>/</i>{TAG_EN[1]}<i>/</i>{TAG_EN[2]}</div><div class="cn">{TAG_CN}</div></div>
<div class="abs park">{PINI}{PARK_EN}<br><span class="cn">{PARK_CN} ♡</span></div>
<div class="abs card">{cells}</div>
<div class="abs chips">{chips}</div>
<div class="abs cta">{icon('plane',58,2)}<div><div class="l1"><b>{CTA_EN1}</b>{CTA_EN2}</div><div class="cn">{CTA_CN}</div></div></div>"""
    page("01-sunrise", css, scene, body, footer('#0f1512','#f6f4ef',h=100))

# ============================================================= 2 · TRAIL MAP
def d2():
    topo = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx+k*46}" ry="{ry+k*34}" transform="rotate({rot} {cx} {cy})"/>'
                   for cx,cy,rx,ry,rot in [(250,300,60,40,-18),(520,840,50,36,12)] for k in range(9))
    way = "".join(f"""<div class="wp"><div class="dot">{icon(i,30)}</div><div class="tx"><div class="lb">{l}</div><div class="mn{' cn' if i=='pin' else ''}">{m}</div><div class="sb cn">{s}</div></div></div>""" for i,l,m,s in INFO)
    acts = "".join(f"""<div class="act">{icon(i,30)}<span>{e}</span><span class="cn">{z}</span></div>""" for i,e,z in ACTS)
    css = """
body{background:#f6f4ef;color:#0f1512}
.brand{left:64px;top:52px;font:800 25px "Avenir Next";letter-spacing:3px;text-transform:uppercase;color:#086b53;display:flex;align-items:center;gap:12px}
.t1{left:62px;top:124px;font:800 50px/1 "Avenir Next";letter-spacing:-.5px;white-space:nowrap}
.t2{left:58px;top:176px;font:900 138px/.920 "Avenir Next";letter-spacing:-4px;color:#0d8f6f}
.tags{left:64px;top:452px;width:540px}
.tags .en{font:700 25px "Avenir Next";white-space:nowrap}
.tags .en i{font-style:normal;color:#d1533a;margin:0 9px}
.tags .cn{font-size:20.500px;font-weight:500;margin-top:8px;color:#33423c;white-space:nowrap}
.acts{left:64px;top:576px;display:flex;flex-direction:column;gap:11px}
.act{display:flex;align-items:center;gap:13px;font:700 25px "Avenir Next";color:#0f1512}
.act .ic{color:#fff;background:#0d8f6f;border-radius:12px;padding:8px;width:48px;height:48px}
.act:nth-child(2) .ic{background:#d1533a}.act:nth-child(3) .ic{background:#b7791f}
.act .cn{font-weight:500;color:#33423c;font-size:23px}
.wel{left:432px;top:546px;width:164px;height:142px;border:3px dashed #b3402a;border-radius:50%;color:#b3402a;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);font:800 22px/1.120 "Avenir Next";text-align:center}
.wel .cn{font-size:18px;margin-top:4px;font-weight:700}
.cta{left:64px;top:832px;width:536px;background:#d1533a;color:#fff;border-radius:22px;padding:20px 24px;display:flex;align-items:center;gap:16px;box-shadow:0 8px 0 #9c3a27}
.cta .l1{font:800 28px/1.100 "Avenir Next";white-space:nowrap}
.cta .l1 b{font-weight:900;font-size:37px;margin-right:8px}
.cta .cn{font-size:25px;font-weight:700;margin-top:5px;letter-spacing:1px}
.panel{left:630px;top:48px;width:402px;height:900px;background:#086b53;border-radius:30px;color:#f6f4ef;overflow:hidden}
.explore{left:0;right:0;top:36px;text-align:center;white-space:nowrap;font:700 23px/1.200 "Bradley Hand";color:#f6c453;transform:rotate(-3deg)}
.trail{left:53px;top:160px;width:0;height:384px;border-left:4px dashed rgba(246,244,239,.550)}
.wps{left:26px;top:118px;right:12px;display:flex;flex-direction:column;gap:46px}
.wp{display:flex;gap:14px;align-items:center}
.dot{width:58px;height:58px;border-radius:50%;background:#f6f4ef;color:#086b53;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 0 0 6px #086b53}
.lb{font:600 17.500px "Avenir Next","PingFang SC";letter-spacing:.5px;color:#bfe8da}
.mn{font:800 25px/1.250 "Avenir Next","PingFang SC";white-space:nowrap}
.sb{font-size:18.500px;font-weight:500;color:#f0f8f5;white-space:nowrap}
.park{left:0;right:0;bottom:22px;text-align:center;font:700 23px "Avenir Next";color:#f6f4ef}
.park .cn{font-weight:600;margin-left:8px}
"""
    bg = f'''<svg class="abs bg" style="left:0;top:0" width="1080" height="1080"><g fill="none" stroke="#0d8f6f" stroke-width="1.600" opacity=".170">{topo}</g></svg>'''
    body = f"""<div class="abs brand">{icon('mount',36,2)}{BRAND}</div>
<div class="abs t1">{T1}</div>
<div class="abs t2">Hiking<br>Meetup</div>
<div class="abs tags"><div class="en">{TAG_EN[0]}<i>/</i>{TAG_EN[1]}<i>/</i>{TAG_EN[2]}</div><div class="cn">{TAG_CN}</div></div>
<div class="abs acts">{acts}</div>
<div class="abs wel"><span>All are<br>welcome!</span><span class="cn">{WEL_CN}</span></div>
<div class="abs cta">{icon('plane',50,2)}<div><div class="l1"><b>{CTA_EN1}</b>{CTA_EN2}</div><div class="cn">{CTA_CN}</div></div></div>
<div class="abs panel">
  <div class="abs explore">{EXPLORE} ♡</div>
  <div class="abs trail"></div>
  <div class="abs wps">{way}</div>
  <svg class="abs" style="left:0;bottom:0" width="402" height="256" viewBox="0 0 392 250">
    <circle cx="300" cy="96" r="40" fill="#f6c453"/>
    <path d="{skyline(392,170,96,seed=5,tower_x=.380)}" fill="#0d8f6f"/>
    <path d="M0 170 C70 130 130 160 200 150 S330 120 392 150 V250 H0Z" fill="#3fae8c"/>
    <path d="M0 200 C90 170 190 200 270 186 S350 180 392 190 V250 H0Z" fill="#0b5a46"/>
  </svg>
  <div class="abs park">{PINI}{PARK_EN}<span class="cn">{PARK_CN}</span></div>
</div>"""
    page("02-trail-map", css, bg, body, footer('#0f1512','#f6f4ef',h=100))

# ============================================================ 3 · BOLD TYPE
def d3():
    cells = "".join(f"""<div class="cell"><div class="lb">{icon(i,24,2.200)}{l}</div><div class="mn{' cn' if i=='pin' else ''}">{m}</div><div class="sb cn">{s}</div></div>""" for i,l,m,s in INFO)
    chips = "".join(f"""<div class="chip">{icon(i,26)}<span>{e} <span class="cn">{z}</span></span></div>""" for i,e,z in ACTS)
    css = """
body{background:#086b53;color:#f6f4ef}
.brand{left:56px;top:40px;font:800 25px "Avenir Next";letter-spacing:3px;text-transform:uppercase;display:flex;align-items:center;gap:12px}
.explore{right:56px;top:42px;font:600 23px "Avenir Next";color:#f6c453}
.t1{left:58px;top:104px;font:800 45px/1 "Avenir Next";letter-spacing:9.500px;text-transform:uppercase;color:#f6c453;white-space:nowrap}
.t2{left:52px;top:156px;font:400 205px/.880 Impact,"Avenir Next Condensed";text-transform:uppercase;letter-spacing:2px;white-space:nowrap}
.wel{right:50px;top:150px;width:196px;height:196px;border-radius:50%;background:#f6c453;color:#0f1512;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(10deg);font:900 28px/1.120 "Avenir Next";box-shadow:0 8px 0 rgba(15,21,18,.300)}
.wel .cn{font-size:22px;font-weight:700;margin-top:6px}
.tags{left:58px;right:56px;top:530px;border-top:3px solid #f6f4ef;padding-top:10px}
.tags .en{font:800 25px "Avenir Next";letter-spacing:.5px;text-transform:uppercase;white-space:nowrap}
.tags .en i{font-style:normal;color:#f6c453;margin:0 8px}
.tags .cn{font-size:21px;font-weight:500;white-space:nowrap;margin-top:3px;letter-spacing:1px}
.park3{right:56px;top:468px;font:700 22px "Avenir Next";color:#f6c453;white-space:nowrap}
.park3 .cn{font-weight:600;margin-left:6px}
.grid{left:58px;right:56px;top:626px;display:grid;grid-template-columns:1fr 1fr;gap:0 40px}
.cell{border-top:1.500px solid rgba(246,244,239,.450);padding:9px 0 9px}
.lb{display:flex;align-items:center;gap:8px;font:700 18px "Avenir Next","PingFang SC";letter-spacing:1.500px;text-transform:uppercase;color:#f6c453}
.mn{font:800 34px/1.200 "Avenir Next","PingFang SC";white-space:nowrap}
.sb{font-size:21px;font-weight:500;color:#eef7f3;white-space:nowrap}
.chips{left:58px;right:56px;top:880px;display:flex;gap:12px;justify-content:space-between}
.chip{flex:1;display:flex;align-items:center;justify-content:center;gap:9px;border:2px solid #f6f4ef;border-radius:999px;padding:6px 10px;font:700 20px "Avenir Next";white-space:nowrap}
.chip .cn{font-weight:500}
.cta{left:58px;right:56px;top:938px;height:58px;background:#f6c453;color:#0f1512;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:16px;white-space:nowrap}
.cta .l1{font:800 28px "Avenir Next"}
.cta .l1 b{font-weight:900;font-size:34px;margin-right:8px}
.cta .cn{font-size:25px;font-weight:700;letter-spacing:1px}
"""
    bg = f'''<svg class="abs bg" style="left:0;top:286px" width="1080" height="260" viewBox="0 0 1080 260"><path d="M-20 250 L170 70 L290 170 L470 10 L640 190 L760 100 L930 240 L1010 180 L1100 250" fill="none" stroke="#0b7d61" stroke-width="16" stroke-linejoin="round"/></svg>'''
    body = f"""<div class="abs brand">{icon('mount',36,2)}{BRAND}</div>
<div class="abs explore">{EXPLORE} ♡</div>
<div class="abs t1">{T1}</div>
<div class="abs t2">Hiking<br>Meetup</div>
<div class="abs wel">{WEL_EN}<span class="cn">{WEL_CN}</span></div>
<div class="abs tags"><div class="en">{TAG_EN[0]}<i>/</i>{TAG_EN[1]}<i>/</i>{TAG_EN[2]}</div><div class="cn">{TAG_CN}</div></div>
<div class="abs park3">{PINI}{PARK_EN}<span class="cn">{PARK_CN}</span></div>
<div class="abs grid">{cells}</div>
<div class="abs chips">{chips}</div>
<div class="abs cta">{icon('plane',38,2.200)}<div class="l1"><b>{CTA_EN1}</b>{CTA_EN2}</div><div class="cn">{CTA_CN}</div></div>"""
    page("03-bold-type", css, bg, body, footer('#0f1512','#f6f4ef',h=96))

# =============================================================== 4 · TICKET
def d4():
    rows = "".join(f"""<div class="row"><div class="lb">{icon(i,22,2.200)}{l}</div><div class="mn{' cn' if i=='pin' else ''}">{m}</div><div class="sb cn">{s}</div></div>""" for i,l,m,s in INFO)
    cols = ["#086b53", "#b3402a", "#8a5a12"]
    chips = "".join(f"""<div class="chip" style="color:{c};border-color:{c}">{icon(i,26)}<span>{e} <span class="cn">{z}</span></span></div>""" for (i,e,z),c in zip(ACTS, cols))
    css = """
body{background:#f6c453;color:#0f1512}
.brand{left:60px;top:46px;font:800 27px "Avenir Next";letter-spacing:3px;text-transform:uppercase;color:#0f1512;display:flex;align-items:center;gap:12px}
.explore{right:60px;top:44px;font:700 29px "Bradley Hand";color:#0f1512;transform:rotate(-2deg)}
.ticket{left:50px;top:128px;width:980px;height:630px;display:flex;filter:drop-shadow(0 16px 22px rgba(110,62,0,.300))}
.main{width:624px;background:#fffdf8;border-radius:30px 0 0 30px;padding:42px 40px 0 46px;position:relative}
.stub{width:356px;background:#c44a32;color:#fffaf0;border-radius:0 30px 30px 0;padding:22px 26px;display:flex;flex-direction:column;justify-content:space-between;border-left:4px dashed #f6c453;position:relative}
.notch{position:absolute;left:-22px;width:40px;height:40px;border-radius:50%;background:#f6c453}
.t1{font:800 49px/1 "Avenir Next";letter-spacing:-.5px;white-space:nowrap}
.t2{font:900 108px/.920 "Avenir Next";letter-spacing:-3px;color:#c44a32;margin:10px 0 0 -4px}
.tags{margin-top:22px;border-top:3px solid #0f1512;padding-top:16px}
.tags .en{font:700 24.500px "Avenir Next";white-space:nowrap}
.tags .en i{font-style:normal;color:#d1533a;margin:0 9px}
.tags .cn{font-size:20.500px;font-weight:500;margin-top:7px;color:#33423c;white-space:nowrap}
.park4{margin-top:22px;font:800 23px "Avenir Next";color:#086b53;white-space:nowrap}
.park4 .cn{font-weight:600;margin-left:8px}
.chips{position:absolute;left:46px;right:36px;bottom:34px;display:flex;flex-wrap:wrap;gap:10px}
.chip{display:flex;align-items:center;gap:8px;border:2.500px solid;border-radius:999px;padding:7px 15px 7px 11px;font:700 20px "Avenir Next";white-space:nowrap;background:#fffdf8}
.chip .cn{font-weight:600}
.wel{right:32px;top:106px;width:152px;height:104px;border-radius:16px;border:4px double #086b53;color:#086b53;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(6deg);font:900 21px/1.120 "Avenir Next";background:#fffdf8}
.wel .cn{font-size:18px;font-weight:700;margin-top:4px}
.row{border-bottom:1.500px solid rgba(255,250,240,.400);padding-bottom:13px}
.row:last-child{border:0;padding-bottom:0}
.lb{display:flex;align-items:center;gap:8px;font:700 17px "Avenir Next","PingFang SC";letter-spacing:1px;color:#fffaf0;text-transform:uppercase}
.mn{font:800 26px/1.250 "Avenir Next","PingFang SC";white-space:nowrap;margin-top:3px}
.sb{font-size:18.500px;font-weight:500;color:#fff4e4;white-space:nowrap}
.cta{left:50%;top:800px;transform:translateX(-50%);background:#0f1512;color:#fffaf0;border-radius:999px;padding:16px 50px 16px 38px;display:flex;align-items:center;gap:20px;box-shadow:0 8px 0 rgba(110,62,0,.450);white-space:nowrap}
.cta .l1{font:800 31px/1.100 "Avenir Next"}
.cta .l1 b{font-weight:900;font-size:41px;margin-right:8px}
.cta .cn{font-size:25px;font-weight:700;margin-top:4px;letter-spacing:1px}
"""
    bg = f'''<svg class="abs bg" style="left:0;top:0" width="1080" height="1080" viewBox="0 0 1080 1080">
<path d="{skyline(1080,900,190,seed=21,tower_x=.720)}" fill="#e0a12a" opacity=".550"/>
<path d="M0 900 C200 840 380 900 560 880 S880 850 1080 890 V1080 H0Z" fill="#eeb53c"/>
<path d="M0 950 C240 910 460 960 700 935 S960 930 1080 945 V1080 H0Z" fill="#e3a52b"/></svg>'''
    body = f"""<div class="abs brand">{icon('mount',38,2)}{BRAND}</div>
<div class="abs explore">{EXPLORE} ♡</div>
<div class="abs ticket">
  <div class="main">
    <div class="t1">{T1}</div>
    <div class="t2">Hiking<br>Meetup</div>
    <div class="tags"><div class="en">{TAG_EN[0]}<i>/</i>{TAG_EN[1]}<i>/</i>{TAG_EN[2]}</div><div class="cn">{TAG_CN}</div></div>
    <div class="park4">{PINI}{PARK_EN}<span class="cn">{PARK_CN}</span></div>
    <div class="chips">{chips}</div>
    <div class="abs wel">{WEL_EN}<span class="cn">{WEL_CN}</span></div>
  </div>
  <div class="stub"><div class="notch" style="top:-20px"></div><div class="notch" style="bottom:-20px"></div>{rows}</div>
</div>
<div class="abs cta">{icon('plane',54,2)}<div><div class="l1"><b>{CTA_EN1}</b>{CTA_EN2}</div><div class="cn">{CTA_CN}</div></div></div>"""
    page("04-ticket", css, bg, body, footer('#0f1512','#f6f4ef',h=100))

# ======================================================= 5 · VINTAGE POSTER
def d5():
    cells = "".join(f"""<div class="cell"><div class="bub">{icon(i,28,2.200)}</div><div><div class="lb">{l}</div><div class="mn{' cn' if i=='pin' else ''}">{m}</div><div class="sb cn">{s}</div></div></div>""" for i,l,m,s in INFO)
    acts = '<span class="star">✦</span>'.join(f"""<span class="act">{icon(i,26,2.200)}{e} <span class="cn">{z}</span></span>""" for i,e,z in ACTS)
    css = """
body{background:#f3e9d2;color:#0f1512}
.frame{left:30px;top:30px;right:30px;bottom:30px;border:5px solid #086b53;border-radius:6px;overflow:hidden}
.art{left:0;top:0;width:1010px;height:432px}
.brand{left:0;right:0;top:18px;text-align:center;font:700 23px Rockwell,"Avenir Next";letter-spacing:6px;text-transform:uppercase;color:#086b53}
.explore{left:0;right:0;top:50px;text-align:center;font:italic 500 20px Georgia;color:#33423c}
.t1{left:0;right:0;top:98px;text-align:center;font:700 39px/1 Rockwell;letter-spacing:8px;text-transform:uppercase;color:#0f1512}
.t2{left:0;right:0;top:140px;text-align:center;font:700 90px/1 Rockwell;letter-spacing:1px;text-transform:uppercase;color:#086b53;white-space:nowrap}
.seal{right:34px;top:346px;width:164px;height:164px;border-radius:50%;background:#d1533a;color:#fff7e6;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(9deg);font:700 23px/1.150 Rockwell;box-shadow:0 0 0 5px #f3e9d2,0 0 0 8px #d1533a}
.seal .cn{font-size:19px;font-weight:700;margin-top:5px}
.park5{left:36px;top:384px;font:700 20px Rockwell;color:#f3e9d2;white-space:nowrap;letter-spacing:.5px}
.park5 .cn{font-weight:600;margin-left:6px}
.tags{left:40px;right:210px;top:446px;text-align:center}
.tags .en{font:700 27px Rockwell;letter-spacing:1px;white-space:nowrap}
.tags .en i{font-style:normal;color:#d1533a;margin:0 10px}
.tags .cn{font-size:20.500px;font-weight:500;margin-top:6px;color:#33423c;white-space:nowrap}
.grid{left:44px;right:44px;top:534px;display:grid;grid-template-columns:1fr 1fr;gap:14px 24px;border-top:2.500px solid #086b53;border-bottom:2.500px solid #086b53;padding:14px 6px}
.cell{display:flex;gap:14px;align-items:center}
.bub{width:54px;height:54px;border-radius:50%;border:2.500px solid #086b53;color:#086b53;display:flex;align-items:center;justify-content:center;flex:none}
.lb{font:700 17px Rockwell,"PingFang SC";letter-spacing:1.500px;text-transform:uppercase;color:#8f3f10}
.mn{font:700 29px/1.200 Rockwell,"PingFang SC";white-space:nowrap}
.mn.cn{font-weight:800}
.sb{font-size:20px;font-weight:500;color:#26332e;white-space:nowrap}
.acts{left:0;right:0;top:760px;text-align:center;font:700 22px Rockwell;color:#086b53;white-space:nowrap}
.act .ic{display:inline-block;vertical-align:-5px;margin-right:7px}
.act .cn{font-weight:600}
.star{color:#d1533a;margin:0 16px;font-size:18px}
.cta{left:50%;top:810px;transform:translateX(-50%);background:#d1533a;color:#fff7e6;padding:9px 42px 9px 30px;display:flex;align-items:center;gap:18px;white-space:nowrap;border-radius:8px;box-shadow:6px 6px 0 #086b53}
.cta .l1{font:700 29px/1.100 Rockwell}
.cta .l1 b{font-size:38px;margin-right:9px}
.cta .cn{font-size:23px;font-weight:700;margin-top:3px;letter-spacing:1px}
"""
    art = f"""<svg class="abs art" viewBox="0 0 1010 452" preserveAspectRatio="xMidYMax slice">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3e9d2"/><stop offset=".600" stop-color="#f7dba3"/><stop offset="1" stop-color="#f4c680"/></linearGradient></defs>
<rect width="1010" height="452" fill="url(#sky)"/>
<circle cx="505" cy="372" r="118" fill="#e8825f" opacity=".550"/><circle cx="505" cy="372" r="84" fill="#d1533a"/>
<path d="{skyline(1010,370,96,seed=3,tower_x=.220)}" fill="#7cc4a4"/>
<path d="M0 372 C120 300 230 340 330 362 S560 400 700 330 S900 300 1010 350 V452 H0Z" fill="#3fae8c"/>
<path d="M0 410 C170 350 300 400 470 398 S800 360 1010 400 V452 H0Z" fill="#0d8f6f"/>
<path d="M0 438 C200 410 400 440 620 428 S900 420 1010 432 V452 H0Z" fill="#086b53"/>
<path d="M420 452 C470 426 560 432 590 410 S540 384 600 370" fill="none" stroke="#f3e9d2" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round"/>
</svg>"""
    body = f"""<div class="abs frame">
{art}
<div class="abs brand">{BRAND}</div>
<div class="abs explore">{EXPLORE} ♡</div>
<div class="abs t1">{T1}</div>
<div class="abs t2">{T2}</div>
<div class="abs tags"><div class="en">{TAG_EN[0]}<i>/</i>{TAG_EN[1]}<i>/</i>{TAG_EN[2]}</div><div class="cn">{TAG_CN}</div></div>
<div class="abs park5">{PINI}{PARK_EN}<span class="cn">{PARK_CN}</span></div>
<div class="abs seal">{WEL_EN}<span class="cn">{WEL_CN}</span></div>
<div class="abs grid">{cells}</div>
<div class="abs acts">{acts}</div>
<div class="abs cta">{icon('plane',48,2)}<div><div class="l1"><b>{CTA_EN1}</b>{CTA_EN2}</div><div class="cn">{CTA_CN}</div></div></div>
{footer('#086b53','#f3e9d2',h=92,cls='foot5')}
</div>"""
    page("05-vintage-poster", css, "", body, "")

for f in (d1, d2, d3, d4, d5): f()
print("built")

# ------------------------------------------- original poster, with safe margins
for name, w, h, iw in (("00-original-margin", 1080, 1080, 960), ("00-original-margin-story", 1080, 1920, 980)):
    (OUT / f"{name}.html").write_text(f"""<!doctype html><html><head><meta charset='utf-8'><style>
*{{margin:0;padding:0}}html,body{{width:{w}px;height:{h}px;overflow:hidden;background:#0f1b33}}
.bgimg{{position:absolute;left:50%;top:50%;width:{max(w,h)*1.250:.0f}px;height:{max(w,h)*1.250:.0f}px;transform:translate(-50%,-50%);filter:blur(42px) saturate(1.050);object-fit:cover}}
.fg{{position:absolute;left:50%;top:50%;width:{iw}px;height:{iw}px;transform:translate(-50%,-50%);border-radius:28px;box-shadow:0 18px 60px rgba(8,20,40,.350)}}
</style></head><body><img class="bgimg" src="original.jpg"><img class="fg" src="original.jpg"></body></html>""", encoding="utf-8")

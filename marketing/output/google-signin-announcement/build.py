#!/usr/bin/env python3
"""Google sign-in announcement — 1:1 and 9:16 (1080-wide HTML, rendered @2x)."""
import pathlib
OUT = pathlib.Path(__file__).parent
G = '''<svg viewBox="0 0 48 48" width="SZ" height="SZ"><path fill="#EA4335" d="M24 9.5c3.540 0 6.710 1.220 9.210 3.600l6.850-6.850C35.900 2.380 30.470 0 24 0 14.620 0 6.510 5.380 2.560 13.220l7.980 6.190C12.430 13.720 17.740 9.500 24 9.500z"/><path fill="#4285F4" d="M46.980 24.550c0-1.570-.150-3.090-.380-4.550H24v9.020h12.940c-.580 2.960-2.260 5.480-4.780 7.180l7.730 6c4.510-4.180 7.090-10.360 7.090-17.650z"/><path fill="#FBBC05" d="M10.530 28.590c-.480-1.450-.760-2.990-.760-4.590s.270-3.140.760-4.590l-7.980-6.190C.920 16.460 0 20.120 0 24c0 3.880.920 7.540 2.560 10.780l7.970-6.190z"/><path fill="#34A853" d="M24 48c6.480 0 11.930-2.130 15.890-5.810l-7.730-6c-2.150 1.450-4.920 2.300-8.160 2.300-6.260 0-11.570-4.220-13.470-9.910l-7.980 6.190C6.510 42.620 14.620 48 24 48z"/></svg>'''
MOUNT = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round"><path d="M2 20l7-12 4 6 2-3 7 9z"/><path d="M7.400 10.800l1.600 1.500 1.500-1.300"/></svg>'
SPARK = '<svg class="abs sp SPC" width="SZ" height="SZ" viewBox="0 0 24 24"><path d="M12 0c.9 6.600 4.500 10.900 12 12-7.500 1.100-11.100 5.400-12 12-.9-6.600-4.500-10.900-12-12 7.500-1.100 11.100-5.400 12-12z" fill="currentColor"/></svg>'
def spark(cls, sz): return SPARK.replace("SPC", cls).replace("SZ", str(sz))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:H_px;overflow:hidden}
body{position:relative;background:#0b110e;color:#f6f4ef;font-family:"Avenir Next","Helvetica Neue",sans-serif;-webkit-font-smoothing:antialiased}
.abs{position:absolute}
.glow1{left:-260px;top:-240px;width:900px;height:900px;border-radius:50%;background:radial-gradient(closest-side,rgba(13,143,111,.620),rgba(13,143,111,0))}
.glow2{right:-320px;bottom:G2B_px;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(closest-side,rgba(246,196,83,.300),rgba(246,196,83,0))}
.glow3{left:120px;top:G3T_px;width:840px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(63,174,140,.500),rgba(63,174,140,0))}
.grid{inset:0;background-image:linear-gradient(rgba(246,244,239,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(246,244,239,.045) 1px,transparent 1px);background-size:60px 60px;-webkit-mask-image:radial-gradient(ellipse at 50% 55%,#000 30%,transparent 78%)}
.brand{left:90px;top:BR_px;display:flex;align-items:center;gap:12px;font:800 25px "Avenir Next";letter-spacing:3.500px;text-transform:uppercase}
.new{right:90px;top:NEW_px;font:800 21px "Avenir Next";letter-spacing:3px;color:#0b110e;background:linear-gradient(90deg,#f6c453,#ffe39a);padding:9px 20px 8px;border-radius:999px;box-shadow:0 0 34px rgba(246,196,83,.500)}
.h{left:86px;right:86px;top:H1_px;font:900 HFS_px/1.020 "Avenir Next";letter-spacing:-4px}
.h .g{background:linear-gradient(92deg,#3fd3a6 0%,#9be7c4 45%,#f6c453 100%);-webkit-background-clip:text;color:transparent;padding-right:8px}
.sub{left:90px;right:90px;top:SUB_px;font:500 SFS_px/1.380 "Avenir Next";color:#d7e6df}
.sub b{font-weight:700;color:#fff}
.card{left:50%;top:CARD_px;width:820px;margin-left:-410px;padding:44px 48px 46px;border-radius:40px;background:linear-gradient(160deg,rgba(255,255,255,.150),rgba(255,255,255,.050));border:1.500px solid rgba(255,255,255,.260);box-shadow:0 40px 90px rgba(0,0,0,.550),inset 0 1px 0 rgba(255,255,255,.250);transform:rotate(-2.500deg)}
.gbtn{height:112px;border-radius:999px;background:#fff;color:#1f1f1f;display:flex;align-items:center;justify-content:center;gap:24px;font:600 40px "Helvetica Neue","Avenir Next";letter-spacing:.2px;box-shadow:0 14px 40px rgba(63,211,166,.450),0 0 0 8px rgba(255,255,255,.100)}
.or{display:flex;align-items:center;gap:20px;margin:32px 6px 26px;font:600 21px "Avenir Next";letter-spacing:3px;color:rgba(246,244,239,.600);text-transform:uppercase}
.or:before,.or:after{content:"";flex:1;height:1.500px;background:rgba(246,244,239,.240)}
.field{height:66px;border-radius:18px;border:1.500px solid rgba(246,244,239,.220);background:rgba(11,17,14,.350);display:flex;align-items:center;padding:0 26px;font:500 24px "Avenir Next";color:rgba(246,244,239,.550)}
.field+.field{margin-top:14px}
.tap{right:-26px;top:58px;width:124px;height:124px;border-radius:50%;border:3px solid rgba(246,196,83,.900);box-shadow:0 0 0 16px rgba(246,196,83,.160),0 0 0 34px rgba(246,196,83,.070)}
.perks{left:60px;right:60px;top:PK_px;display:flex;justify-content:center;gap:14px}
.perk{font:700 23px "Avenir Next";padding:11px 22px;border-radius:999px;border:1.500px solid rgba(246,244,239,.300);background:rgba(246,244,239,.060);white-space:nowrap}
.perk i{font-style:normal;color:#3fd3a6;margin-right:9px}
.foot{left:0;right:0;top:FT_px;text-align:center;font:700 29px "Avenir Next";letter-spacing:.5px}
.foot span{display:block;font:500 21px "Avenir Next";color:#b9cbc3;margin-bottom:8px;letter-spacing:.3px}
.sp{color:#f6c453}
.s1{right:150px;top:S1_px}.s2{left:104px;top:S2_px;color:#3fd3a6}.s3{right:92px;top:S3_px;color:#9be7c4}
"""
V = {
 "square": dict(H=1080, G2B=-420, G3T=430, BR=84, NEW=80, H1=166, HFS=116, SUB=418, SFS=32, CARD=506, PK=876, FT=944, S1=240, S2=478, S3=500, X=".pw{display:none}"),
 "story":  dict(H=1920, G2B=-120, G3T=830, BR=290, NEW=286, H1=420, HFS=132, SUB=726, SFS=34, CARD=900, PK=1352, FT=1452, S1=520, S2=850, S3=1240, X=""),
}
BODY = f"""<div class="abs glow1"></div><div class="abs glow2"></div><div class="abs grid"></div><div class="abs glow3"></div>
<div class="abs brand">{MOUNT}Shenzhen Buddies</div>
<div class="abs new">NEW</div>
<div class="abs h">One tap.<br><span class="g">You’re in.</span></div>
<div class="abs sub"><b>Google sign-in is here.</b> Registering takes seconds.</div>
{spark('s1',46)}{spark('s2',26)}{spark('s3',34)}
<div class="abs card">
  <div class="gbtn">{G.replace('SZ','50')}<span>Continue with Google</span></div>
  <div class="or">or</div>
  <div class="field">Email</div><div class="field pw">Password</div>
  <div class="abs tap"></div>
</div>
<div class="abs perks"><div class="perk"><i>✓</i>Very easy to register</div><div class="perk"><i>✓</i>No new password</div><div class="perk"><i>✓</i>Email still works</div></div>
<div class="abs foot"><span>Find a local friend in Shenzhen</span>shenzhen-buddies.com</div>"""
for name, v in V.items():
    css = CSS
    for k, val in v.items():
        css = css + val if k == "X" else css.replace(f"{k}_px", f"{val}px")
    (OUT / f"google-signin-{name}.html").write_text(f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head><body>{BODY}</body></html>", encoding="utf-8")
print("built")

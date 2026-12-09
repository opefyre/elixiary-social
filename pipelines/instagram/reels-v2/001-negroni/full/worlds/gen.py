#!/usr/bin/env python3
"""gen.py: write worlds/<look>.html for the looks whose theme is data only (fonts, palette, type finish, entrance style,
camera ease, plates, framings, overlays). flat.html is hand-written. Re-run after changing a spec; framings are tuned per plate."""
import json
FONTS = {
 "Archivo": '@font-face { font-family: "Archivo"; src: url("assets/Archivo.woff2") format("woff2"); font-weight: 100 900; font-stretch: 62% 125%; font-display: block; }',
 "Playfair": '@font-face { font-family: "Playfair"; src: url("assets/PlayfairDisplay-800.woff2") format("woff2"); font-weight: 800; font-display: block; }',
 "Fell": '@font-face { font-family: "Fell"; src: url("assets/IMFellEnglish-Regular.woff2") format("woff2"); font-display: block; }\n  @font-face { font-family: "Fell"; src: url("assets/IMFellEnglish-Italic.woff2") format("woff2"); font-style: italic; font-display: block; }',
 "PJS": '@font-face { font-family: "PJS"; src: url("assets/PlusJakartaSans-latin.woff2") format("woff2"); font-weight: 200 900; font-display: block; }',
 "Inter": '@font-face { font-family: "Inter"; src: url("assets/Inter-latin.woff2") format("woff2"); font-weight: 100 900; font-display: block; }',
 "Fredoka": '@font-face { font-family: "Fredoka"; src: url("assets/Fredoka-600.woff2") format("woff2"); font-weight: 600; font-display: block; }',
 "Anton": '@font-face { font-family: "Anton"; src: url("assets/Anton.woff2") format("woff2"); font-weight: 400; font-display: block; }',
 "Brico": '@font-face { font-family: "Brico"; src: url("assets/BricolageGrotesque.woff2") format("woff2"); font-weight: 200 800; font-stretch: 75% 100%; font-display: block; }',
}
GRAIN = '<div id="grain" style="position:absolute;inset:-40px;opacity:{o};background-image:url(assets/grain.png);mix-blend-mode:{m};z-index:40"></div>'
W = {}
W["swiss"] = dict(fonts=["Archivo"], style="slam", ease="power2.inOut",
  vars="--bg:#F2EFE8;--fg:#121212;--hot:#E1251B;--line:#121212;--lw:10px;--campari:#E1251B;--vermouth:#5A1A14;--gin:#DDE6EA;--soda:#FFFFFF;--bubble:#121212;--paper:#F2EFE8;--badge:#F2EFE8;--srcbg:#121212;--srcfg:#F2EFE8",
  css=""".cap{font-family:Archivo;font-weight:900;font-stretch:80%;text-transform:uppercase;letter-spacing:-.02em;line-height:.92;color:var(--fg)}
  .cap .w{background:var(--bg);padding:0 .12em}
  .tag{font-family:Archivo;font-weight:800;font-stretch:85%;text-transform:uppercase;background:var(--fg);color:var(--bg);padding:8px 20px}
  .tag.hot{background:var(--hot)} .tag.year{background:none;color:var(--fg);padding:0}
  .tag.url,.tag.center{background:none;color:var(--fg);padding:0}
  .ratio .w{color:var(--hot)} #story .plate img,.clipv{filter:grayscale(1) contrast(1.15)}""",
  plates=dict(count="swiss-count.png", bar="swiss-bar.png", hero="swiss-hero.png"),
  frames=dict(count=[[540,1000,1.0],[600,900,1.35],[420,1150,1.25]], bar=[[540,1000,1.0],[640,900,1.3],[540,1250,1.15],[640,800,1.5]], hero=[[540,1000,1.0],[540,1050,1.2]]),
  grain=(.08,"multiply"), drops=dict(x=800,y=1080,s=.7))
W["botanical"] = dict(fonts=["Playfair","Fell"], style="ink", ease="sine.inOut",
  vars="--bg:#EFE6D0;--fg:#2A2420;--hot:#9E1F1A;--line:#2A2420;--lw:5px;--campari:#B8322A;--vermouth:#6B2A22;--gin:#E4EDE8;--soda:#F7F3E8;--bubble:#7C6A55;--paper:#EFE6D0;--badge:#E6DAC0;--srcbg:rgba(239,230,208,.9);--srcfg:#2A2420",
  css=""".cap{font-family:Fell;font-style:italic;color:var(--fg);line-height:1.02;text-shadow:0 0 18px rgba(239,230,208,.9),0 0 6px rgba(239,230,208,.9)}
  .cap .hot{font-family:Playfair;font-style:normal;font-weight:800}
  .tag{font-family:Fell;font-style:italic;color:var(--fg);padding:4px 18px;border-bottom:3px solid var(--fg);background:rgba(239,230,208,.85)}
  .tag.hot{color:var(--hot);border-color:var(--hot)} .tag.year{font-family:Playfair;font-style:normal;font-weight:800;border:0;background:none}
  .tag.url,.tag.center{border:0;background:none} .ratio{font-family:Playfair!important;font-style:normal!important;font-weight:800;color:var(--hot)!important}""",
  plates=dict(count="botanical-count.png", bar="botanical-bar.png", hero="bot-glass.png"),
  frames=dict(count=[[540,1000,1.0],[640,900,1.4],[600,1200,1.2]], bar=[[540,1000,1.0],[720,900,1.4],[420,1500,1.3],[820,820,1.7]], hero=[[540,1000,1.0],[540,1050,1.15]]),
  grain=(.06,"multiply"), drops=dict(x=800,y=1080,s=.7))
W["iso"] = dict(fonts=["PJS","Inter"], style="pop", ease="none",
  vars="--bg:#E8EEF0;--fg:#1F2A30;--hot:#2F7A57;--line:#1F2A30;--lw:8px;--campari:#D8433A;--vermouth:#7A3328;--gin:#D7ECF3;--soda:#FFFFFF;--bubble:#9CC3D0;--paper:#FCFEFD;--badge:#FCFEFD;--srcbg:#FCFEFD;--srcfg:#1F2A30",
  css=""".cap{font-family:PJS;font-weight:800;letter-spacing:-.03em;color:var(--fg)}
  .tag{font-family:Inter;font-weight:600;font-size:38px;letter-spacing:.08em;text-transform:uppercase;padding:12px 20px;background:#FCFEFD;color:var(--fg);border-radius:10px;box-shadow:0 6px 18px rgba(20,30,40,.14)}
  .tag.big{font-size:46px} .tag.hot{background:var(--hot);color:#fff} .tag.year{background:none;box-shadow:none;font-size:50px}
  .tag.url,.tag.center{background:none;box-shadow:none;text-transform:none;letter-spacing:0} .ratio .w{color:var(--hot)}""",
  plates=dict(count="iso-count.png", bar="iso-bar.png", hero="iso-counter-clean.png"),
  frames=dict(count=[[540,1080,1.0],[400,1150,1.8],[600,700,1.4]], bar=[[540,1050,1.0],[500,1000,1.7],[330,1380,1.6],[510,940,2.3]], hero=[[330,1250,1.6],[300,1300,2.1]]),
  grain=(.04,"overlay"), drops=dict(x=800,y=1080,s=.7))
W["claymation"] = dict(fonts=["Fredoka"], style="clay", ease="steps(36)",
  vars="--bg:#1a120c;--fg:#F4E9D8;--hot:#FFC56B;--line:#F4E9D8;--lw:12px;--campari:#D23B2A;--vermouth:#6E2A1F;--gin:#DCEBF0;--soda:#FFF6E6;--bubble:#FFFFFF;--paper:#F4E9D8;--badge:#3A281C;--srcbg:rgba(26,18,12,.8);--srcfg:#F4E9D8",
  css=""".cap{font-family:Fredoka;font-weight:600;color:var(--fg);text-shadow:0 6px 0 rgba(42,30,24,.55),0 10px 30px rgba(0,0,0,.45)}
  .tag{font-family:Fredoka;font-weight:600;padding:8px 22px;background:var(--fg);color:#2A1E18;border-radius:22px;box-shadow:0 6px 0 rgba(0,0,0,.3)}
  .tag.hot{background:var(--hot)} .tag.year{background:none;box-shadow:none;color:var(--fg)} .tag.url,.tag.center{background:none;box-shadow:none;color:var(--fg)}
  #shade{position:absolute;left:0;top:0;width:1080px;height:760px;z-index:6;background:linear-gradient(180deg,rgba(26,14,8,.7),rgba(26,14,8,.35) 55%,rgba(26,14,8,0))}""",
  plates=dict(count="claymation-count.png", bar="claymation-bar.png", hero="clay-bar.png"),
  frames=dict(count=[[350,1050,1.55],[330,820,2.0],[300,1350,1.8]], bar=[[540,1050,1.0],[650,1000,1.5],[400,1350,1.4],[720,980,2.0]], hero=[[640,1060,2.6],[650,1070,3.0]]),
  body='<div id="shade"></div>', grain=(.06,"overlay"), drops=dict(x=800,y=1080,s=.7))
W["clay3d"] = dict(fonts=["Fredoka"], style="clay", ease="sine.inOut",
  vars="--bg:#F2C9B8;--fg:#3A2A26;--hot:#C8322B;--line:#3A2A26;--lw:10px;--campari:#C8322B;--vermouth:#7A2E2A;--gin:#E8F1F4;--soda:#FFF4EA;--bubble:#FFFFFF;--paper:#FFF4EA;--badge:#FFF4EA;--srcbg:#FFF4EA;--srcfg:#3A2A26",
  css=""".cap{font-family:Fredoka;font-weight:600;color:var(--fg)}
  .tag{font-family:Fredoka;font-weight:600;padding:8px 22px;background:#FFF4EA;color:var(--fg);border-radius:26px;box-shadow:0 8px 20px rgba(90,40,30,.18)}
  .tag.hot{background:var(--hot);color:#FFF4EA} .tag.year{background:none;box-shadow:none} .tag.url,.tag.center{background:none;box-shadow:none}""",
  plates=dict(count="clay3d-count.png", bar="clay3d-bar.png", hero="clay3d-hero.png"),
  frames=dict(count=[[540,1000,1.0],[420,820,1.4],[480,840,1.2]], bar=[[540,1000,1.0],[580,1000,1.4],[420,1250,1.35],[560,980,1.9]], hero=[[540,1100,1.0],[570,1200,1.3]]),
  grain=(.04,"overlay"), drops=dict(x=800,y=1080,s=.7))
W["collage"] = dict(fonts=["Anton","Playfair","Archivo"], style="scrap", ease="steps(30)",
  vars="--bg:#EFE6D6;--fg:#151313;--hot:#C9281F;--line:#151313;--lw:10px;--campari:#C9281F;--vermouth:#5E1F18;--gin:#DCE5E8;--soda:#FFFFFF;--bubble:#151313;--paper:#EFE6D6;--badge:#EFE6D6;--srcbg:#151313;--srcfg:#EFE6D6",
  css=""".cap{line-height:1.15} .cap .w{margin:6px;padding:4px 20px 8px;box-shadow:6px 8px 0 rgba(20,15,10,.22);background:#151313;color:#EFE6D6;font-family:Anton;text-transform:uppercase}
  .cap .w:nth-child(2n){background:#EFE6D6;color:#151313;font-family:Playfair;font-weight:800;text-transform:none}
  .cap .w.hot{background:#C9281F;color:#EFE6D6;font-family:Archivo;font-weight:800;text-transform:uppercase}
  .tag{font-family:Archivo;font-weight:800;text-transform:uppercase;background:#EFE6D6;color:#151313;padding:6px 18px;box-shadow:5px 7px 0 rgba(20,15,10,.25);transform:rotate(-2deg)}
  .tag.hot{background:#C9281F;color:#EFE6D6} .tag.year{background:#151313;color:#EFE6D6} .tag.url{background:none;box-shadow:none;transform:none} .tag.center{background:none;box-shadow:none}""",
  plates=dict(count="collage-count.png", bar="collage-bar.png", hero="collage-hero.png"),
  frames=dict(count=[[470,1000,1.15],[520,1000,1.5],[470,1250,1.3]], bar=[[540,1000,1.0],[640,850,1.4],[500,1300,1.3],[690,760,1.9]], hero=[[285,1550,1.6],[300,1580,2.0]]),
  grain=(.10,"multiply"), drops=dict(x=800,y=1080,s=.7))
W["cutpaper"] = dict(fonts=["Archivo"], style="tab", ease="sine.inOut",
  vars="--bg:#2a1f18;--fg:#2B211C;--hot:#B8322A;--line:#2B211C;--lw:10px;--campari:#B8322A;--vermouth:#6A2A20;--gin:#E6EEE8;--soda:#F5ECDD;--bubble:#FFFFFF;--paper:#F5ECDD;--badge:#F5ECDD;--srcbg:#F5ECDD;--srcfg:#2B211C",
  css=""".cap{font-family:Archivo;font-weight:800;letter-spacing:-.02em;line-height:1.12;color:var(--fg)}
  .cap .w{margin:6px;padding:2px 20px 8px;background:#F5ECDD;border-radius:3px;box-shadow:0 2px 0 rgba(0,0,0,.08),8px 14px 18px rgba(30,15,5,.35)}
  .cap .w.hot{background:var(--hot);color:#F5ECDD}
  .tag{font-family:Archivo;font-weight:700;background:#F5ECDD;color:var(--fg);padding:6px 18px;border-radius:3px;box-shadow:8px 12px 16px rgba(30,15,5,.3)}
  .tag.hot{background:var(--hot);color:#F5ECDD} .tag.url{background:none;box-shadow:none;color:#F5ECDD} .tag.center{background:none;box-shadow:none;color:#F5ECDD}
  .tag.year{background:#F5ECDD} .dim{background:#3a2a20}""",
  plates=dict(count="cutpaper-count.png", bar="cutpaper-bar.png", hero="cutpaper.png"),
  frames=dict(count=[[540,1000,1.0],[540,1000,1.4],[500,1250,1.25]], bar=[[540,1000,1.0],[760,850,1.5],[300,1200,1.5],[810,780,2.0]], hero=[[540,1450,1.7],[540,1480,2.0]]),
  grain=(.08,"overlay"), drops=dict(x=800,y=1080,s=.7), fgdim="#F5ECDD")
W["poster"] = dict(fonts=["Anton"], style="paste", ease="power2.inOut",
  vars="--bg:#0B0908;--fg:#F6E9CF;--hot:#FFD23F;--line:#F6E9CF;--lw:12px;--campari:#E2311D;--vermouth:#7A2416;--gin:#E9F0EE;--soda:#FFF6E0;--bubble:#FFD23F;--paper:#F6E9CF;--badge:#1c1612;--srcbg:#0B0908;--srcfg:#F6E9CF",
  css=""".cap{font-family:Anton;text-transform:uppercase;line-height:.92;color:var(--fg);text-shadow:7px 7px 0 #E2311D}
  .tag{font-family:Anton;text-transform:uppercase;letter-spacing:.02em;background:#E2311D;color:#F6E9CF;padding:6px 20px}
  .tag.hot{background:#FFD23F;color:#0B0908} .tag.year{background:none;color:var(--fg)} .tag.url,.tag.center{background:none;color:var(--fg)}""",
  plates=dict(count="poster-count.png", bar="poster-bar.png", hero="poster.png"),
  frames=dict(count=[[540,1000,1.0],[600,1050,1.3],[420,1100,1.4]], bar=[[540,1000,1.0],[540,1000,1.25],[540,700,1.4],[525,960,1.8]], hero=[[300,500,1.8],[320,520,2.2]]),
  grain=(.12,"overlay"), drops=dict(x=800,y=1080,s=.7))
W["riso"] = dict(fonts=["Brico"], style="stamp", ease="none", wrap=True,
  vars="--bg:#F3EEE4;--fg:#0078BF;--hot:#FF48B0;--line:#0078BF;--lw:10px;--campari:#FF48B0;--vermouth:#7A3D8F;--gin:#BFE1F2;--soda:#F3EEE4;--bubble:#0078BF;--paper:#F3EEE4;--badge:#F3EEE4;--srcbg:#F3EEE4;--srcfg:#0078BF",
  css=""".cap{font-family:Brico;font-weight:800;font-stretch:78%;text-transform:uppercase;letter-spacing:-.02em;line-height:.95}
  .cap .row{display:block} .cap .w{background:var(--bg);padding:0 .1em}
  .w b{font-weight:inherit;mix-blend-mode:multiply} .w b.p{color:#FF48B0} .w b.c{color:#0078BF;position:absolute;left:.1em;top:0}
  .tag{font-family:Brico;font-weight:800;font-stretch:85%;text-transform:uppercase;background:var(--bg);color:#0078BF;padding:6px 18px;border:4px solid #FF48B0}
  .tag b{font-weight:inherit;mix-blend-mode:multiply} .tag b.p{color:#FF48B0} .tag b.c{color:#0078BF;position:absolute;left:18px;top:6px}
  .tag.year b.c,.tag.url b.c,.tag.center b.c{left:0} .tag{position:absolute}
  .tag.hot{color:#FF48B0;border-color:#0078BF} .tag.year,.tag.url,.tag.center{border:0;background:none}
  #dots{position:absolute;inset:0;z-index:39;pointer-events:none;opacity:.5;mix-blend-mode:multiply;background-image:radial-gradient(circle,rgba(60,40,80,.10) 1.1px,transparent 1.6px);background-size:7px 7px}""",
  plates=dict(count="riso-count.png", bar="riso-bar.png", hero="riso.png"),
  frames=dict(count=[[540,1000,1.0],[620,950,1.35],[500,1250,1.2]], bar=[[540,1150,1.2],[560,950,1.5],[700,1350,1.4],[570,800,1.9]], hero=[[840,990,1.6],[840,1000,2.0]]),
  body='<div id="dots"></div>', grain=(.10,"multiply"), drops=dict(x=800,y=1080,s=.7))
W["neon"] = dict(fonts=["PJS"], style="neon", ease="none",
  vars="--bg:#16121B;--fg:#FFF3EE;--hot:#FFB547;--line:#FF5A5A;--lw:9px;--campari:#FF3B3B;--vermouth:#B0306A;--gin:#9FE8FF;--soda:#FFF3EE;--bubble:#FFF3EE;--paper:#FFF3EE;--badge:#120d14;--srcbg:rgba(7,6,10,.85);--srcfg:#FFF3EE",
  css=""".cap{font-family:PJS;font-weight:300;letter-spacing:.01em;line-height:1.02;color:var(--fg);text-shadow:0 0 6px #fff,0 0 18px #FF3B3B,0 0 42px #FF3B3B,0 0 90px rgba(255,59,59,.55)}
  .cap .hot{color:#FFF3EE;text-shadow:0 0 6px #fff,0 0 18px #FFB547,0 0 42px #FFB547,0 0 90px rgba(255,181,71,.55)}
  .tag{font-family:PJS;font-weight:300;color:var(--fg);padding:4px 18px;border:3px solid #FF5A5A;border-radius:40px;box-shadow:0 0 18px #FF3B3B,inset 0 0 12px rgba(255,59,59,.5);text-shadow:0 0 10px #FF3B3B}
  .tag.hot{border-color:#FFB547;box-shadow:0 0 18px #FFB547} .tag.year,.tag.url,.tag.center{border:0;box-shadow:none}
  .glassline,.axis,.bottle{filter:drop-shadow(0 0 8px #FF3B3B) drop-shadow(0 0 20px #FF3B3B)} .tick,.marker{filter:drop-shadow(0 0 10px #FFB547)}""",
  plates=dict(count="neon-count.png", bar="neon-bar.png", hero="neon.png"),
  frames=dict(count=[[540,1000,1.0],[480,900,1.5],[500,1000,1.25]], bar=[[540,1000,1.0],[540,800,1.5],[540,900,1.3],[540,760,1.9]], hero=[[650,640,1.5],[650,640,1.9]]),
  grain=(.08,"overlay"), drops=dict(x=800,y=1080,s=.7))
W["papercraft"] = dict(fonts=["Brico"], style="fold", ease="sine.inOut",
  vars="--bg:#2F5D4A;--fg:#1E2A24;--hot:#C8322B;--line:#FAF6EE;--lw:10px;--campari:#C8322B;--vermouth:#7A2E2A;--gin:#E6F2EE;--soda:#FAF6EE;--bubble:#FFFFFF;--paper:#FAF6EE;--badge:#24493A;--srcbg:#FAF6EE;--srcfg:#1E2A24",
  css=""".cap{font-family:Brico;font-weight:800;font-stretch:90%;letter-spacing:-.02em;line-height:1.1;color:var(--fg)}
  .cap .w{margin:6px;padding:4px 22px 10px;background:#FAF6EE;box-shadow:6px 10px 0 rgba(10,30,20,.25);clip-path:polygon(3% 0,97% 0,100% 100%,0 100%)}
  .cap .w.hot{background:var(--hot);color:#FAF6EE}
  .tag{font-family:Brico;font-weight:700;background:#FAF6EE;color:var(--fg);padding:6px 18px;box-shadow:6px 10px 0 rgba(10,30,20,.25)}
  .tag.hot{background:var(--hot);color:#FAF6EE} .tag.year,.tag.url,.tag.center{background:none;box-shadow:none;color:#FAF6EE}""",
  plates=dict(count="papercraft-count.png", bar="papercraft-bar.png", hero="papercraft.png"),
  frames=dict(count=[[540,1000,1.0],[640,950,1.5],[520,1150,1.3]], bar=[[540,1000,1.0],[560,900,1.3],[540,1000,1.15],[600,1300,1.7]], hero=[[640,1100,1.4],[640,1100,1.7]]),
  grain=(.07,"overlay"), drops=dict(x=800,y=1080,s=.7))

def write(name, w):
    css = "\n  ".join(FONTS[f] for f in w["fonts"])
    th = {"plates": {k: f"assets/img-{v}" for k, v in w["plates"].items()}, "frames": w["frames"], "camEase": w["ease"], "style": w["style"], "drops": w.get("drops")}
    if w.get("clips"): th["clips"] = w["clips"]
    js = "window.THEME = " + json.dumps(th) + ";"
    if w.get("wrap"): js += '\n  window.THEME.wrap = w => `<b class="p">${w}</b><b class="c">${w}</b>`;'
    story = "".join(f'<video id="{c["id"]}" class="clip clipv" src="assets/clip-{c["file"]}" data-start="{c["start"]}" data-duration="{c["dur"]}" muted playsinline></video>' for c in w.get("clips", []))
    g = GRAIN.format(o=w["grain"][0], m=w["grain"][1])
    out = f"""<style>
  {css}
  :root {{ {w["vars"]}; }}
  {w["css"]}
</style>
<script>
  {js}
</script>
<!--story-->{story}
<!--body-->
  {w.get("body", "")}
  {g}
"""
    open(f"{name}.html", "w").write(out)

if __name__ == "__main__":
    import sys
    try: CL = json.load(open("clips.json"))
    except FileNotFoundError: CL = {}
    for k, v in CL.items():
        if k in W: W[k]["clips"] = v
    for k in (sys.argv[1:] or W): write(k, W[k]); print("wrote", k)

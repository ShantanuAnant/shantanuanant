#!/usr/bin/env python3
"""Generates every SVG in assets/ (dark + light). Run: python3 scripts/build.py

The SVGs are self-contained: CSS/SMIL animation only, system fonts, no scripts,
so they animate when GitHub serves them as <img>.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,'Times New Roman',serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(
        bg="#0b0e14", panel="#10151d", border="#232b38", rule="#161c26",
        ink="#ece9e1", soft="#b4bac4", muted="#7f8896", faint="#364050",
        accent="#ffb454", up="#3ddc97", down="#ff6b6b", blue="#6cb6ff",
    ),
    "light": dict(
        bg="#faf7f0", panel="#ffffff", border="#e0d9c8", rule="#efe9da",
        ink="#1b1f27", soft="#3f4652", muted="#6b7280", faint="#cfc8b6",
        accent="#c2410c", up="#0f8a5f", down="#c93a3a", blue="#1f5fbf",
    ),
}

REDUCED = "@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, style, body, label):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}"><style>{style}{REDUCED}</style>{body}</svg>\n'
    )


def base_css(t):
    return (
        f".serif{{font-family:{SERIF}}}.sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}"
        f".ink{{fill:{t['ink']}}}.soft{{fill:{t['soft']}}}.muted{{fill:{t['muted']}}}"
        f".faint{{fill:{t['faint']}}}.acc{{fill:{t['accent']}}}.up{{fill:{t['up']}}}"
        f".down{{fill:{t['down']}}}.blue{{fill:{t['blue']}}}"
    )


# ───────────────────────────── hero ─────────────────────────────

GLYPHS = ["<xbrl>", "</ix>", "{ }", "NaN", "₹", "%", ";;", "0x1F", "?", "null", "1952",
          "<td>", ".pdf", "#REF!", "--", "12,34", "&", "N/A", "||", "\\t", "Q3?", ".xls",
          "<tr>", "'", "///", "n.a.", "*", "0.0.", "[ ]", "?!"]

PHRASES = ["pip install nse-xbrl", "pip install mutualfund", "open anantsons.com", "open polonomics.in"]


def hero(t):
    W, H = 1280, 520
    rnd = random.Random(7)
    CW, TX, TY = 13.2, 136, 289          # mono char width, typed-text origin
    COVER = 310
    css = base_css(t) + f"""
.rise{{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}}
@keyframes rise{{from{{opacity:.2;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.f{{animation:flow linear infinite}}
@keyframes flow{{0%{{transform:translateX(0) scaleY(1);opacity:0}}10%{{opacity:1}}
70%{{transform:translateX(386px) scaleY(1);opacity:1}}
100%{{transform:translateX(552px) scaleY(.06);opacity:.85}}}}
.w{{animation:wob ease-in-out infinite alternate}}
@keyframes wob{{from{{transform:translateY(-7px) rotate(-9deg)}}to{{transform:translateY(7px) rotate(9deg)}}}}
.lane{{animation:lane 9s linear infinite}}
@keyframes lane{{from{{transform:translateX(0)}}to{{transform:translateX(432px)}}}}
.gate{{animation:gate 2.4s ease-in-out infinite}}
@keyframes gate{{0%,100%{{opacity:.12}}50%{{opacity:.5}}}}
.live{{animation:live 1.8s ease-in-out infinite}}
@keyframes live{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.blink{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
"""
    # typing timeline: 4 phrases, 16s loop. cover shrinks from the right, caret walks.
    cov, car = [], []
    for i, p in enumerate(PHRASES):
        n, s = len(p), i * 25
        end = (COVER - n * CW) / COVER
        cov += [f"{s}%{{transform:scaleX(1);animation-timing-function:steps({n})}}",
                f"{s + 8}%,{s + 20}%{{transform:scaleX({end:.4f});animation-timing-function:steps({n})}}",
                f"{s + 24}%{{transform:scaleX(1)}}"]
        car += [f"{s}%{{transform:translateX(0);animation-timing-function:steps({n})}}",
                f"{s + 8}%,{s + 20}%{{transform:translateX({n * CW:.1f}px);animation-timing-function:steps({n})}}",
                f"{s + 24}%{{transform:translateX(0)}}"]
        a, b = s, s + 25
        if i == 0:
            css += f"@keyframes ph0{{0%,24.9%{{opacity:1}}25%,100%{{opacity:0}}}}"
        else:
            css += f"@keyframes ph{i}{{0%,{a - .1}%{{opacity:0}}{a}%,{b - .1}%{{opacity:1}}{b}%,100%{{opacity:0}}}}"
        css += f".ph{i}{{animation:ph{i} 16s linear infinite}}"
    css += ("@keyframes cov{" + "".join(cov) + "100%{transform:scaleX(1)}}"
            "@keyframes car{" + "".join(car) + "100%{transform:translateX(0)}}"
            ".cov{animation:cov 16s linear infinite}.car{animation:car 16s linear infinite}"
            "@media (prefers-reduced-motion:reduce){.cov,.car{display:none}}")

    b = []
    b.append(f"""<defs>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<radialGradient id="glow" cx="82%" cy="0%" r="70%"><stop offset="0" stop-color="{t['accent']}" stop-opacity=".16"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
<linearGradient id="fadeR" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".78" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="laneMask" maskUnits="userSpaceOnUse" x="0" y="-70" width="580" height="140"><rect x="6" y="-70" width="574" height="140" fill="url(#fadeR)"/></mask>
</defs>""")
    b.append(f'<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    # ledger paper: ruled lines + double margin rule
    for y in range(40, H, 40):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{t["rule"]}" stroke-width="1"/>')
    b.append(f'<line x1="56" y1="0" x2="56" y2="{H}" stroke="{t["accent"]}" stroke-opacity=".38"/>'
             f'<line x1="61" y1="0" x2="61" y2="{H}" stroke="{t["accent"]}" stroke-opacity=".18"/>')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')

    # header row
    b.append(f'<text x="88" y="76" class="mono muted" font-size="14" letter-spacing="3">DATA LIBRARIES  ·  RELATIONAL DEEP LEARNING  ·  AUTONOMY</text>')
    b.append(f'<circle class="live" cx="1212" cy="71" r="5" fill="{t["up"]}"/>'
             f'<text x="1196" y="76" text-anchor="end" class="mono muted" font-size="14">building anantsons.com + polonomics.in</text>')

    # name + tagline
    b.append(f'<g class="rise"><text x="86" y="170" class="serif ink" font-size="86" font-weight="600" letter-spacing="-1.5">Shantanu '
             f'<tspan class="acc" font-style="italic" font-weight="500">Anantwar</tspan></text></g>')
    b.append(f'<g class="rise" style="animation-delay:.15s"><text x="88" y="226" class="sans soft" font-size="26">'
             f'I turn public data that’s hard to use into libraries people can '
             f'<tspan class="mono acc" font-size="24">pip install</tspan>.</text></g>')

    # terminal chip with typed command
    b.append(f'<g class="rise" style="animation-delay:.3s">'
             f'<rect x="88" y="256" width="{TX - 88 + COVER + 22}" height="52" rx="11" fill="{t["panel"]}" stroke="{t["border"]}"/>'
             f'<text x="108" y="{TY}" class="mono acc" font-size="22" font-weight="700">$</text>')
    for i, p in enumerate(PHRASES):
        op = "" if i == 0 else ' opacity="0"'
        b.append(f'<text x="{TX}" y="{TY}" class="mono ink ph{i}" font-size="22" textLength="{len(p) * CW:.1f}" lengthAdjust="spacing"{op}>{esc(p)}</text>')
    b.append(f'<g transform="translate({TX + COVER},262)"><rect class="cov" x="-{COVER}" width="{COVER}" height="40" fill="{t["panel"]}"/></g>'
             f'<g transform="translate({TX + 2},266)"><g class="car"><rect class="blink" width="11" height="30" rx="2" fill="{t["accent"]}"/></g></g>')
    b.append(f'<text x="{TX + COVER + 46}" y="{TY}" class="sans muted" font-size="19">Indian stock filings  ·  mutual fund NAVs  ·  election results</text></g>')

    # the pipeline band: chaos → parse() → typed rows
    CY = 410
    b.append(f'<g transform="translate(88,{CY})" class="mono" font-size="15">')
    for i in range(34):
        g = rnd.choice(GLYPHS)
        dur = rnd.uniform(9, 15)
        delay = rnd.uniform(0, dur)
        dy = rnd.uniform(-50, 50)
        col = rnd.choices([t["muted"], t["faint"], t["soft"], t["down"]], [5, 4, 2, 1])[0]
        size = rnd.choice([12, 13, 15, 17, 20])
        b.append(f'<g class="f" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s">'
                 f'<g transform="translate(0,{dy:.0f})"><text class="w" style="animation-duration:{rnd.uniform(1.6, 3.4):.1f}s;'
                 f'animation-delay:-{rnd.uniform(0, 3):.1f}s" font-size="{size}" fill="{col}">{esc(g)}</text></g></g>')
    b.append('</g>')

    b.append(f'<g transform="translate(640,{CY})" mask="url(#laneMask)">')
    widths, gap, rgap = [22, 74, 46, 30], 8, 28      # one record = 4 cells; period 216, group repeats every 2 records
    for li, ly in enumerate([-44, -22, 0, 22, 44]):
        b.append(f'<g transform="translate(0,{ly - 5})"><g class="lane">')
        x, rec = -432, 0
        while x < 600:
            for ci, wd in enumerate(widths):
                key = (li * 3 + (rec % 2) * 5) % 7
                col = [t["accent"], t["soft"], t["faint"], t["up"] if key not in (2, 5) else t["down"]][ci]
                opa = [1, .55, 1, .95][ci]
                b.append(f'<rect x="{x}" width="{wd}" height="10" rx="3" fill="{col}" opacity="{opa}"/>')
                x += wd + gap
            x += rgap - gap
            rec += 1
        b.append('</g></g>')
    b.append('</g>')

    # gate
    b.append(f'<line class="gate" x1="640" y1="{CY - 62}" x2="640" y2="{CY + 62}" stroke="{t["accent"]}" stroke-width="10" stroke-linecap="round"/>'
             f'<line x1="640" y1="{CY - 62}" x2="640" y2="{CY + 62}" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round"/>'
             f'<rect x="598" y="{CY - 96}" width="84" height="26" rx="13" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-opacity=".6"/>'
             f'<text x="640" y="{CY - 78}" text-anchor="middle" class="mono acc" font-size="13">parse( )</text>')
    b.append(f'<text x="88" y="{H - 24}" class="mono muted" font-size="13" letter-spacing="1.5">RAW   filings · portals · PDFs · XBRL</text>'
             f'<text x="1216" y="{H - 24}" text-anchor="end" class="mono muted" font-size="13" letter-spacing="1.5">typed rows · one call   CLEAN</text>')
    b.append(f'</g><rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{t["border"]}"/>')
    return svg(W, H, css, "".join(b),
               "Shantanu Anantwar. I turn public data that's hard to use into libraries people can pip install.")


# ───────────────────────────── motifs ─────────────────────────────

def motif_xbrl(t):
    css = """.tg{animation:tg 7s ease-in-out infinite}.br{animation:br 7s cubic-bezier(.2,.7,.2,1) infinite}
@keyframes tg{0%,8%{opacity:.9}22%,88%{opacity:0}100%{opacity:.9}}
@keyframes br{0%,14%{transform:scaleX(0)}34%,86%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}"""
    tags = ["<ix:nonFraction>", "<xbrli:context>", "<in-bse-fin:…>", "</ix:nonFraction>"]
    b = []
    for i, tag in enumerate(tags):
        y, d = 6 + i * 25, i * .22
        b.append(f'<text class="tg mono" x="0" y="{y + 11}" font-size="12" fill="{t["muted"]}" style="animation-delay:{d:.2f}s">{esc(tag)}</text>')
        x = 0
        for wd, col, op in [(34, t["accent"], 1), (86, t["soft"], .6), (52, t["up"] if i != 2 else t["down"], 1)]:
            b.append(f'<g transform="translate({x},{y})"><rect class="br" width="{wd}" height="12" rx="3" fill="{col}" opacity="{op}" '
                     f'style="animation-delay:{d + x / 600:.2f}s"/></g>')
            x += wd + 8
    return css, "".join(b)


def motif_nav(t):
    pts = [(0, 78), (18, 70), (36, 74), (54, 58), (72, 62), (90, 44), (108, 50), (126, 34), (144, 38), (162, 20), (188, 12)]
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    area = d + " L188,96 L0,96 Z"
    css = """.nl{stroke-dasharray:260;animation:nl 6s ease-in-out infinite}.na{animation:na 6s ease-in-out infinite}
.nd{animation:nd 6s ease-in-out infinite}.np{animation:np 1.6s ease-out infinite}
@keyframes nl{0%{stroke-dashoffset:260}45%,88%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes na{0%,30%{opacity:0}55%,88%{opacity:1}100%{opacity:0}}
@keyframes nd{0%,42%{opacity:0}48%,88%{opacity:1}100%{opacity:0}}
@keyframes np{from{transform:scale(1);opacity:.7}to{transform:scale(3.4);opacity:0}}"""
    b = [f'<defs><linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["up"]}" stop-opacity=".32"/>'
         f'<stop offset="1" stop-color="{t["up"]}" stop-opacity="0"/></linearGradient></defs>']
    for y in (24, 48, 72, 96):
        b.append(f'<line x1="0" y1="{y}" x2="196" y2="{y}" stroke="{t["border"]}" stroke-dasharray="2 5"/>')
    b.append(f'<path class="na" d="{area}" fill="url(#ar)"/>'
             f'<path class="nl" d="{d}" fill="none" stroke="{t["up"]}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<g class="nd" transform="translate(188,12)"><circle class="np" r="4" fill="{t["up"]}"/><circle r="4.5" fill="{t["up"]}"/></g>')
    return css, "".join(b)


def motif_candles(t):
    rnd = random.Random(3)
    css = """.cd{animation:cd 6.5s cubic-bezier(.2,.8,.2,1) infinite}.lv{animation:lv 1.4s ease-in-out infinite}
@keyframes cd{0%{transform:scaleY(0);opacity:0}12%,86%{transform:scaleY(1);opacity:1}96%,100%{transform:scaleY(0);opacity:0}}
@keyframes lv{0%,100%{opacity:1}50%{opacity:.2}}"""
    b, mid = [], 70.0
    for i in range(11):
        o = mid
        c = o + rnd.choice([-1, -1, -1, 1, 1]) * rnd.uniform(7, 17) + (56 - o) * .25
        c = max(26, min(90, c))
        hi, lo = min(o, c) - rnd.uniform(3, 9), max(o, c) + rnd.uniform(3, 9)
        col = t["up"] if c < o else t["down"]
        cy = (hi + lo) / 2
        x = 6 + i * 18
        b.append(f'<g transform="translate({x},{cy:.1f})"><g class="cd" style="animation-delay:{i * .14:.2f}s">'
                 f'<line y1="{hi - cy:.1f}" y2="{lo - cy:.1f}" stroke="{col}" stroke-width="1.6"/>'
                 f'<rect x="-5" y="{min(o, c) - cy:.1f}" width="10" height="{max(abs(c - o), 2):.1f}" rx="1.5" fill="{col}"/></g></g>')
        mid = c
    b.append(f'<circle class="lv" cx="156" cy="3" r="4" fill="{t["down"]}"/>'
             f'<text x="166" y="8" class="mono" font-size="12" letter-spacing="1.5" fill="{t["muted"]}">LIVE</text>')
    return css, "".join(b)


def motif_hemicycle(t):
    css = """.st{animation:st 7s ease-in-out infinite}
@keyframes st{0%,4%{opacity:.14;transform:scale(.6)}16%,86%{opacity:1;transform:scale(1)}97%,100%{opacity:.14;transform:scale(.6)}}"""
    b = []
    for r, n in [(36, 9), (53, 13), (70, 17), (87, 21)]:
        for k in range(n):
            a = math.pi * (1 - k / (n - 1))
            x, y = 98 + r * math.cos(a), 98 - r * math.sin(a)
            frac = k / (n - 1)
            col = t["accent"] if frac < .44 else t["faint"] if frac < .56 else t["blue"] if frac < .8 else t["up"]
            b.append(f'<g transform="translate({x:.1f},{y:.1f})"><circle class="st" r="4.6" fill="{col}" style="animation-delay:{frac * 1.6:.2f}s"/></g>')
    return css, "".join(b)


def motif_track(t):
    path = "M6,84 C40,84 38,30 74,30 S108,82 140,74 S168,18 194,18"
    css = """.tk{stroke-dasharray:5 7;animation:tk 1.2s linear infinite}@keyframes tk{to{stroke-dashoffset:-12}}
.cone{animation:cone 1.1s ease-in-out infinite alternate}@keyframes cone{from{opacity:.18}to{opacity:.5}}"""
    b = (f'<path d="{path}" fill="none" stroke="{t["border"]}" stroke-width="20" stroke-linecap="round"/>'
         f'<path class="tk" d="{path}" fill="none" stroke="{t["muted"]}" stroke-width="1.6"/>'
         f'<g><path class="cone" d="M6,0 L46,-17 L46,17 Z" fill="{t["accent"]}"/>'
         f'<rect x="-9" y="-6" width="18" height="12" rx="3.5" fill="{t["accent"]}"/>'
         f'<animateMotion dur="7s" repeatCount="indefinite" rotate="auto" path="{path}" calcMode="linear"/></g>')
    return css, b


def motif_ledger(t):
    """Events arrive on four entity timelines; only the past attends to the readout."""
    rnd = random.Random(11)
    css = """.ev{animation:ev 9s ease-out infinite}.arc{stroke-dasharray:1;animation:arc 9s ease-in-out infinite}
.ro{animation:ro 9s ease-in-out infinite}.cur{animation:cur 9s linear infinite}
@keyframes ev{0%{opacity:0;transform:scale(0)}4%{opacity:1;transform:scale(1.5)}8%,90%{opacity:1;transform:scale(1)}97%,100%{opacity:0;transform:scale(0)}}
@keyframes arc{0%,52%{stroke-dashoffset:1;opacity:0}54%{opacity:.9}70%,90%{stroke-dashoffset:0;opacity:.9}97%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes ro{0%,66%{opacity:.25;transform:scale(.7)}74%{opacity:1;transform:scale(1.25)}80%,90%{opacity:1;transform:scale(1)}97%,100%{opacity:.25;transform:scale(.7)}}
@keyframes cur{0%{transform:translateX(0);opacity:0}3%{opacity:1}50%,90%{transform:translateX(396px);opacity:1}97%,100%{transform:translateX(396px);opacity:0}}"""
    b = []
    lanes = [22, 68, 114, 160]
    names = ["users", "orders", "items", "reviews"]
    RX, RY = 500, 91
    for li, y in enumerate(lanes):
        b.append(f'<text x="0" y="{y + 4}" class="mono" font-size="12" fill="{t["muted"]}">{names[li]}</text>'
                 f'<line x1="64" y1="{y}" x2="466" y2="{y}" stroke="{t["border"]}" stroke-width="1.5"/>')
        xs = sorted(rnd.sample(range(74, 452, 14), 7 + li % 2))
        for x in xs:
            delay = (x - 68) / 396 * 4.5      # the cursor reaches x at this time
            col = [t["accent"], t["blue"], t["up"], t["soft"]][li]
            b.append(f'<g transform="translate({x},{y})"><circle class="ev" r="4.2" fill="{col}" style="animation-delay:{delay:.2f}s"/></g>')
        for x in xs[-3:]:
            c1x, c2x = x + 30, RX - 46
            b.append(f'<path class="arc" pathLength="1" d="M{x},{y} C{c1x},{y} {c2x},{RY} {RX - 13},{RY}" fill="none" '
                     f'stroke="{t["accent"]}" stroke-width="1.3" style="animation-delay:{rnd.uniform(0, .5):.2f}s"/>')
    b.append(f'<g transform="translate(68,0)"><line class="cur" y1="4" y2="178" stroke="{t["accent"]}" stroke-width="1.5" stroke-dasharray="3 4"/></g>')
    b.append(f'<g transform="translate({RX},{RY})"><g class="ro"><circle r="13" fill="{t["accent"]}" opacity=".22"/><circle r="7" fill="{t["accent"]}"/></g></g>'
             f'<text x="{RX}" y="{RY + 36}" text-anchor="middle" class="mono" font-size="12" fill="{t["muted"]}">readout</text>'
             f'<text x="64" y="194" class="mono" font-size="12" fill="{t["muted"]}">time →</text>')
    return css, "".join(b)


# ───────────────────────────── cards ─────────────────────────────

CARD_CSS = """.frame{animation:frame 5s ease-in-out infinite}@keyframes frame{0%,100%{stroke-opacity:.0}50%{stroke-opacity:.55}}"""


def card(t, kind, title, lines, chip, cta, motif, label, w=640, h=336, mscale=1.0):
    mcss, mbody = motif(t)
    css = base_css(t) + CARD_CSS + mcss
    b = [f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t["panel"]}" stroke="{t["border"]}"/>'
         f'<rect class="frame" x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{t["accent"]}"/>'
         f'<rect x="32" y="40" width="22" height="3" rx="1.5" fill="{t["accent"]}"/>'
         f'<text x="64" y="47" class="mono acc" font-size="13" letter-spacing="2.5">{esc(kind)}</text>'
         f'<text x="32" y="104" class="serif ink" font-size="40" font-weight="600" letter-spacing="-.5">{esc(title)}</text>']
    for i, ln in enumerate(lines):
        b.append(f'<text x="32" y="{150 + i * 31}" class="sans soft" font-size="20.5">{esc(ln)}</text>')
    cwid = len(chip) * 9.1 + 30
    b.append(f'<rect x="32" y="{h - 68}" width="{cwid:.0f}" height="38" rx="9" fill="{t["bg"]}" stroke="{t["border"]}"/>'
             f'<text x="47" y="{h - 43}" class="mono ink" font-size="15" textLength="{len(chip) * 9.1:.0f}" lengthAdjust="spacing">'
             f'<tspan class="acc">{esc(chip[0])}</tspan>{esc(chip[1:])}</text>'
             f'<text x="{w - 32}" y="{h - 43}" text-anchor="end" class="mono muted" font-size="14">{esc(cta)} ↗</text>')
    b.append(f'<g transform="translate({w - 32 - 200 * mscale:.0f},26) scale({mscale})">{mbody}</g>')
    return svg(w, h, css, "".join(b), label)


def card_ledger(t):
    W, H = 1296, 372
    mcss, mbody = motif_ledger(t)
    css = base_css(t) + CARD_CSS + mcss
    lines = ["Reads a relational database as a ledger of timestamped events",
             "and pretrains one causal transformer for every entity task,",
             "with no task labels. The task appears only at readout."]
    b = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{t["panel"]}" stroke="{t["border"]}"/>'
         f'<rect class="frame" x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t["accent"]}"/>'
         f'<rect x="36" y="44" width="22" height="3" rx="1.5" fill="{t["accent"]}"/>'
         f'<text x="68" y="51" class="mono acc" font-size="13" letter-spacing="2.5">RESEARCH  ·  ON THE STANFORD RELBENCH LEADERBOARD</text>'
         f'<text x="36" y="116" class="serif ink" font-size="54" font-weight="600" letter-spacing="-1">ledger</text>']
    for i, ln in enumerate(lines):
        b.append(f'<text x="36" y="{164 + i * 31}" class="sans soft" font-size="20.5">{esc(ln)}</text>')
    x = 36
    for big, small in [("3rd of 7", "recommendation"), ("8.75", "MAP"), ("31/31", "tasks valid")]:
        wd = 196
        b.append(f'<rect x="{x}" y="{H - 104}" width="{wd}" height="72" rx="11" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                 f'<text x="{x + 18}" y="{H - 62}" class="serif ink" font-size="30" font-weight="600">{big}</text>'
                 f'<text x="{x + 18}" y="{H - 43}" class="mono muted" font-size="12.5" letter-spacing="1">{small}</text>')
        x += wd + 12
    b.append(f'<text x="{W - 36}" y="{H - 30}" text-anchor="end" class="mono muted" font-size="14">github.com/ShantanuAnant/ledger ↗</text>')
    b.append(f'<g transform="translate(712,74)">{mbody}</g>')
    return svg(W, H, css, "".join(b),
               "ledger: on the Stanford RelBench leaderboard. 3rd of 7 on recommendation, MAP 8.75, 31 of 31 tasks valid.")


CARDS = {
    "card-nse": dict(kind="OPEN SOURCE  ·  PYTHON", title="nse-xbrl", chip="$ pip install nse-xbrl", cta="repo", motif=motif_xbrl,
                     lines=["Parses NSE Integrated Filing XBRL into typed Python:",
                            "about 100 line items across the IFIndAs taxonomy.",
                            "Older NSE libraries don’t read this format."],
                     label="nse-xbrl: parses NSE Integrated Filing XBRL into typed Python. pip install nse-xbrl"),
    "card-mf": dict(kind="OPEN SOURCE  ·  PYTHON", title="mutualfund", chip="$ pip install mutualfund", cta="repo", motif=motif_nav,
                    lines=["The latest NAV of about 14,000 Indian mutual fund",
                           "schemes from AMFI in one call.",
                           "No API key, no login."],
                    label="mutualfund: latest NAV of about 14,000 Indian mutual fund schemes in one call. pip install mutualfund"),
    "card-anantsons": dict(kind="IN PRODUCTION", title="anantsons.com", chip="> runs on nse-xbrl + mutualfund", cta="visit", motif=motif_candles,
                           lines=["Indian market intelligence: equity, IPO and mutual",
                                  "funds, with NSE, BSE, NFO, MCX and CDS",
                                  "in one live view."],
                           label="anantsons.com: Indian market intelligence across NSE, BSE, NFO, MCX and CDS in one live view."),
    "card-polonomics": dict(kind="IN PRODUCTION", title="polonomics.in", chip="> 1952 → today", cta="visit", motif=motif_hemicycle,
                            lines=["Every Lok Sabha election since 1952, plus state",
                                   "results, joined to 1,400+ economic indicators,",
                                   "with constituency maps."],
                            label="polonomics.in: every Lok Sabha election since 1952 joined to 1,400+ economic indicators."),
    "card-baja": dict(kind="OFF THE SCREEN  ·  SAE BAJA INDIA 2026", title="Car A19", chip="▶ watch it drive itself", cta="video", motif=motif_track,
                      w=828, h=464, mscale=1.9,
                      lines=["", "", "",
                             "An off-road Baja buggy we converted to drive itself. A camera on the",
                             "roll cage sees the track, drive-by-wire actuators handle steering,",
                             "throttle and brakes, and an onboard computer runs the control loop.",
                             "Nobody in the seat. It’s the one project here that had to work on dirt."],
                      label="Car A19, SAE BAJA India 2026: an off-road Baja buggy converted to drive itself."),
}


# ───────────────────────────── section headers + footer ─────────────────────────────

def section(t, num, title, note):
    W, H = 1296, 76
    css = base_css(t) + """.ln{animation:ln 1.2s cubic-bezier(.2,.7,.2,1) both}@keyframes ln{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.dot{animation:dot 6s linear infinite}@keyframes dot{0%{transform:translateX(0);opacity:0}6%,92%{opacity:1}100%{transform:translateX(1296px);opacity:0}}"""
    b = (f'<text x="2" y="44" class="mono acc" font-size="17" letter-spacing="1">{num}</text>'
         f'<text x="50" y="46" class="serif ink" font-size="34" font-weight="600" letter-spacing="-.4">{esc(title)}</text>'
         f'<text x="{W - 2}" y="44" text-anchor="end" class="mono muted" font-size="14" letter-spacing="1.5">{esc(note)}</text>'
         f'<rect class="ln" y="66" width="{W}" height="1.5" fill="{t["border"]}"/>'
         f'<rect class="ln" y="65.5" width="42" height="2.5" fill="{t["accent"]}"/>'
         f'<rect class="dot" x="-60" y="65.5" width="60" height="2.5" rx="1" fill="{t["accent"]}" opacity=".8"/>')
    return svg(W, H, css, b, f"{num} {title}")


STACK = ["Python", "PyTorch", "pandas", "OpenCV", "PostgreSQL", "JavaScript", "Linux"]


def footer(t):
    W, H = 1296, 64
    unit = "".join(f"{s}   ·   " for s in STACK)
    n = len(unit)
    ulen = n * 10.2
    reps = int(W / ulen) + 2
    css = base_css(t) + f".mq{{animation:mq 26s linear infinite}}@keyframes mq{{to{{transform:translateX(-{ulen:.1f}px)}}}}"
    b = [f'<defs><linearGradient id="fe" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".12" stop-color="#fff"/>'
         f'<stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
         f'<mask id="fm"><rect width="{W}" height="{H}" fill="url(#fe)"/></mask></defs>'
         f'<line x1="0" y1="1" x2="{W}" y2="1" stroke="{t["border"]}"/><line x1="0" y1="{H - 1}" x2="{W}" y2="{H - 1}" stroke="{t["border"]}"/>'
         f'<g mask="url(#fm)"><g class="mq">']
    for r in range(reps):
        b.append(f'<text x="{r * ulen:.1f}" y="38" class="mono muted" font-size="17" textLength="{ulen:.1f}" lengthAdjust="spacing" '
                 f'xml:space="preserve">{esc(unit)}</text>')
    b.append('</g></g>')
    return svg(W, H, css, "".join(b), "Stack: " + ", ".join(STACK))


SECTIONS = [("01", "Research", "RELATIONAL DEEP LEARNING"), ("02", "Open source", "PIP INSTALL"),
            ("03", "In production", "LIVE"), ("04", "Off the screen", "AUTONOMY"), ("05", "Activity", "LAST 12 MONTHS")]


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        files = {"hero": hero(t), "card-ledger": card_ledger(t), "footer": footer(t)}
        for key, c in CARDS.items():
            files[key] = card(t, **c)
        for num, title, note in SECTIONS:
            files[f"sec-{num}"] = section(t, num, title, note)
        for key, content in files.items():
            (OUT / f"{key}-{name}.svg").write_text(content, encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs")


if __name__ == "__main__":
    main()

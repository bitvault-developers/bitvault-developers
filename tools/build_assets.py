#!/usr/bin/env python3
"""Build the animated SVGs for the BitVault GitHub profile (bitvault.club theme).

Writes assets/hero.svg, terminal.svg, divider.svg, footer.svg, header-*.svg and card-*.svg.
Run: python3 tools/build_assets.py
"""
import random
from pathlib import Path

from svgkit import (BG, BORDER, CARD, CYAN, GOLD, GOLD_DARK, GOLD_GRAD, GOLD_LIGHT, GREEN, MUTED,
                    NEON_GREEN, RED, TEXT, coin_href, font_css, svg, t)

OUT = Path(__file__).resolve().parents[1] / "assets"
random.seed(31338)  # same output every run


def diamond(cx, cy, r, fill=GOLD, extra=""):
    return (f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="{fill}" '
            f'transform="rotate(45 {cx} {cy})" {extra}/>')


def matrix(width, height, step=24, line=16):
    rows = height // line + 1
    cols = []
    chars = "01ABCDEF0123456789BVT"
    for i, x in enumerate(range(8, width, step)):
        col = "".join(random.choice(chars) for _ in range(rows))
        col = col + col  # repeat so the loop is seamless
        dur = random.uniform(9, 22)
        op = random.uniform(0.07, 0.22)
        fill = GOLD if random.random() < 0.18 else NEON_GREEN
        tspans = "".join(f'<tspan x="{x}" dy="{line}">{c}</tspan>' for c in col)
        cols.append(f'<text class="m fall" style="animation-duration:{dur:.1f}s;'
                    f'animation-delay:-{random.uniform(0, dur):.1f}s" font-size="12" '
                    f'fill="{fill}" opacity="{op:.2f}" y="{-rows * line}">{tspans}</text>')
    return "".join(cols), rows * line


def hero():
    W, H = 1200, 460
    cols, period = matrix(W, H)
    letters = "[ ENTERING_THE_DIGITAL_DIMENSION ]"
    full = 560
    steps = ";".join(str(round(full * i / len(letters))) for i in range(len(letters) + 1))
    keytimes = ";".join(f"{0.45 * i / len(letters):.4f}" for i in range(len(letters) + 1))
    chips = [("11", "$ALGORITHMS"), ("2", "$CHAINS"), ("3", "$COINS"), ("25", "$APPS")]
    chip_w, gap = 168, 16
    x0 = (W - (len(chips) * chip_w + (len(chips) - 1) * gap)) / 2
    chip_svg = ""
    for i, (n, label) in enumerate(chips):
        x = x0 + i * (chip_w + gap)
        chip_svg += (f'<g class="chip" style="animation-delay:{i * 0.25:.2f}s">'
                     f'<rect x="{x}" y="364" width="{chip_w}" height="34" rx="3" fill="{BG}" fill-opacity=".85" '
                     f'stroke="{GOLD}" stroke-opacity=".55"/>'
                     f'<text class="m" x="{x + chip_w / 2}" y="386" text-anchor="middle" font-size="13" '
                     f'font-weight="700" fill="{GOLD}" letter-spacing="1">{n} {label}</text></g>')
    hud_l = [("◆", "BITVAULT_OS v1.0", GOLD), ("", "NET: L1_RUNNING", MUTED), ("", "CHAIN: BVM20 · 31338", MUTED),
             ("●", "SYSTEM_OPERATIONAL", GREEN), ("●", "TX_PENDING", GOLD)]
    hud = ""
    for i, (dot, txt, col) in enumerate(hud_l):
        y = 30 + i * 17
        cls = ' class="blink"' if txt == "TX_PENDING" else ""
        if dot == "●":
            hud += f'<circle cx="27" cy="{y - 4}" r="3.5" fill="{col}"{cls}/>'
        elif dot == "◆":
            hud += diamond(27, y - 4, 3.2)
        hud += f'<text class="m" x="38" y="{y}" font-size="11" fill="{col}">{t(txt)}</text>'
    hud_r = ["TIP: LIVE", "PEERS: P2P", "ALGO: 11 / PoBV", "BLOCK TIME: 60s"]
    for i, txt in enumerate(hud_r):
        hud += f'<text class="m" x="{W - 24}" y="{30 + i * 17}" font-size="11" fill="{MUTED}" text-anchor="end">{t(txt)}</text>'
    tags = [(250, 92, "BLOCK_SYNC", 0), (952, 74, "CONTRACT_CALL", 1.3), (1010, 300, "CONTRACT_CALL", 2.6),
            (150, 318, "HASH_FOUND", 3.4)]
    tag_svg = ""
    for x, y, txt, d in tags:
        w = len(txt) * 7.4 + 26
        tag_svg += (f'<g class="tag" style="animation-delay:{d}s"><rect x="{x}" y="{y}" width="{w}" height="18" '
                    f'fill="{BG}" stroke="{GOLD}" stroke-opacity=".5"/>'
                    f'<text class="m" x="{x + 8}" y="{y + 13}" font-size="10" fill="{GOLD}">▸ {txt}</text></g>'
                    .replace("▸", "&gt;"))
    css = font_css("p400", "p900", "m400", "m700") + f"""
.fall{{animation:fall linear infinite}}
@keyframes fall{{from{{transform:translateY(0)}}to{{transform:translateY({period}px)}}}}
.float{{animation:float 6s ease-in-out infinite}}
.float2{{animation:float 6s ease-in-out -3s infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-12px)}}}}
.halo{{animation:halo 4s ease-in-out infinite}}
@keyframes halo{{0%,100%{{opacity:.35}}50%{{opacity:.75}}}}
.glow{{animation:glow 3.2s ease-in-out infinite}}
@keyframes glow{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
.blink{{animation:blink 1.1s steps(2,start) infinite}}
@keyframes blink{{to{{visibility:hidden}}}}
.scan{{animation:scan 7s linear infinite}}
@keyframes scan{{from{{transform:translateY(-20px)}}to{{transform:translateY({H + 20}px)}}}}
.chip{{animation:chip 4s ease-in-out infinite}}
@keyframes chip{{0%,100%{{opacity:.8}}50%{{opacity:1}}}}
.tag{{opacity:0;animation:tag 6s ease-in-out infinite}}
@keyframes tag{{0%,100%{{opacity:0}}15%,55%{{opacity:.9}}70%{{opacity:0}}}}
"""
    coin = coin_href()
    body = f"""<defs>{GOLD_GRAD}
<radialGradient id="vig" cx=".5" cy=".5" r=".55"><stop offset="0" stop-color="{BG}" stop-opacity=".92"/>
<stop offset=".6" stop-color="{BG}" stop-opacity=".55"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{GOLD}" stop-opacity=".55"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
<linearGradient id="scanl" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset=".5" stop-color="{GOLD}" stop-opacity=".35"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="16"/></clipPath>
<clipPath id="type"><rect x="{(W - full) / 2}" y="96" height="30" width="0">
<animate attributeName="width" values="{steps};{full}" keyTimes="{keytimes};1" dur="7s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>
<image id="coin" width="150" height="150" href="{coin}"/>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="{BG}"/>
<g>{cols}</g>
<rect width="{W}" height="{H}" fill="url(#vig)"/>
<rect class="scan" y="0" width="{W}" height="2" fill="url(#scanl)"/>
{tag_svg}
<g class="float"><circle class="halo" cx="122" cy="190" r="105" fill="url(#halo)"/><use href="#coin" x="47" y="115"/></g>
<g class="float2"><circle class="halo" cx="1078" cy="190" r="105" fill="url(#halo)"/><use href="#coin" x="1003" y="115"/></g>
{hud}
<text class="m" x="{W / 2}" y="117" text-anchor="middle" font-size="15" fill="{GOLD}" letter-spacing="3" clip-path="url(#type)">{letters}</text>
<text class="p glow" x="{W / 2}" y="238" text-anchor="middle" font-size="122" font-weight="900" fill="{GOLD}" letter-spacing="4" filter="url(#blur)">BITVAULT</text>
<text class="p" x="{W / 2}" y="238" text-anchor="middle" font-size="122" font-weight="900" fill="url(#gold)" letter-spacing="4">BITVAULT</text>
<text class="m" x="{W / 2}" y="282" text-anchor="middle" font-size="22" font-weight="700" fill="{GOLD}" letter-spacing="4">PROOF-OF-WORK L1 · BVM20 · BVUSD</text>
{diamond(W / 2 - 236, 323, 7)}
<text class="p" x="{W / 2}" y="334" text-anchor="middle" font-size="31" fill="#D1D5DB" letter-spacing="1">The Future of Blockchain</text>
{diamond(W / 2 + 236, 323, 7)}
{chip_svg}
<text class="m" x="{W / 2}" y="438" text-anchor="middle" font-size="11" fill="{MUTED}" letter-spacing="2">NETWORK RUNNING SINCE 28 AUGUST 2026 · OFFICIAL LAUNCH 7 FEBRUARY 2027</text>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{GOLD}" stroke-opacity=".35"/>"""
    return svg(W, H, body, css, "BitVault: Proof-of-Work L1, BVM20 and BVUSD. The Future of Blockchain.")


def terminal():
    W, H = 1200, 330
    lines = [
        [("$ ", GREEN), ("./bitvault --about", TEXT)],
        [("> L1      ", GOLD), ("Proof-of-Work chain · 11 mining algorithms · live since 28 Aug 2026", TEXT)],
        [("> BVM20   ", GOLD), ("EVM Layer 2 · chainId 31338 · explorer, RPC, faucet and bridge", TEXT)],
        [("> SKILLS  ", GOLD), ("157 free AI agent skills in 15 plugins for Claude Code and more", TEXT)],
        [("> APPS    ", GOLD), ("BVTWallet live · 25 apps · official launch 7 Feb 2027", TEXT)],
        [("> MISSION ", GOLD), ("\"No human left behind in the digital revolution\"", GOLD_LIGHT)],
    ]
    cycle = 16.0
    css = font_css("m400", "m700") + """
.blink{animation:blink 1s steps(2,start) infinite}@keyframes blink{to{visibility:hidden}}
"""
    rows = ""
    for i, parts in enumerate(lines):
        start = 0.6 + i * 1.3
        p0 = start / cycle * 100
        p1 = (start + 0.35) / cycle * 100
        css += (f".l{i}{{opacity:0;animation:l{i} {cycle}s linear infinite}}"
                f"@keyframes l{i}{{0%,{p0:.2f}%{{opacity:0;transform:translateX(-8px)}}"
                f"{p1:.2f}%,92%{{opacity:1;transform:translateX(0)}}97%,100%{{opacity:0}}}}")
        y = 92 + i * 36
        spans = "".join(f'<tspan fill="{c}">{t(s)}</tspan>' for s, c in parts)
        rows += f'<text class="m l{i}" x="34" y="{y}" font-size="17" xml:space="preserve">{spans}</text>'
    last_y = 92 + len(lines) * 36
    pc = (0.6 + len(lines) * 1.3) / cycle * 100
    css += (f".lc{{opacity:0;animation:lc {cycle}s linear infinite}}"
            f"@keyframes lc{{0%,{pc:.2f}%{{opacity:0}}{pc + 1:.2f}%,96%{{opacity:1}}100%{{opacity:0}}}}")
    rows += (f'<g class="lc"><text class="m" x="34" y="{last_y}" font-size="17" fill="{GREEN}">$</text>'
             f'<rect class="blink" x="56" y="{last_y - 15}" width="10" height="19" fill="{GOLD}"/></g>')
    body = f"""<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="#0B0B0E" stroke="{BORDER}"/>
<path d="M14 .5h{W - 28}a13.5 13.5 0 0 1 13.5 13.5v26H.5V14A13.5 13.5 0 0 1 14 .5z" fill="#141418"/>
<line x1="0" y1="40" x2="{W}" y2="40" stroke="{BORDER}"/>
<circle cx="24" cy="20" r="6" fill="{RED}"/><circle cx="44" cy="20" r="6" fill="{GOLD}"/><circle cx="64" cy="20" r="6" fill="{GREEN}"/>
<text class="m" x="{W / 2}" y="25" text-anchor="middle" font-size="13" fill="{MUTED}">bitvault@os: ~/about</text>
<text class="m" x="{W - 24}" y="25" text-anchor="end" font-size="11" fill="{GOLD}" opacity=".8">BITVAULT_OS v1.0</text>
{rows}"""
    return svg(W, H, body, css, "About BitVault: Proof-of-Work L1, BVM20 Layer 2, 157 free AI agent skills, BVTWallet and 25 apps.")


def divider():
    W, H = 1200, 28
    css = """.run{animation:run 5s linear infinite}@keyframes run{from{transform:translateX(-300px)}to{transform:translateX(1200px)}}"""
    body = f"""<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/>
<stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>
<line x1="0" y1="14" x2="{W}" y2="14" stroke="{BORDER}" stroke-width="2"/>
<rect class="run" x="0" y="13" width="300" height="2" fill="url(#g)"/>
{diamond(W / 2, 14, 6, BG, f'stroke="{GOLD}" stroke-width="2"')}{diamond(W / 2, 14, 2.5)}"""
    return svg(W, H, body, css, "")


def header(num, label, sub):
    W, H = 1200, 72
    text = f"[ {num} ] {label}"
    tw = 22 + len(text) * 16.6  # JetBrains Mono: 0.6 em advance + 1 px letter-spacing at 26 px
    line_x = tw + 34
    css = font_css("m400", "m700") + f"""
.blink{{animation:blink 1s steps(2,start) infinite}}@keyframes blink{{to{{visibility:hidden}}}}
.sweep{{animation:sweep 6s ease-in-out infinite}}@keyframes sweep{{0%{{transform:translateX(0)}}60%,100%{{transform:translateX({W - line_x - 24:.0f}px)}}}}"""
    body = f"""<defs><linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/>
<stop offset=".5" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect x="{line_x}" y="0" width="{W - line_x - 20}" height="{H}"/></clipPath></defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="{BG}" stroke="{BORDER}"/>
<rect x="0" y="10" width="4" height="{H - 20}" rx="2" fill="{GOLD}"/>
<text class="m" x="22" y="38" font-size="26" font-weight="700" fill="{GOLD}" letter-spacing="1">[ {num} ] <tspan fill="{TEXT}">{t(label)}</tspan></text>
<rect class="blink" x="{tw + 6:.1f}" y="16" width="13" height="26" fill="{GOLD}"/>
<text class="m" x="22" y="60" font-size="12" fill="{MUTED}" letter-spacing="2">{t(sub)}</text>
<line x1="{line_x:.1f}" y1="29" x2="{W - 20}" y2="29" stroke="{BORDER}" stroke-width="2"/>
<g clip-path="url(#c)"><rect class="sweep" x="{line_x - 160:.1f}" y="28" width="160" height="2" fill="url(#s)"/></g>"""
    return svg(W, H, body, css, f"{num} {label}")


ICONS = {
    "chain": lambda: (f'<rect x="4" y="16" width="14" height="14" rx="2"/><rect x="25" y="16" width="14" height="14" rx="2"/>'
                      f'<path d="M18 23h7M39 23h3"/><rect x="15" y="2" width="14" height="10" rx="2" opacity=".5"/>'
                      f'<rect x="15" y="34" width="14" height="10" rx="2" opacity=".5"/>'),
    "hex": lambda: '<path d="M22 2l18 10v20L22 42 4 32V12z"/><path d="M22 12l9 5v10l-9 5-9-5V17z"/>',
    "spark": lambda: '<path d="M22 2l4.5 15.5L42 22l-15.5 4.5L22 42l-4.5-15.5L2 22l15.5-4.5z"/>',
    "wallet": lambda: '<rect x="3" y="10" width="38" height="28" rx="4"/><path d="M3 18h38"/><rect x="28" y="23" width="13" height="8" rx="2"/>',
    "pick": lambda: '<path d="M10 40L30 14"/><path d="M14 8c9-6 21-3 27 7"/><path d="M14 8c4 2 8 5 10 9"/><path d="M41 15c-4-1-8-1-11 1"/>',
    "grid": lambda: ('<rect x="3" y="3" width="16" height="16" rx="4"/><rect x="25" y="3" width="16" height="16" rx="4"/>'
                     '<rect x="3" y="25" width="16" height="16" rx="4"/><rect x="25" y="25" width="16" height="16" rx="4"/>'),
}


def card(i, icon, tag, title, desc, cta, status=None):
    W, H = 400, 210
    css = font_css("p400", "p600", "m700") + f"""
.run{{animation:run 5s linear infinite;animation-delay:-{i * 0.8:.1f}s}}@keyframes run{{from{{stroke-dashoffset:100}}to{{stroke-dashoffset:0}}}}
.pulse{{animation:pulse 2s ease-in-out infinite}}@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.ico{{animation:ico 5s ease-in-out infinite}}@keyframes ico{{0%,100%{{opacity:.85}}50%{{opacity:1}}}}"""
    d1, d2 = desc
    st = ""
    if status:
        st = (f'<circle class="pulse" cx="{W - 70}" cy="181" r="4" fill="{GREEN}"/>'
              f'<text class="m" x="{W - 60}" y="185" font-size="11" font-weight="700" fill="{GREEN}">{t(status)}</text>')
    body = f"""<defs>{GOLD_GRAD}<linearGradient id="b" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{GOLD_LIGHT}"/><stop offset="1" stop-color="{GOLD_DARK}"/></linearGradient>
<radialGradient id="corner" cx="1" cy="0" r="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".14"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="url(#corner)"/>
<rect class="run" x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="none" stroke="url(#b)" stroke-width="2" pathLength="100" stroke-dasharray="16 84" stroke-linecap="round"/>
<g class="ico" transform="translate(26 24)" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">{ICONS[icon]()}</g>
<text class="m" x="{W - 24}" y="40" text-anchor="end" font-size="11" font-weight="700" fill="{GOLD}" letter-spacing="1">[ {t(tag)} ]</text>
<text class="p" x="26" y="106" font-size="25" font-weight="600" fill="{TEXT}">{t(title)}</text>
<text class="p" x="26" y="133" font-size="14.5" fill="{MUTED}">{t(d1)}</text>
<text class="p" x="26" y="154" font-size="14.5" fill="{MUTED}">{t(d2)}</text>
<text class="m" x="26" y="185" font-size="12" font-weight="700" fill="{CYAN}" letter-spacing="1">{t(cta)} -&gt;</text>
{st}"""
    return svg(W, H, body, css, f"{title}: {d1} {d2}")


CARDS = [
    ("l1", "chain", "L1_CHAIN", "BitVault L1", ("Proof-of-Work · 11 mining algorithms", "PoBV consensus · 60 s blocks"), "NODE SOFTWARE", "LIVE"),
    ("bvm20", "hex", "L2_EVM", "BVM20", ("EVM Layer 2 · chainId 31338", "Explorer, RPC, faucet and bridge"), "EXPLORER", "LIVE"),
    ("skills", "spark", "AI_AGENTS", "BVT Skills", ("157 free skills in 15 plugins", "for Claude Code and AI agents"), "GET THE SKILLS", None),
    ("wallet", "wallet", "WALLET", "BVTWallet", ("Official Android releases", "Verify SHA-256 before installing"), "DOWNLOAD", "LIVE"),
    ("pool", "pick", "MINING", "BVT Pool", ("Mine BVT and partner coins", "bitvaultpool.com"), "START MINING", "LIVE"),
    ("apps", "grid", "ECOSYSTEM", "BitVault Apps", ("25 apps, one wallet and identity", "bitvaultapp.club"), "SEE THE APPS", None),
]


def footer():
    W, H = 1200, 150
    css = font_css("p400", "m700") + f"""
.pulse{{animation:pulse 3s ease-in-out infinite}}@keyframes pulse{{0%,100%{{opacity:.6}}50%{{opacity:1}}}}"""
    q = '"NO HUMAN LEFT BEHIND IN THE DIGITAL REVOLUTION"'
    body = f"""<defs><linearGradient id="sh" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">
<stop offset="0" stop-color="{GOLD_DARK}"/><stop offset=".45" stop-color="{GOLD}"/><stop offset=".5" stop-color="#FFF6DA"/><stop offset=".55" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD_DARK}"/>
<animateTransform attributeName="gradientTransform" type="translate" values="-{W};{W}" dur="5s" repeatCount="indefinite"/></linearGradient></defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>
{diamond(W / 2, 22, 6)}
<text class="m" x="{W / 2}" y="70" text-anchor="middle" font-size="22" font-weight="700" fill="url(#sh)" letter-spacing="3">{t(q)}</text>
<text class="p pulse" x="{W / 2}" y="108" text-anchor="middle" font-size="15" fill="{MUTED}">BitVault Founding Team  ·  bitvault.club  ·  support@bitvault.club</text>
<line x1="{W / 2 - 160}" y1="132" x2="{W / 2 + 160}" y2="132" stroke="{GOLD}" stroke-opacity=".35"/>"""
    return svg(W, H, body, css, "No human left behind in the digital revolution. BitVault Founding Team.")


HEADERS = [
    ("01", "ABOUT_US", "WHO WE ARE AND WHAT WE BUILD"),
    ("02", "ECOSYSTEM", "CHAIN · LAYER 2 · WALLET · POOL · APPS · AI SKILLS"),
    ("03", "LIVE_BLOCKCHAIN", "REAL NUMBERS FROM API.BITVAULT.CLUB, REFRESHED BY GITHUB ACTIONS"),
    ("04", "OPEN_SOURCE", "FREE TOOLS ANYONE CAN USE"),
    ("05", "ACTIVITY", "OUR CONTRIBUTION GRAPH, EATEN BY A GOLD SNAKE"),
    ("06", "CONNECT", "OFFICIAL CHANNELS ONLY"),
]


def main():
    OUT.mkdir(exist_ok=True)
    files = {"hero.svg": hero(), "terminal.svg": terminal(), "divider.svg": divider(), "footer.svg": footer()}
    for num, label, sub in HEADERS:
        files[f"header-{label.lower().replace('_', '-')}.svg"] = header(num, label, sub)
    for i, (slug, icon, tag, title, desc, cta, status) in enumerate(CARDS):
        files[f"card-{slug}.svg"] = card(i, icon, tag, title, desc, cta, status)
    for name, data in files.items():
        (OUT / name).write_text(data)
        print(f"{name:32} {len(data) / 1024:7.1f} KB")


if __name__ == "__main__":
    main()

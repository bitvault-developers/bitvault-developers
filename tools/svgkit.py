"""Shared pieces for the BitVault profile SVGs: theme colours, embedded fonts, coin."""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent

# bitvault.club theme
BG = "#0F0F12"
CARD = "#16161B"
BORDER = "#2A2A2F"
GOLD = "#F5C15C"
GOLD_DARK = "#D4A017"
GOLD_LIGHT = "#FFE7A8"
TEXT = "#FFFFFF"
MUTED = "#9CA3AF"
GREEN = "#22C55E"
NEON_GREEN = "#00FF94"
CYAN = "#00D4FF"
MAGENTA = "#FF2EC8"
RED = "#FF5F57"


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


def font_css(*names):
    """@font-face rules for the subset fonts. Names: p400 p600 p900 m400 m700."""
    family = {"p400": ("P", 400), "p600": ("P", 600), "p900": ("P", 900),
              "m400": ("M", 400), "m700": ("M", 700)}
    out = []
    for n in names:
        fam, weight = family[n]
        out.append(
            "@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"
            % ("BVP" if fam == "P" else "BVM", weight, b64(HERE / "fonts" / f"{n}.woff2")))
    out.append(".p{font-family:'BVP',Poppins,'Segoe UI',sans-serif}"
               ".m{font-family:'BVM','JetBrains Mono',Consolas,monospace}")
    return "".join(out)


def coin_href():
    return "data:image/png;base64," + b64(HERE / "coin.png")


def t(s):
    return escape(s)


def svg(width, height, body, css="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{t(title)}">'
            f'<title>{t(title)}</title><style>{css}</style>{body}</svg>\n')


GOLD_GRAD = (f'<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{GOLD_LIGHT}"/><stop offset=".45" stop-color="{GOLD}"/>'
             f'<stop offset="1" stop-color="{GOLD_DARK}"/></linearGradient>')

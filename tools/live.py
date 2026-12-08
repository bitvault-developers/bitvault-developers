#!/usr/bin/env python3
"""Make live.svg: real BitVault L1 numbers from api.bitvault.club, plus BVT Skills stars.

Run by .github/workflows/live.yml. Standard library only.
  python3 tools/live.py --last last.json --out out/
If the chain API does not answer, the card keeps the last good numbers and says so.
"""
import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svgkit import BG, BORDER, CARD, GOLD, GOLD_GRAD, GREEN, MUTED, TEXT, font_css, svg, t  # noqa: E402

UA = "bitvault-profile-card/1.0 (+https://github.com/bitvault-developers)"


def get(url, token=None):
    headers = {"User-Agent": UA, "Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
        return json.loads(r.read().decode())


def hashrate(h):
    for unit in ("H/s", "kH/s", "MH/s", "GH/s", "TH/s", "PH/s"):
        if h < 1000:
            return f"{h:.2f} {unit}"
        h /= 1000
    return f"{h:.2f} EH/s"


def collect(last):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    data = dict(last or {})
    data["checked"] = now
    try:
        chain = get("https://api.bitvault.club/api/chain")
        stats = get("https://api.bitvault.club/api/stats")
        data.update({
            "height": int(chain["height"]),
            "hashrate": float(chain["hashrate"]),
            "difficulty": float(chain["difficulty"]),
            "peers": int(chain["connections"]),
            "node": str(chain.get("subversion", "")).strip("/"),
            "target": int(stats.get("targetBlockTime", 60)),
            "median": stats.get("medianBlockTime100"),
            "chain_ok": now,
        })
        data["fresh"] = True
    except Exception as e:  # keep the last good numbers
        print(f"chain API did not answer: {e}", file=sys.stderr)
        data["fresh"] = False
    try:
        repo = get("https://api.github.com/repos/bitvault-developers/bvt-skills", os.environ.get("GH_TOKEN"))
        data["stars"] = int(repo["stargazers_count"])
        data["forks"] = int(repo["forks_count"])
    except Exception as e:
        print(f"GitHub API did not answer: {e}", file=sys.stderr)
    return data


def card(d):
    W, H = 1200, 270
    fresh = d.get("fresh") and "height" in d
    state, state_col = ("LIVE_BLOCKCHAIN", GREEN) if fresh else ("LAST_KNOWN_VALUES", GOLD)
    height = d.get("height")
    boxes = [
        ("BLOCK HEIGHT", f"{height:,}" if height else "-", "BitVault L1 main chain"),
        ("NETWORK HASHRATE", hashrate(d["hashrate"]) if "hashrate" in d else "-", "all algorithms"),
        ("DIFFICULTY", f"{d['difficulty']:.2f}" if "difficulty" in d else "-", "current"),
        ("PEERS", str(d.get("peers", "-")), "node connections"),
        ("BVT SKILLS", "157", f"free AI skills · {d['stars']} GitHub star{'' if d['stars'] == 1 else 's'}" if "stars" in d else "free AI agent skills"),
    ]
    css = font_css("p400", "p600", "m400", "m700") + """
.pulse{animation:pulse 1.6s ease-in-out infinite}@keyframes pulse{0%,100%{opacity:1}50%{opacity:.2}}
.belt{animation:belt 12s linear infinite}@keyframes belt{from{transform:translateX(0)}to{transform:translateX(-%dpx)}}
.new{animation:new 2s ease-in-out infinite}@keyframes new{0%%,100%%{opacity:.55}50%%{opacity:1}}
"""
    bw, gap = 214, 15
    x0 = (W - (5 * bw + 4 * gap)) / 2
    out = ""
    for i, (label, value, sub) in enumerate(boxes):
        x = x0 + i * (bw + gap)
        out += (f'<rect x="{x}" y="58" width="{bw}" height="94" rx="10" fill="{CARD}" stroke="{BORDER}"/>'
                f'<text class="m" x="{x + 16}" y="82" font-size="11" fill="{MUTED}" letter-spacing="1.5">{t(label)}</text>'
                f'<text class="p" x="{x + 16}" y="120" font-size="28" font-weight="600" fill="url(#gold)">{value}</text>'
                f'<text class="m" x="{x + 16}" y="140" font-size="10" fill="{MUTED}">{t(sub)}</text>')
    # block belt: real heights up to the current tip
    blk_w, blk_gap, n = 112, 14, 9
    step = blk_w + blk_gap
    belt = ""
    if height:
        heights = list(range(height - n + 1, height + 1))
        for rep in range(2):
            for j, h in enumerate(heights):
                x = 24 + (rep * n + j) * step
                tip = j == n - 1
                stroke = GOLD if tip else BORDER
                cls = ' class="new"' if tip else ""
                belt += (f'<g{cls}><rect x="{x}" y="172" width="{blk_w}" height="36" rx="6" fill="{BG}" stroke="{stroke}"/>'
                         f'<text class="m" x="{x + blk_w / 2}" y="195" text-anchor="middle" font-size="12" '
                         f'fill="{GOLD if tip else TEXT}">#{h:,}</text></g>')
                if not (rep == 1 and j == n - 1):
                    belt += f'<line x1="{x + blk_w}" y1="190" x2="{x + step}" y2="190" stroke="{GOLD}" stroke-opacity=".5"/>'
    css = css.replace("%dpx", f"{n * step}px").replace("%%", "%")
    median = d.get("median")
    foot = f"node {d.get('node', '-')} · target block time {d.get('target', 60)} s"
    if median:
        foot += f" · median of the last 100 blocks {median} s"
    foot += f" · checked {d.get('checked', '-')}"
    if not fresh and d.get("chain_ok"):
        foot += f" · chain API last answered {d['chain_ok']}"
    foot += " · source api.bitvault.club"
    body = f"""<defs>{GOLD_GRAD}<clipPath id="bc"><rect x="20" y="160" width="{W - 40}" height="60"/></clipPath></defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="#0B0B0E" stroke="{BORDER}"/>
<circle class="pulse" cx="32" cy="30" r="6" fill="{state_col}"/>
<text class="m" x="46" y="35" font-size="15" font-weight="700" fill="{state_col}" letter-spacing="2">{state}</text>
<text class="m" x="{W - 24}" y="35" text-anchor="end" font-size="12" fill="{GOLD}" letter-spacing="2">BITVAULT L1 · PROOF-OF-WORK · 11 ALGORITHMS</text>
{out}
<g clip-path="url(#bc)"><g class="belt">{belt}</g></g>
<rect x="20" y="160" width="40" height="60" fill="#0B0B0E" opacity=".85"/><rect x="{W - 60}" y="160" width="40" height="60" fill="#0B0B0E" opacity=".85"/>
<text class="m" x="{W / 2}" y="247" text-anchor="middle" font-size="11" fill="{MUTED}">{t(foot)}</text>"""
    return svg(W, H, body, css, f"BitVault L1: block {height:,}" if height else "BitVault L1 live card")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--last", default="")
    ap.add_argument("--out", default="out")
    ap.add_argument("--seed", default="", help="JSON file with known values (no network)")
    a = ap.parse_args()
    last = {}
    if a.last and Path(a.last).exists() and Path(a.last).stat().st_size:
        last = json.loads(Path(a.last).read_text())
    data = json.loads(Path(a.seed).read_text()) if a.seed else collect(last)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "live.json").write_text(json.dumps(data, indent=2) + "\n")
    (out / "live.svg").write_text(card(data))
    print(f"live.svg written: fresh={data.get('fresh')} height={data.get('height')}")


if __name__ == "__main__":
    main()

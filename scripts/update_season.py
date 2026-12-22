#!/usr/bin/env python3
"""Generate the seasonal cassette hero images (light + dark) for the profile README.

Usage:
  python scripts/update_season.py                 # current season (northern hemisphere) -> assets/
  python scripts/update_season.py --season autumn # force a season
  python scripts/update_season.py --preview DIR   # write all 8 variants to DIR
"""
import argparse, datetime, pathlib, random

W, H = 900, 340

P = {
 "spring": {
  "light": dict(sky=("#cfeaff","#ffeef3","#ffd9e6"), hill=("#b5e0b0","#93d19a"), desk=("#e0c4a8","#cfae8f"), body=("#e6709a","#c9567f"), label="#fff8ee", ink="#2b2a3a", acc=("#ff8fb1","#7fd1c7"), glow="#ffd27a", text="#2b2a3a", sub="#6a5a75", win="#ffffff", pot="#d9825f", plant="#4fb37a", part=["#ffb7cf","#ffd1e0","#ff9fbd"]),
  "dark":  dict(sky=("#11162e","#2a2350","#4a2f5e"), hill=("#1c2b3f","#14202f"), desk=("#2a1d36","#1d1428"), body=("#7a4a86","#5e3668"), label="#f4e3d6", ink="#2b2a3a", acc=("#ff8fb1","#7fd1c7"), glow="#ffd27a", text="#ece6f7", sub="#b3a9cf", win="#ffd27a", pot="#c97b5a", plant="#5fbf8f", part=["#ffb7cf","#ff9fbd"]),
 },
 "summer": {
  "light": dict(sky=("#8fd3ff","#c9ecff","#fff3c4"), hill=("#7fd17a","#5cbf6a"), desk=("#e2bd8e","#cfa574"), body=("#f0a030","#d4851c"), label="#fffbea", ink="#2b2a3a", acc=("#ff6b4a","#2aa4d6"), glow="#ffe08a", text="#2b2a3a", sub="#5a5a55", win="#ffffff", pot="#d9825f", plant="#3fa070", part=[]),
  "dark":  dict(sky=("#0b1430","#1b2a5a","#3a3a78"), hill=("#14304a","#0f2438"), desk=("#2a2030","#1d1626"), body=("#2f6fa0","#245a85"), label="#fdf1d0", ink="#2b2a3a", acc=("#ffb347","#7dd3fc"), glow="#ffd27a", text="#e8eefc", sub="#a8b6d6", win="#ffd27a", pot="#c97b5a", plant="#5fbf8f", part=["#d8ff7a"]),
 },
 "autumn": {
  "light": dict(sky=("#ffd9a8","#ffe7c8","#ffc9a0"), hill=("#e0a257","#c9803f"), desk=("#d2a77f","#bf9068"), body=("#c8553a","#a63f28"), label="#fff3dc", ink="#3a2420", acc=("#ffb02e","#8a5a2a"), glow="#ffb347", text="#3a2420", sub="#7a5a48", win="#fff3dc", pot="#b5653f", plant="#b0762f", part=["#e8742a","#d94f2b","#f2b035","#b5532a"]),
  "dark":  dict(sky=("#1a1020","#3a1f2a","#5a2e2a"), hill=("#3a2325","#2a1819"), desk=("#2c1d1f","#201416"), body=("#8a3b2a","#6b2b1d"), label="#f7e2c4", ink="#2b1a18", acc=("#ffa53a","#d9704a"), glow="#ffb35a", text="#f4e4d6", sub="#c4a898", win="#ffb35a", pot="#b5653f", plant="#b0762f", part=["#e8742a","#d94f2b","#f2b035"]),
 },
 "winter": {
  "light": dict(sky=("#b8d4ee","#e3eef8","#f6f9fc"), hill=("#f4f8fc","#dfe9f3"), desk=("#c9b7a5","#b5a290"), body=("#4a78b8","#375f99"), label="#fbfdff", ink="#26324a", acc=("#e0486a","#4aa3c9"), glow="#ffd27a", text="#26324a", sub="#566684", win="#ffe9a8", pot="#b5653f", plant="#2f7a5a", part=["#ffffff","#eaf3fb"]),
  "dark":  dict(sky=("#0a1024","#16224a","#2c3a6a"), hill=("#33406a","#27325a"), desk=("#241a33","#1a1226"), body=("#4a6aa8","#37528a"), label="#f2f6ff", ink="#26324a", acc=("#ff6b8b","#7dd3fc"), glow="#ffd27a", text="#e8eefc", sub="#a8b6d6", win="#ffd27a", pot="#c97b5a", plant="#4a9b7a", part=["#ffffff","#dbe8ff"]),
 },
}

def season_for(d):
    m = d.month
    return "spring" if m in (3, 4, 5) else "summer" if m in (6, 7, 8) else "autumn" if m in (9, 10, 11) else "winter"

def falling(o, rnd, n, colors, kind):
    for _ in range(n):
        x = rnd.randint(0, W); dx = rnd.randint(-50, 50)
        dur = rnd.uniform(7, 14) if kind != "snow" else rnd.uniform(6, 12)
        beg = -rnd.uniform(0, dur); c = rnd.choice(colors); s = rnd.uniform(0.7, 1.4)
        if kind == "snow":
            shape = f'<circle r="{1.6*s:.1f}" fill="{c}" opacity="0.9"/>'
        elif kind == "petal":
            shape = (f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5s" repeatCount="indefinite"/>'
                     f'<ellipse rx="{4*s:.1f}" ry="{2.4*s:.1f}" fill="{c}"/></g>')
        else:  # leaf
            shape = (f'<g><animateTransform attributeName="transform" type="rotate" values="-40;40;-40" dur="3s" repeatCount="indefinite"/>'
                     f'<path d="M0 {-7*s:.1f} Q{5*s:.1f} 0 0 {8*s:.1f} Q{-5*s:.1f} 0 0 {-7*s:.1f}Z" fill="{c}"/></g>')
        o.append(f'<g><animateTransform attributeName="transform" type="translate" values="{x} -15;{x+dx} {H+15}" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/>{shape}</g>')

def build(season, mode):
    c = P[season][mode]; dark = mode == "dark"
    rnd = random.Random(f"{season}-{mode}")
    sky1, sky2, sky3 = c["sky"]; hill1, hill2 = c["hill"]; desk, desk2 = c["desk"]
    body, body2 = c["body"]; label, ink = c["label"], c["ink"]; acc, acc2 = c["acc"]
    glow, text, sub, win = c["glow"], c["text"], c["sub"], c["win"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Cassette tape with the name Shanthi Sree Lekkala on a desk in a cozy {season} scene">']
    o.append(f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky1}"/><stop offset="0.6" stop-color="{sky2}"/><stop offset="1" stop-color="{sky3}"/></linearGradient>'
             f'<radialGradient id="lamp" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{glow}" stop-opacity="{0.55 if dark else 0.3}"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" rx="18" fill="url(#sky)"/>')
    # stars / sun / moon / clouds
    if dark:
        for _ in range(55):
            x, y = rnd.randint(10, W-10), rnd.randint(8, 170)
            o.append(f'<circle cx="{x}" cy="{y}" r="{rnd.choice([0.8,1.1,1.5])}" fill="#fff"><animate attributeName="opacity" values="0.25;1;0.25" dur="{rnd.uniform(2,5):.1f}s" begin="{rnd.uniform(0,3):.1f}s" repeatCount="indefinite"/></circle>')
        mc = "#ffcf8a" if season == "autumn" else "#f6f1d5"
        o.append(f'<circle cx="780" cy="62" r="{30 if season=="autumn" else 26}" fill="{mc}"/>')
        if season != "autumn":
            o.append(f'<circle cx="793" cy="55" r="23" fill="{sky1}"/>')
    else:
        sc = "#ffd45e" if season != "autumn" else "#ffb55a"
        if season == "summer":
            o.append(f'<g><animateTransform attributeName="transform" type="rotate" from="0 780 66" to="360 780 66" dur="60s" repeatCount="indefinite"/>'
                     + ''.join(f'<line x1="780" y1="22" x2="780" y2="10" stroke="{sc}" stroke-width="3" stroke-linecap="round" transform="rotate({a} 780 66)"/>' for a in range(0, 360, 30)) + '</g>')
        o.append(f'<circle cx="780" cy="66" r="{34 if season=="summer" else 30}" fill="{sc}"><animate attributeName="r" values="30;33;30" dur="5s" repeatCount="indefinite"/></circle>')
        if season != "summer":
            for (cx, cy, s, d) in [(150, 60, 1.0, 40), (420, 40, 0.7, 55), (640, 90, 0.9, 48)]:
                cc = "#ffffff" if season != "autumn" else "#fff1de"
                o.append(f'<g opacity="0.9"><animateTransform attributeName="transform" type="translate" values="0 0;40 0;0 0" dur="{d}s" repeatCount="indefinite"/>'
                         f'<ellipse cx="{cx}" cy="{cy}" rx="{46*s}" ry="{14*s}" fill="{cc}"/><ellipse cx="{cx+22*s}" cy="{cy-8*s}" rx="{26*s}" ry="{12*s}" fill="{cc}"/><ellipse cx="{cx-20*s}" cy="{cy-5*s}" rx="{20*s}" ry="{10*s}" fill="{cc}"/></g>')
    # hills + houses
    o.append(f'<path d="M0 230 Q150 170 300 215 T600 205 T900 215 V270 H0Z" fill="{hill1}"/>')
    o.append(f'<path d="M0 250 Q200 205 420 245 T900 240 V280 H0Z" fill="{hill2}"/>')
    for (hx, hy) in [(70, 205), (130, 215), (700, 212), (760, 202), (820, 214)]:
        roof = "#ffffff" if season == "winter" and not dark else hill1
        o.append(f'<rect x="{hx}" y="{hy}" width="30" height="26" fill="{hill2}"/><path d="M{hx-3} {hy} L{hx+15} {hy-14} L{hx+33} {hy}Z" fill="{roof}"/>')
        o.append(f'<rect x="{hx+10}" y="{hy+8}" width="9" height="9" fill="{win}" opacity="{0.9 if dark else 0.7}"><animate attributeName="opacity" values="0.5;1;0.5" dur="{rnd.uniform(4,8):.1f}s" repeatCount="indefinite"/></rect>')
    # seasonal particles (behind desk and cassette)
    if season == "spring": falling(o, rnd, 22, c["part"], "petal")
    elif season == "autumn": falling(o, rnd, 18, c["part"], "leaf")
    elif season == "winter": falling(o, rnd, 45, c["part"], "snow")
    elif season == "summer" and dark:
        for _ in range(16):
            x, y = rnd.randint(30, W-30), rnd.randint(120, 262); dx, dy = rnd.randint(-25, 25), rnd.randint(-18, 18); d = rnd.uniform(6, 11)
            o.append(f'<circle r="2.2" fill="{c["part"][0]}"><animateTransform attributeName="transform" type="translate" values="{x} {y};{x+dx} {y+dy};{x} {y}" dur="{d:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.1;1;0.1" dur="{rnd.uniform(2,4):.1f}s" repeatCount="indefinite"/></circle>')
    # desk
    o.append(f'<rect x="0" y="268" width="{W}" height="{H-268}" fill="{desk}"/><rect x="0" y="268" width="{W}" height="8" fill="{desk2}"/>')
    # lamp
    o.append(f'<ellipse cx="150" cy="215" rx="150" ry="110" fill="url(#lamp)"><animate attributeName="opacity" values="0.85;1;0.85" dur="4s" repeatCount="indefinite"/></ellipse>')
    o.append(f'<g><rect x="126" y="258" width="48" height="10" rx="4" fill="{body2}"/><rect x="148" y="190" width="4" height="70" fill="{body2}"/><path d="M122 192 L150 160 L178 192Z" fill="{acc}"/><ellipse cx="150" cy="194" rx="22" ry="4" fill="{glow}"/></g>')
    # seasonal prop (right)
    pot, plant = c["pot"], c["plant"]
    if season in ("spring", "summer"):
        o.append(f'<path d="M742 268 L748 236 H790 L796 268Z" fill="{pot}"/>')
    if season == "spring":
        o.append(f'<g><animateTransform attributeName="transform" type="rotate" values="-2 769 236;2 769 236;-2 769 236" dur="6s" repeatCount="indefinite"/>'
                 f'<path d="M769 236 Q745 210 752 180 Q770 200 769 236Z" fill="{plant}"/><path d="M769 236 Q790 205 784 172 Q768 198 769 236Z" fill="{plant}"/><path d="M769 236 Q772 200 769 160 Q762 200 769 236Z" fill="{plant}" opacity="0.85"/>'
                 + ''.join(f'<circle cx="{fx}" cy="{fy}" r="6" fill="{fc}"/><circle cx="{fx}" cy="{fy}" r="2" fill="#ffd45e"/>' for fx, fy, fc in [(752,178,"#ff9fbd"),(784,170,"#ffd1e0"),(769,158,"#ff8fb1")]) + '</g>')
    elif season == "summer":
        o.append(f'<g><animateTransform attributeName="transform" type="rotate" values="-2 769 236;2 769 236;-2 769 236" dur="6s" repeatCount="indefinite"/>'
                 f'<rect x="767" y="170" width="4" height="68" fill="{plant}"/><path d="M769 220 Q750 214 744 200 Q762 204 769 220Z" fill="{plant}"/>'
                 + ''.join(f'<ellipse cx="769" cy="150" rx="6" ry="14" fill="#ffc21a" transform="rotate({a} 769 168)"/>' for a in range(0, 360, 36))
                 + f'<circle cx="769" cy="168" r="11" fill="#6b3f1d"/></g>')
    elif season == "autumn":
        o.append(f'<ellipse cx="770" cy="248" rx="30" ry="22" fill="#e8742a"/><ellipse cx="758" cy="248" rx="14" ry="21" fill="#d9611c"/><ellipse cx="782" cy="248" rx="14" ry="21" fill="#d9611c"/><ellipse cx="770" cy="248" rx="9" ry="22" fill="#f08a3a"/><rect x="767" y="222" width="6" height="9" rx="2" fill="#5a7a2a"/>'
                 f'<ellipse cx="722" cy="262" rx="12" ry="9" fill="#d9611c"/><rect x="720" y="251" width="4" height="5" fill="#5a7a2a"/>')
    else:  # winter: little tree with string lights
        o.append(f'<path d="M742 268 L748 246 H790 L796 268Z" fill="{pot}"/><g>'
                 f'<path d="M769 166 L742 214 H796Z" fill="{plant}"/><path d="M769 190 L736 238 H802Z" fill="{plant}"/><path d="M769 214 L730 250 H808Z" fill="{plant}"/>'
                 f'<path d="M769 166 L758 186 H780Z" fill="#fff" opacity="0.9"/>'
                 + ''.join(f'<circle cx="{lx}" cy="{ly}" r="3" fill="{lc}"><animate attributeName="opacity" values="0.3;1;0.3" dur="{rnd.uniform(1.5,3):.1f}s" begin="{rnd.uniform(0,2):.1f}s" repeatCount="indefinite"/></circle>' for lx, ly, lc in [(769,172,"#ffd45e"),(758,200,"#ff6b8b"),(782,206,"#7dd3fc"),(748,232,"#ffd45e"),(770,226,"#ff6b8b"),(792,236,"#7dd3fc")])
                 + '</g>')
    # mug + steam
    mug = "#ffffff" if not dark else "#e8e6f5"
    o.append(f'<g><rect x="690" y="246" width="30" height="22" rx="4" fill="{mug}"/><path d="M720 252 q10 0 10 8 q0 8 -10 8" fill="none" stroke="{mug}" stroke-width="4"/></g>')
    for i, bx in enumerate([699, 706, 713]):
        o.append(f'<path d="M{bx} 242 q-4 -8 0 -14 q4 -6 0 -14" fill="none" stroke="{sub}" stroke-width="2" stroke-linecap="round" opacity="0.6"><animate attributeName="opacity" values="0;0.7;0" dur="3.2s" begin="{i*0.8}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 6;0 -8" dur="3.2s" begin="{i*0.8}s" repeatCount="indefinite"/></path>')
    # cassette
    cx, cy, cw, ch = 255, 92, 390, 180
    o.append(f'<ellipse cx="{cx+cw/2}" cy="{cy+ch+6}" rx="{cw/2-10}" ry="8" fill="#000" opacity="0.25"/>')
    o.append('<g><animateTransform attributeName="transform" type="rotate" values="-1.2 450 182;1.2 450 182;-1.2 450 182" dur="7s" repeatCount="indefinite"/>')
    o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="16" fill="{body}"/><rect x="{cx+8}" y="{cy+8}" width="{cw-16}" height="{ch-16}" rx="11" fill="{body2}"/>')
    o.append(f'<rect x="{cx+24}" y="{cy+18}" width="{cw-48}" height="{ch-62}" rx="8" fill="{label}"/><rect x="{cx+24}" y="{cy+18}" width="{cw-48}" height="10" rx="5" fill="{acc}"/><rect x="{cx+24}" y="{cy+28}" width="{cw-48}" height="4" fill="{acc2}"/>')
    o.append(f'<text x="{cx+cw/2}" y="{cy+62}" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" font-size="25" font-weight="700" fill="{ink}">Shanthi Sree Lekkala</text>')
    o.append(f'<text x="{cx+cw/2}" y="{cy+84}" text-anchor="middle" font-family="\'Courier New\', monospace" font-size="12.5" fill="{ink}" letter-spacing="1.5">SOFTWARE ENGINEER</text>')
    o.append(f'<text x="{cx+cw/2}" y="{cy+101}" text-anchor="middle" font-family="\'Courier New\', monospace" font-size="12.5" fill="{ink}" letter-spacing="1.5">BACKEND · DATA · AI</text>')
    ty = cy + ch - 62
    o.append(f'<rect x="{cx+110}" y="{ty+4}" width="{cw-220}" height="38" rx="19" fill="{body}"/>')
    for rx_ in (cx+143, cx+cw-143):
        o.append(f'<circle cx="{rx_}" cy="{ty+23}" r="15" fill="{label}"/><g><animateTransform attributeName="transform" type="rotate" from="0 {rx_} {ty+23}" to="360 {rx_} {ty+23}" dur="4s" repeatCount="indefinite"/>'
                 + ''.join(f'<rect x="{rx_-1.5}" y="{ty+9}" width="3" height="9" rx="1.5" fill="{ink}" transform="rotate({a} {rx_} {ty+23})"/>' for a in range(0, 360, 60))
                 + f'</g><circle cx="{rx_}" cy="{ty+23}" r="4" fill="{ink}"/>')
    for sx in (cx+34, cx+cw-34):
        o.append(f'<circle cx="{sx}" cy="{cy+ch-18}" r="5" fill="{ink}" opacity="0.55"/>')
    o.append('</g>')
    o.append(f'<text x="450" y="312" text-anchor="middle" font-family="\'Courier New\', monospace" font-size="14" fill="{text}" letter-spacing="2">▶ NOW PLAYING: WRITING CODE, SHIPPING SYSTEMS</text>')
    o.append(f'<text x="884" y="328" text-anchor="end" font-family="\'Courier New\', monospace" font-size="10.5" fill="{sub}" letter-spacing="1.5">{season.upper()} EDITION</text>')
    o.append('</svg>')
    return '\n'.join(o)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--season", choices=list(P))
    ap.add_argument("--preview", help="write all 8 variants to this directory")
    a = ap.parse_args()
    if a.preview:
        d = pathlib.Path(a.preview); d.mkdir(parents=True, exist_ok=True)
        for s in P:
            for m in ("light", "dark"):
                (d / f"{s}-{m}.svg").write_text(build(s, m), encoding="utf-8")
        return
    season = a.season or season_for(datetime.date.today())
    out = pathlib.Path(__file__).resolve().parent.parent / "assets"; out.mkdir(exist_ok=True)
    for m in ("light", "dark"):
        (out / f"hero-{m}.svg").write_text(build(season, m), encoding="utf-8")
    print(f"wrote {season} hero images to {out}")

if __name__ == "__main__":
    main()

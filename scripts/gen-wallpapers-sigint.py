#!/usr/bin/env python3
"""AttackFrame Warmachine wallpaper pack: 14 original SIGINT / SDR / wardriving designs (16:9).
Waterfalls, spectrum analysers, IQ constellations, radar scopes, drive maps and orbits.
All artwork, callsigns, SSIDs and numbers are made up.
Run after gen-wallpapers{,2,3}.py (appends to assets/wallpapers/names.tsv)."""
import importlib.util
import math
import random
from pathlib import Path


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


wp1 = _load("wp1", "gen-wallpapers.py")
wp2 = _load("wp2", "gen-wallpapers2.py")
W, H, svg, t, brackets, tag = wp1.W, wp1.H, wp1.svg, wp1.t, wp1.brackets, wp1.tag
lin, rad, stars = wp2.lin, wp2.rad, wp2.stars
VOID, PANEL, CYAN, MAG, YEL, TEXT, DIM, VIOLET = (wp1.VOID, wp1.PANEL, wp1.CYAN, wp1.MAG, wp1.YEL,
                                                   wp1.TEXT, wp1.DIM, wp1.VIOLET)
ORANGE, TEAL = wp2.ORANGE, wp2.TEAL
RED = "#ff2a3d"


def mark(x=60, y=H - 50, color=CYAN, anchor="start", sub="WARMACHINE"):
    return t(x, y, f"ATTACK//FRAME  {sub}", 15, color, .8, anchor, 'letter-spacing="6" font-weight="700"')


def warmark(cx, cy, size=110, sub=None):
    """The Warmachine wordmark: chromatic split + glow, like the ATTACK//FRAME one."""
    word = "WARMACHINE"
    out = [t(cx + 5, cy, word, size, MAG, .55, "middle", 'font-weight="800" letter-spacing="14"'),
           t(cx - 4, cy, word, size, CYAN, .55, "middle", 'font-weight="800" letter-spacing="14"'),
           t(cx, cy, word, size, TEXT, 1, "middle", 'font-weight="800" letter-spacing="14" filter="url(#glow)"'),
           t(cx, cy - size * .82, "ATTACK//FRAME", size * .2, CYAN, .9, "middle", f'letter-spacing="{size * .12:.0f}" font-weight="700"')]
    if sub:
        out.append(t(cx, cy + size * .48, sub, size * .15, YEL, .85, "middle", f'letter-spacing="{size * .07:.0f}"'))
    return "".join(out)


def heat(v):
    """0..1 -> waterfall colour (void -> violet -> magenta -> cyan -> white)."""
    stops = [(0, (5, 7, 13)), (.35, (40, 16, 90)), (.6, (255, 43, 214)), (.82, (0, 240, 255)), (1, (240, 255, 255))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if v <= b:
            k = (v - a) / (b - a)
            return "#%02x%02x%02x" % tuple(int(x + (y - x) * k) for x, y in zip(ca, cb))
    return "#f0ffff"


def freq_axis(x0, x1, y, f0, f1, n=10, unit="MHz", color=CYAN):
    out = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{color}" stroke-width="1" opacity=".5"/>']
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        f = f0 + (f1 - f0) * i / n
        out.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y + 8}" stroke="{color}" stroke-width="1" opacity=".6"/>')
        out.append(t(x, y + 24, f"{f:.3f}", 12, color, .6, "middle"))
    out.append(t(x1, y + 44, unit, 12, DIM, 1, "end", 'letter-spacing="3"'))
    return "".join(out)


# ------------------------------------------------------------------ 01 waterfall
def waterfall():
    r = random.Random(501)
    top, bottom, cols, rows = 300, H - 120, 160, 74
    cw, ch = W / cols, (bottom - top) / rows
    # carriers: (centre column, width, strength, drift per row, on/off pattern period)
    carriers = [(22, 1.2, .95, 0, 0), (41, 3.5, .7, .02, 9), (63, .8, .85, 0, 0), (80, 6, .55, 0, 4),
                (97, 1.5, .9, -.03, 0), (118, 2.2, .75, 0, 14), (139, 1, .8, .05, 0), (150, 4, .5, 0, 6)]
    body = []
    for row in range(rows):
        y = top + row * ch
        for col in range(cols):
            v = r.random() * .22
            for c, w, s, drift, period in carriers:
                if period and (row // period) % 2:
                    continue
                d = (col - (c + drift * row)) / w
                v += s * math.exp(-d * d)
            v = min(1, v * (1 - row / rows * .35))
            if v > .12:
                body.append(f'<rect x="{col * cw:.1f}" y="{y:.1f}" width="{cw + .6:.1f}" height="{ch + .6:.1f}" fill="{heat(v)}"/>')
    # live spectrum trace above the waterfall
    pts = []
    for i in range(0, W + 1, 6):
        col = i / cw
        v = .08 + r.random() * .05
        for c, w, s, _, _ in carriers:
            d = (col - c) / w
            v += s * math.exp(-d * d)
        pts.append((i, top - 30 - min(v, 1.05) * 170))
    d = "M" + " L".join(f"{x},{y:.1f}" for x, y in pts)
    body.append(f'<path d="{d} L{W},{top - 20} L0,{top - 20} Z" fill="{CYAN}" opacity=".08"/>')
    body.append(f'<path d="{d}" fill="none" stroke="{CYAN}" stroke-width="2" filter="url(#softglow)"/>')
    for k in range(5):
        y = top - 30 - k * 40
        body.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{CYAN}" stroke-width="1" opacity=".1"/>')
    vx = 97 * cw
    body.append(f'<rect x="{vx - 30}" y="{top - 210}" width="60" height="{bottom - top + 210}" fill="{YEL}" opacity=".06"/>')
    body.append(f'<line x1="{vx}" y1="{top - 210}" x2="{vx}" y2="{bottom}" stroke="{YEL}" stroke-width="1.5" opacity=".8"/>')
    body.append(t(vx + 40, top - 180, "VFO 433.920 MHz  NFM  BW 12.5k", 15, YEL, .9, extra='letter-spacing="2"'))
    body.append(freq_axis(0, W, bottom + 8, 432.0, 436.0, 16))
    body.append(t(60, 80, "WATERFALL // 433 ISM", 22, TEXT, .9, extra='letter-spacing="8" font-weight="700"'))
    body.append(tag(60, 108, "RTL-SDR v4  //  2.4 MS/s  //  GAIN 38.6 dB  //  FFT 8192"))
    body.append(mark(W - 60, 80, MAG, "end"))
    svg("sig-waterfall", "".join(body), bg="#030409")


# ------------------------------------------------------------------ 02 spectrum analyser
def spectrum():
    r = random.Random(502)
    x0, x1, y0, y1 = 140, W - 140, 170, H - 170
    body = [f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#060a14" stroke="{CYAN}" stroke-width="1.5" opacity=".9"/>']
    for i in range(1, 10):
        x = x0 + (x1 - x0) * i / 10
        body.append(f'<line x1="{x:.0f}" y1="{y0}" x2="{x:.0f}" y2="{y1}" stroke="{CYAN}" stroke-width="1" opacity=".12"/>')
    for i in range(1, 8):
        y = y0 + (y1 - y0) * i / 8
        body.append(f'<line x1="{x0}" y1="{y:.0f}" x2="{x1}" y2="{y:.0f}" stroke="{CYAN}" stroke-width="1" opacity=".12"/>')
        body.append(t(x0 - 14, y + 4, f"-{20 + i * 10}", 12, CYAN, .55, "end"))
    peaks = [(.12, .02, .55), (.27, .006, .8), (.4, .03, .35), (.52, .004, .9), (.66, .015, .6), (.8, .008, .72), (.9, .04, .3)]

    def level(u, noise):
        v = .1 + noise
        for c, w, s in peaks:
            v += s * math.exp(-((u - c) / w) ** 2)
        return min(v, .98)
    live, hold = [], []
    for i in range(0, 801):
        u = i / 800
        live.append(level(u, r.random() * .06))
        hold.append(level(u, .07))
    def path(vals):
        return "M" + " L".join(f"{x0 + (x1 - x0) * i / 800:.1f},{y1 - (y1 - y0) * v:.1f}" for i, v in enumerate(vals))
    body.append(f'<path d="{path(live)} L{x1},{y1} L{x0},{y1} Z" fill="url(#specfill)"/>')
    body.append(f'<path d="{path(hold)}" fill="none" stroke="{MAG}" stroke-width="1.4" stroke-dasharray="3 4" opacity=".8"/>')
    body.append(f'<path d="{path(live)}" fill="none" stroke="{CYAN}" stroke-width="2.2" filter="url(#softglow)"/>')
    for n, (c, _, s) in enumerate(peaks[1:4:2], 1):
        x, y = x0 + (x1 - x0) * c, y1 - (y1 - y0) * min(.1 + s, .98)
        body.append(f'<polygon points="{x - 9},{y - 24} {x + 9},{y - 24} {x},{y - 10}" fill="{YEL}"/>')
        body.append(t(x, y - 32, f"M{n}", 14, YEL, 1, "middle", 'font-weight="700"'))
        body.append(t(x1 - 20, y0 + 30 + n * 24, f"M{n}  {2400 + c * 100:.3f} MHz  {-20 - (1 - s) * 70:.1f} dBm", 15, YEL, .9, "end"))
    body.append(freq_axis(x0, x1, y1 + 10, 2400.0, 2500.0, 10))
    body.append(t(x0, 120, "SPECTRUM // 2.4 GHz ISM", 24, TEXT, .95, extra='letter-spacing="8" font-weight="700"'))
    body.append(tag(x0, 146, "HACKRF ONE  //  RBW 100 kHz  //  PEAK HOLD", MAG))
    body.append(mark(W - 140, 120, CYAN, "end"))
    defs = lin("specfill", [(0, CYAN, .35), (1, CYAN, 0)])
    svg("sig-spectrum", "".join(body), extra_defs=defs)


# ------------------------------------------------------------------ 03 IQ constellation
def constellation():
    r = random.Random(503)
    cx, cy, S = W * .38, H / 2, 380
    body = [f'<circle cx="{cx}" cy="{cy}" r="{S * 1.2}" fill="url(#iqglow)"/>']
    for k in range(-4, 5):
        body.append(f'<line x1="{cx + k * S / 4:.0f}" y1="{cy - S}" x2="{cx + k * S / 4:.0f}" y2="{cy + S}" stroke="{CYAN}" stroke-width="1" opacity="{.35 if k == 0 else .1}"/>')
        body.append(f'<line x1="{cx - S}" y1="{cy + k * S / 4:.0f}" x2="{cx + S}" y2="{cy + k * S / 4:.0f}" stroke="{CYAN}" stroke-width="1" opacity="{.35 if k == 0 else .1}"/>')
    lv = [-3, -1, 1, 3]
    for i in lv:
        for q in lv:
            px, py = cx + i * S / 4.4, cy - q * S / 4.4
            hot = (i, q) in [(1, 1), (-3, 3), (3, -1)]
            col = MAG if hot else CYAN
            for _ in range(70):
                a, d = r.uniform(0, 2 * math.pi), abs(r.gauss(0, 13))
                body.append(f'<circle cx="{px + d * math.cos(a):.1f}" cy="{py + d * math.sin(a):.1f}" r="{r.uniform(1, 2.6):.1f}" fill="{col}" opacity="{r.uniform(.25, .9):.2f}"/>')
            body.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{TEXT}" filter="url(#softglow)"/>')
    body.append(t(cx + S + 10, cy - 8, "I", 18, CYAN, .8))
    body.append(t(cx + 8, cy - S - 10, "Q", 18, CYAN, .8))
    # eye diagram panel
    ex, ey, ew, eh = W * .72, H * .3, 440, 300
    body.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="{eh}" fill="{PANEL}" stroke="{MAG}" stroke-width="1.5" opacity=".95"/>')
    for _ in range(60):
        a, b = r.choice([-1, -.33, .33, 1]), r.choice([-1, -.33, .33, 1])
        j = r.gauss(0, .035)
        pts = []
        for s in range(41):
            u = s / 40
            v = a + (b - a) * (1 - math.cos(math.pi * u)) / 2 + j
            pts.append(f"{ex + 20 + u * (ew - 40):.1f},{ey + eh / 2 - v * (eh / 2 - 30):.1f}")
        body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{MAG}" stroke-width="1" opacity=".3"/>')
    body.append(t(ex, ey - 16, "EYE // 4-LEVEL", 14, MAG, .9, extra='letter-spacing="4"'))
    body.append(t(ex, ey + eh + 40, "16-QAM  //  EVM 2.8 %  //  MER 31.2 dB", 16, TEXT, .85, extra='letter-spacing="2"'))
    body.append(t(ex, ey + eh + 66, "SYMBOL RATE 6.9 MBd  //  LOCKED", 14, TEAL, .9, extra='letter-spacing="3"'))
    body.append(t(60, 80, "CONSTELLATION", 26, TEXT, .95, extra='letter-spacing="10" font-weight="700"'))
    body.append(mark())
    defs = rad("iqglow", [(0, VIOLET, .25), (1, VOID, 0)])
    svg("sig-constellation", "".join(body), extra_defs=defs)


# ------------------------------------------------------------------ 04 ADS-B radar scope
def adsb_scope():
    r = random.Random(504)
    cx, cy, R = W / 2, H / 2 + 20, 470
    body = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#03110f"/>']
    for k in range(1, 6):
        body.append(f'<circle cx="{cx}" cy="{cy}" r="{R * k / 5:.0f}" fill="none" stroke="{TEAL}" stroke-width="{2 if k == 5 else 1}" opacity="{.7 if k == 5 else .25}"/>')
        body.append(t(cx + 6, cy - R * k / 5 + 16, f"{k * 50} NM", 12, TEAL, .6))
    for a in range(0, 360, 30):
        x, y = cx + R * math.sin(math.radians(a)), cy - R * math.cos(math.radians(a))
        body.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{TEAL}" stroke-width="1" opacity=".15"/>')
        lx, ly = cx + (R + 28) * math.sin(math.radians(a)), cy - (R + 28) * math.cos(math.radians(a)) + 5
        body.append(t(lx, ly, f"{a:03d}", 13, TEAL, .7, "middle"))
    sweep = 62
    for k in range(40):  # fading sweep wedge
        a0, a1 = math.radians(sweep - k * 1.2), math.radians(sweep - (k + 1) * 1.2)
        p = f"M{cx},{cy} L{cx + R * math.sin(a0):.1f},{cy - R * math.cos(a0):.1f} A{R},{R} 0 0 0 {cx + R * math.sin(a1):.1f},{cy - R * math.cos(a1):.1f} Z"
        body.append(f'<path d="{p}" fill="{TEAL}" opacity="{.28 * (1 - k / 40):.3f}"/>')
    body.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + R * math.sin(math.radians(sweep)):.1f}" y2="{cy - R * math.cos(math.radians(sweep)):.1f}" stroke="{TEAL}" stroke-width="2.5" filter="url(#softglow)"/>')
    calls = ["SAA312", "FA8901", "ZS-WRM", "QTR1363", "UAE721", "BAW57", "AFR995", "ETH809", "KQA506", "MNO4425", "LNK1201"]
    for cs in calls:
        a, d = r.uniform(0, 360), r.uniform(.15, .95) * R
        hdg = r.uniform(0, 360)
        x, y = cx + d * math.sin(math.radians(a)), cy - d * math.cos(math.radians(a))
        for k in range(1, 6):
            tx = x - k * 9 * math.sin(math.radians(hdg)); ty = y + k * 9 * math.cos(math.radians(hdg))
            body.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2" fill="{TEAL}" opacity="{.5 - k * .08:.2f}"/>')
        body.append(f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" fill="none" stroke="{YEL}" stroke-width="2"/>')
        body.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + 26 * math.sin(math.radians(hdg)):.1f}" y2="{y - 26 * math.cos(math.radians(hdg)):.1f}" stroke="{YEL}" stroke-width="1.5"/>')
        fl = r.choice([350, 370, 390, 110, 240, 310, 60])
        body.append(t(x + 14, y - 12, cs, 13, TEXT, .95, extra='font-weight="700"'))
        body.append(t(x + 14, y + 4, f"FL{fl:03d} {r.randint(180, 490)}kt", 11, TEAL, .8))
    body.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{MAG}" filter="url(#softglow)"/>')
    body.append(t(60, 80, "ADS-B // 1090 MHz", 24, TEXT, .95, extra='letter-spacing="8" font-weight="700"'))
    body.append(tag(60, 108, f"{len(calls)} AIRCRAFT  //  MODE S  //  DUMP1090", TEAL))
    body.append(mark(W - 60, H - 50, TEAL, "end"))
    body.append(brackets(28, 70, TEAL))
    svg("sig-adsb-scope", "".join(body), bg="#020807")


# ------------------------------------------------------------------ 05 wardrive map
def wardrive_map():
    r = random.Random(505)
    body = []
    # street grid with slight rotation and a couple of arterials
    body.append(f'<g transform="rotate(-14 {W / 2} {H / 2})">')
    for x in range(-600, W + 600, 72):
        body.append(f'<line x1="{x}" y1="-500" x2="{x}" y2="{H + 500}" stroke="#1b2740" stroke-width="{6 if x % 360 == 0 else 2}"/>')
    for y in range(-500, H + 500, 64):
        body.append(f'<line x1="-600" y1="{y}" x2="{W + 600}" y2="{y}" stroke="#1b2740" stroke-width="{6 if y % 320 == 0 else 2}"/>')
    # drive route along the grid
    x, y, route = -72, 448, []
    for _ in range(34):
        route.append((x, y))
        if r.random() < .6:
            x += 72 * r.randint(1, 3)
        else:
            y += 64 * r.choice([-2, -1, 1, 2])
        y = max(-128, min(H + 64, y))
    route.append((x, y))
    d = "M" + " L".join(f"{a},{b}" for a, b in route)
    body.append(f'<path d="{d}" fill="none" stroke="{MAG}" stroke-width="16" opacity=".18" filter="url(#bigglow)"/>')
    body.append(f'<path d="{d}" fill="none" stroke="{MAG}" stroke-width="3.5" stroke-linejoin="round" filter="url(#softglow)"/>')
    enc = [(CYAN, "WPA2", .55), (TEAL, "WPA3", .15), (YEL, "OPEN", .2), (RED, "WEP", .1)]
    counts = {e[1]: 0 for e in enc}
    for (a, b), (c, d2) in zip(route, route[1:]):
        steps = max(1, int(math.hypot(c - a, d2 - b) / 7))
        for s in range(steps):
            u = s / steps
            if r.random() < .1:
                continue
            px = a + (c - a) * u + r.gauss(0, 26); py = b + (d2 - b) * u + r.gauss(0, 26)
            k = r.random(); acc = 0
            for col, name, p in enc:
                acc += p
                if k <= acc:
                    break
            counts[name] += 1
            rr = r.uniform(2, 4.5)
            body.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr * 4:.0f}" fill="{col}" opacity=".07"/>')
            body.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr:.1f}" fill="{col}" opacity=".9"/>')
    ex, ey = route[-1]
    body.append(f'<circle cx="{ex}" cy="{ey}" r="26" fill="none" stroke="{TEXT}" stroke-width="2" opacity=".6"/>')
    body.append(f'<circle cx="{ex}" cy="{ey}" r="9" fill="{TEXT}" filter="url(#glow)"/>')
    body.append("</g>")
    # HUD panel
    px, py = 60, 60
    body.append(f'<rect x="{px}" y="{py}" width="430" height="300" fill="{VOID}" opacity=".86" stroke="{CYAN}" stroke-width="1.5"/>')
    body.append(t(px + 24, py + 44, "WARDRIVE // SESSION", 20, TEXT, .95, extra='letter-spacing="5" font-weight="700"'))
    body.append(t(px + 24, py + 74, "GPS 3D FIX  //  11 SATS  //  HDOP 0.8", 13, TEAL, .9, extra='letter-spacing="2"'))
    total = sum(counts.values())
    body.append(t(px + 24, py + 120, f"{total:,}", 46, CYAN, 1, extra='font-weight="800" filter="url(#softglow)"'))
    body.append(t(px + 24 + 34 * len(f"{total:,}"), py + 120, "ACCESS POINTS", 14, DIM, 1, extra='letter-spacing="3"'))
    for i, (col, name, _) in enumerate(enc):
        yy = py + 160 + i * 30
        body.append(f'<circle cx="{px + 32}" cy="{yy - 5}" r="6" fill="{col}"/>')
        body.append(t(px + 50, yy, f"{name:<6} {counts[name]:>5}", 15, TEXT, .9))
        body.append(f'<rect x="{px + 210}" y="{yy - 12}" width="{180 * counts[name] / max(total, 1):.0f}" height="10" fill="{col}" opacity=".7"/>')
    body.append(t(W - 60, H - 80, "KISMET  //  WIGLE CSV  //  KML", 14, CYAN, .8, "end", 'letter-spacing="4"'))
    body.append(mark(W - 60, H - 50, MAG, "end"))
    svg("sig-wardrive-map", "".join(body), bg="#060912")


# ------------------------------------------------------------------ 06 orbits / ground tracks
def orbits():
    r = random.Random(506)
    body = [stars(r, 260, H * .75)]
    # earth limb
    body.append(f'<circle cx="{W / 2}" cy="{H + 1500}" r="1900" fill="url(#earth)"/>')
    body.append(f'<circle cx="{W / 2}" cy="{H + 1500}" r="1900" fill="none" stroke="{CYAN}" stroke-width="3" filter="url(#glow)" opacity=".9"/>')
    body.append(f'<circle cx="{W / 2}" cy="{H + 1500}" r="1935" fill="none" stroke="{CYAN}" stroke-width="30" opacity=".08" filter="url(#bigglow)"/>')
    for k, (col, a, ph, tilt) in enumerate([(MAG, 210, .4, -9), (YEL, 160, 2.2, 6), (TEAL, 250, 4.1, -3)]):
        pts = [(x, H * .52 + a * math.sin(x / 300 + ph)) for x in range(-40, W + 60, 20)]
        dd = "M" + " L".join(f"{x},{y:.1f}" for x, y in pts)
        body.append(f'<g transform="rotate({tilt} {W / 2} {H / 2})"><path d="{dd}" fill="none" stroke="{col}" stroke-width="1.6" stroke-dasharray="10 8" opacity=".75"/></g>')
    sx, sy = W * .66, H * .3
    body.append(f'<circle cx="{sx}" cy="{sy + 300}" r="260" fill="{YEL}" opacity=".05"/>')
    body.append(f'<ellipse cx="{sx}" cy="{sy + 520}" rx="240" ry="40" fill="none" stroke="{YEL}" stroke-width="1.5" stroke-dasharray="6 6" opacity=".7"/>')
    body.append(f'<line x1="{sx}" y1="{sy}" x2="{sx - 240}" y2="{sy + 520}" stroke="{YEL}" stroke-width="1" opacity=".35"/>')
    body.append(f'<line x1="{sx}" y1="{sy}" x2="{sx + 240}" y2="{sy + 520}" stroke="{YEL}" stroke-width="1" opacity=".35"/>')
    body.append(f'<g transform="translate({sx} {sy}) rotate(-30)" filter="url(#softglow)">'
                f'<rect x="-14" y="-10" width="28" height="20" fill="{PANEL}" stroke="{YEL}" stroke-width="2.5"/>'
                f'<rect x="-74" y="-7" width="54" height="14" fill="none" stroke="{CYAN}" stroke-width="2"/>'
                f'<rect x="20" y="-7" width="54" height="14" fill="none" stroke="{CYAN}" stroke-width="2"/>'
                f'<path d="M-56,-7 V7 M-38,-7 V7 M38,-7 V7 M56,-7 V7" stroke="{CYAN}" stroke-width="1.2"/></g>')
    body.append(t(sx + 60, sy - 40, "METEOR-M N2-4  //  137.900 MHz  LRPT", 15, YEL, .95, extra='letter-spacing="2"'))
    body.append(t(sx + 60, sy - 16, "AOS 04:12:09  //  MAX EL 71°  //  LOS 04:26:51", 13, TEXT, .7, extra='letter-spacing="2"'))
    body.append(t(60, 80, "ORBITAL // PASS PREDICT", 24, TEXT, .95, extra='letter-spacing="8" font-weight="700"'))
    body.append(mark())
    defs = rad("earth", [(0, "#0b2a44", 1), (.96, "#05101e", 1), (1, "#000", 1)])
    svg("sig-orbits", "".join(body), bg="#02030a", extra_defs=defs)


# ------------------------------------------------------------------ 07 yagi + radiation pattern
def yagi():
    cx, cy = W * .62, H / 2
    body = []
    for k in range(1, 6):
        body.append(f'<circle cx="{cx}" cy="{cy}" r="{k * 85}" fill="none" stroke="{CYAN}" stroke-width="1" opacity=".16"/>')
        body.append(t(cx + k * 85 + 6, cy - 6, f"-{(5 - k) * 6} dB", 11, CYAN, .5))
    for a in range(0, 360, 15):
        body.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 425 * math.cos(math.radians(a)):.1f}" y2="{cy + 425 * math.sin(math.radians(a)):.1f}" stroke="{CYAN}" stroke-width="1" opacity=".07"/>')
    pts = []
    for d in range(0, 361, 2):
        a = math.radians(d)
        g = abs(math.cos(a / 2)) ** 14 * .95 + .1 * abs(math.sin(3 * a)) ** 2 + .05
        rr = 425 * min(g, 1)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    body.append(f'<polygon points="{" ".join(pts)}" fill="{MAG}" fill-opacity=".14" stroke="{MAG}" stroke-width="3" filter="url(#softglow)"/>')
    # antenna drawn on the left, pointing at the main lobe
    bx0, bx1, by = W * .08, W * .5, cy
    # (no filter on straight lines: a zero-height bbox makes the filtered line vanish)
    body.append(f'<line x1="{bx0}" y1="{by}" x2="{bx1}" y2="{by}" stroke="{CYAN}" stroke-width="18" stroke-linecap="round" opacity=".12"/>')
    body.append(f'<line x1="{bx0}" y1="{by}" x2="{bx1}" y2="{by}" stroke="{TEXT}" stroke-width="6" stroke-linecap="round"/>')
    elems = [(0, 250, YEL)] + [(1, 200, CYAN)] + [(i, 180 - i * 9, CYAN) for i in range(2, 12)]
    for i, L, col in elems:
        x = bx0 + 30 + i * (bx1 - bx0 - 60) / 11
        body.append(f'<line x1="{x:.0f}" y1="{by - L / 2}" x2="{x:.0f}" y2="{by + L / 2}" stroke="{col}" stroke-width="14" stroke-linecap="round" opacity=".14"/>')
        body.append(f'<line x1="{x:.0f}" y1="{by - L / 2}" x2="{x:.0f}" y2="{by + L / 2}" stroke="{col}" stroke-width="{4 if i < 2 else 3}" stroke-linecap="round"/>')
    body.append(t(bx0 + 30, by + 160, "REFLECTOR", 12, YEL, .8, "middle", 'letter-spacing="3"'))
    body.append(t(bx0 + 30 + (bx1 - bx0 - 60) / 11, by - 120, "DRIVEN", 12, CYAN, .8, "middle", 'letter-spacing="3"'))
    body.append(t(bx1 - 30, by - 110, "DIRECTORS", 12, CYAN, .8, "middle", 'letter-spacing="3"'))
    body.append(t(60, 80, "YAGI-UDA // 12 ELEMENT", 24, TEXT, .95, extra='letter-spacing="8" font-weight="700"'))
    body.append(tag(60, 108, "GAIN 14.2 dBi  //  F/B 22 dB  //  BEAMWIDTH 34°", MAG))
    body.append(mark())
    svg("sig-yagi", "".join(body), bg="#04050b")


# ------------------------------------------------------------------ 08 tuning dial
def tuning_dial():
    cx, cy = W / 2, H + 240
    body = [f'<rect width="{W}" height="{H}" fill="url(#dialbg)"/>']
    bands = [(R0, col, lbl, f0, f1) for R0, col, lbl, f0, f1 in [
        (980, CYAN, "VHF  MHz", 88, 174), (880, MAG, "UHF  MHz", 400, 470), (780, YEL, "ISM  MHz", 860, 930), (680, TEAL, "L-BAND  MHz", 1525, 1660)]]
    a0, a1 = -62, 62
    for R0, col, lbl, f0, f1 in bands:
        arc = (f"M{cx + R0 * math.sin(math.radians(a0)):.1f},{cy - R0 * math.cos(math.radians(a0)):.1f} "
               f"A{R0},{R0} 0 0 1 {cx + R0 * math.sin(math.radians(a1)):.1f},{cy - R0 * math.cos(math.radians(a1)):.1f}")
        body.append(f'<path d="{arc}" fill="none" stroke="{col}" stroke-width="2" opacity=".8" filter="url(#softglow)"/>')
        n = 40
        for i in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * i / n)
            L = 26 if i % 5 == 0 else 12
            body.append(f'<line x1="{cx + R0 * math.sin(a):.1f}" y1="{cy - R0 * math.cos(a):.1f}" x2="{cx + (R0 - L) * math.sin(a):.1f}" '
                        f'y2="{cy - (R0 - L) * math.cos(a):.1f}" stroke="{col}" stroke-width="{2 if i % 5 == 0 else 1}" opacity=".85"/>')
            if i % 10 == 0:
                f = f0 + (f1 - f0) * i / n
                body.append(t(cx + (R0 - 48) * math.sin(a), cy - (R0 - 48) * math.cos(a) + 5, f"{f:.0f}", 15, col, .9, "middle",
                              f'transform="rotate({math.degrees(a):.1f} {cx + (R0 - 48) * math.sin(a):.1f} {cy - (R0 - 48) * math.cos(a) + 5:.1f})"'))
        body.append(t(cx + (R0 - 10) * math.sin(math.radians(a0 - 4)), cy - (R0 - 10) * math.cos(math.radians(a0 - 4)), lbl, 13, col, .9, "end", 'letter-spacing="3"'))
    na = math.radians(14)
    body.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 1040 * math.sin(na):.1f}" y2="{cy - 1040 * math.cos(na):.1f}" stroke="{RED}" stroke-width="4" filter="url(#glow)"/>')
    body.append(t(W / 2, 120, "1 4 5 . 8 0 0", 70, TEXT, 1, "middle", 'font-weight="300" letter-spacing="6" filter="url(#glow)"'))
    body.append(t(W / 2, 162, "MHz  //  ISS APRS DOWNLINK  //  NFM", 16, YEL, .85, "middle", 'letter-spacing="6"'))
    body.append(mark(W / 2, H - 40, CYAN, "middle"))
    defs = rad("dialbg", [(0, "#151a2a", 1), (1, "#04050a", 1)], cy="100%", r="90%")
    svg("sig-tuning-dial", "".join(body), extra_defs=defs)


# ------------------------------------------------------------------ 09 smith chart
def smith():
    cx, cy, R = W / 2, H / 2, 420
    body = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#060a16" stroke="{CYAN}" stroke-width="3" filter="url(#softglow)"/>',
            f'<clipPath id="sc"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><g clip-path="url(#sc)">']
    for rr in [.2, .5, 1, 2, 5]:  # constant-resistance circles
        c = rr / (1 + rr); rad_ = 1 / (1 + rr)
        body.append(f'<circle cx="{cx + c * R:.1f}" cy="{cy}" r="{rad_ * R:.1f}" fill="none" stroke="{CYAN}" stroke-width="1.2" opacity=".45"/>')
    for x in [.2, .5, 1, 2, 5]:  # constant-reactance arcs
        for s in (1, -1):
            body.append(f'<circle cx="{cx + R:.1f}" cy="{cy - s * R / x:.1f}" r="{R / x:.1f}" fill="none" stroke="{MAG}" stroke-width="1.2" opacity=".4"/>')
    body.append(f'<line x1="{cx - R}" y1="{cy}" x2="{cx + R}" y2="{cy}" stroke="{CYAN}" stroke-width="1.5" opacity=".6"/>')
    # a sweep trace spiralling to the match point
    pts = []
    for i in range(240):
        u = i / 239
        rr, a = .75 * (1 - u) ** 1.3 + .04, u * 9.5 + .6
        pts.append(f"{cx + rr * R * math.cos(a):.1f},{cy - rr * R * math.sin(a):.1f}")
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{YEL}" stroke-width="3" filter="url(#softglow)"/>')
    body.append("</g>")
    body.append(f'<circle cx="{cx + 16}" cy="{cy - 6}" r="7" fill="{YEL}" filter="url(#glow)"/>')
    body.append(t(cx + 34, cy - 18, "Z = 50.8 − j1.2 Ω   VSWR 1.03", 15, YEL, .95, extra='letter-spacing="1"'))
    body.append(t(60, 80, "SMITH // MATCHED", 24, TEXT, .95, extra='letter-spacing="8" font-weight="700"'))
    body.append(tag(60, 108, "NanoVNA  //  S11  //  430-440 MHz"))
    body.append(mark(W - 60, H - 50, MAG, "end"))
    body.append(brackets(28, 70, CYAN))
    svg("sig-smith", "".join(body), bg="#03040a")


# ------------------------------------------------------------------ 10 cell hex coverage
def cell_hex():
    r = random.Random(510)
    R = 74
    body = []
    towers = []
    for row in range(-1, 10):
        for col in range(-1, 17):
            x = col * R * 1.5 + 40; y = row * R * math.sqrt(3) + (col % 2) * R * math.sqrt(3) / 2
            pts = " ".join(f"{x + R * math.cos(math.radians(60 * k)):.1f},{y + R * math.sin(math.radians(60 * k)):.1f}" for k in range(6))
            v = r.random()
            col_ = [CYAN, MAG, VIOLET, TEAL][(row * 3 + col) % 4]
            body.append(f'<polygon points="{pts}" fill="{col_}" fill-opacity="{.03 + v * .12:.2f}" stroke="{col_}" stroke-width="1.2" stroke-opacity=".35"/>')
            if v > .8:
                towers.append((x, y, col_))
    for x, y, c in towers:
        body.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R * 1.6:.0f}" fill="none" stroke="{c}" stroke-width="1.5" stroke-dasharray="4 6" opacity=".5"/>')
        body.append(f'<path d="M{x:.0f},{y - 18:.0f} L{x - 10:.0f},{y + 16:.0f} M{x:.0f},{y - 18:.0f} L{x + 10:.0f},{y + 16:.0f} M{x - 6:.0f},{y + 4:.0f} H{x + 6:.0f}" '
                    f'stroke="{TEXT}" stroke-width="2.5" fill="none" filter="url(#softglow)"/>')
        body.append(t(x + 16, y - 14, f"PCI {r.randint(1, 503)}", 12, c, .95, extra='font-weight="700"'))
        body.append(t(x + 16, y + 2, f"B{r.choice([3, 8, 20, 28, 40])}  {r.randint(-110, -70)} dBm", 11, TEXT, .7))
    body.append(f'<rect x="0" y="{H - 150}" width="{W}" height="150" fill="{VOID}" opacity=".85"/>')
    body.append(t(60, H - 92, "CELL // LTE SURVEY", 26, TEXT, .95, extra='letter-spacing="10" font-weight="700"'))
    body.append(tag(60, H - 62, f"{len(towers)} eNodeB  //  FALCON  //  PASSIVE ONLY", MAG))
    body.append(mark(W - 60, H - 62, CYAN, "end"))
    svg("sig-cell-hex", "".join(body), bg="#04060c")


# ------------------------------------------------------------------ 11 digital modes decode wall
def decode_wall():
    r = random.Random(511)
    body = []
    # thin waterfall band across the top
    for col in range(0, W, 8):
        for row in range(26):
            v = r.random() * .25
            for c in (240, 610, 980, 1330, 1700):
                v += .8 * math.exp(-((col - c - row * .8) / 10) ** 2)
            if v > .15:
                body.append(f'<rect x="{col}" y="{60 + row * 8}" width="8.4" height="8.4" fill="{heat(min(v, 1))}"/>')
    calls = ["ZS6WAR", "ZS1AF", "V51XX", "A25RF", "7P8OK", "ZS2NEO", "Z21SDR", "ZS5GH", "3DA0ZZ", "ZS4TX", "C91RF", "ZS3OPS"]
    grids = ["KG46", "JF96", "JG87", "KG52", "KG30", "KF26", "KH61", "KF59", "KG53", "KG30", "KH84", "JG97"]
    msgs = ["CQ {a} {g}", "{a} {b} -12", "{b} {a} R-08", "{a} {b} RR73", "{a} {b} 73", "CQ DX {a} {g}"]
    y = 330
    for i in range(22):
        a, b = r.sample(calls, 2)
        msg = r.choice(msgs).format(a=a, b=b, g=r.choice(grids))
        hot = "CQ" in msg
        col = YEL if hot else (MAG if "RR73" in msg else CYAN)
        line = f"{4 + i // 4:02d}{r.randint(0, 5)}{r.choice([0, 5])}{r.randint(0, 5)}0  {r.randint(-24, 6):+03d}  {r.uniform(-.5, 1.5):+.1f}  {r.randint(300, 2900):4d} ~  {msg}"
        x = 120 if i < 11 else W / 2 + 40
        yy = y + (i % 11) * 56
        if hot:
            body.append(f'<rect x="{x - 14}" y="{yy - 28}" width="{len(line) * 12.3:.0f}" height="38" fill="{YEL}" opacity=".07"/>')
        body.append(t(x, yy, line, 20, col, .92, extra='letter-spacing="1"' + (' filter="url(#softglow)"' if hot else "")))
    body.append(t(W - 60, 40, "FT8  //  14.074 MHz  //  WSJT-X / JTDX", 14, CYAN, .8, "end", 'letter-spacing="4"'))
    body.append(mark(60, H - 40, YEL))
    svg("sig-decode-wall", "".join(body), bg="#04050a")


# ------------------------------------------------------------------ 12 oscilloscope lissajous
def oscilloscope():
    x0, y0, w, h = 300, 120, W - 600, H - 260
    body = [f'<rect x="{x0 - 30}" y="{y0 - 30}" width="{w + 60}" height="{h + 60}" rx="46" fill="#0a0f12" stroke="{DIM}" stroke-width="3"/>',
            f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="26" fill="url(#crt)"/>']
    for i in range(1, 10):
        x = x0 + w * i / 10
        body.append(f'<line x1="{x:.0f}" y1="{y0}" x2="{x:.0f}" y2="{y0 + h}" stroke="{TEAL}" stroke-width="1" opacity="{.35 if i == 5 else .14}"/>')
    for i in range(1, 8):
        y = y0 + h * i / 8
        body.append(f'<line x1="{x0}" y1="{y:.0f}" x2="{x0 + w}" y2="{y:.0f}" stroke="{TEAL}" stroke-width="1" opacity="{.35 if i == 4 else .14}"/>')
    cx, cy = x0 + w / 2, y0 + h / 2
    pts = [f"{cx + w * .36 * math.sin(3 * s / 400 + .5):.1f},{cy + h * .36 * math.sin(4 * s / 400):.1f}" for s in range(0, 2600)]
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{TEAL}" stroke-width="10" opacity=".12" filter="url(#bigglow)"/>')
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{TEAL}" stroke-width="2.4" filter="url(#softglow)"/>')
    body.append(t(x0 + 24, y0 + 40, "CH1 200mV  CH2 200mV  X-Y  3:4", 16, TEAL, .9, extra='letter-spacing="2"'))
    body.append(t(x0 + w - 24, y0 + h - 24, "TRIG'D", 16, YEL, .9, "end", 'letter-spacing="4"'))
    body.append(mark(W / 2, H - 50, TEAL, "middle"))
    defs = rad("crt", [(0, "#0b2a24", 1), (1, "#020807", 1)])
    svg("sig-oscilloscope", "".join(body), bg="#030405", extra_defs=defs)


# ------------------------------------------------------------------ 13 bluetooth swarm
def ble_swarm():
    r = random.Random(513)
    nodes = [(r.uniform(80, W - 80), r.uniform(80, H - 80), r.random()) for _ in range(90)]
    body = []
    for i, (x, y, v) in enumerate(nodes):
        for (x2, y2, _) in nodes[i + 1:]:
            d = math.hypot(x - x2, y - y2)
            if d < 190:
                body.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{CYAN}" stroke-width="1" opacity="{.35 * (1 - d / 190):.2f}"/>')
    names = ["Pixel Buds", "Tile_7F2A", "Polar H10", "[TV] Lounge", "JBL Flip", "MiBand 8", "AirTag?", "Garmin 955", "Bose QC", "Govee H613"]
    for x, y, v in nodes:
        col = MAG if v > .85 else (VIOLET if v > .6 else CYAN)
        rr = 3 + v * 5
        body.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr * 3:.0f}" fill="{col}" opacity=".08"/>')
        body.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="{col}" filter="url(#softglow)"/>')
        if v > .85:
            body.append(t(x + 14, y - 8, r.choice(names), 13, TEXT, .85))
            body.append(t(x + 14, y + 8, f"{r.randint(-95, -40)} dBm  {':'.join(f'{r.randint(0, 255):02X}' for _ in range(3))}:XX:XX:XX", 11, col, .8))
    body.append(f'<g transform="translate({W / 2 - 60} {H / 2 - 100}) scale(10)" opacity=".85" filter="url(#glow)">'
                f'<path d="M3.5,5.5 L10,11 L6.5,14 V2 L10,5 L3.5,10.5" fill="none" stroke="{TEXT}" stroke-width=".8" stroke-linecap="round" stroke-linejoin="round"/></g>')
    body.append(t(60, 80, "BLE // ADVERTISING SWARM", 24, TEXT, .95, extra='letter-spacing="8" font-weight="700"'))
    body.append(tag(60, 108, f"{len(nodes)} DEVICES  //  UBERTOOTH  //  2402-2480 MHz"))
    body.append(mark(W - 60, H - 50, MAG, "end"))
    svg("sig-ble-swarm", "".join(body), bg="#05040d")


# ------------------------------------------------------------------ 14 warmachine (hero / default)
def warmachine():
    r = random.Random(514)
    hz = 640
    body = [f'<rect width="{W}" height="{hz}" fill="url(#wsky)"/>', stars(r, 200, hz - 100)]
    # waterfall-coloured horizon glow + perspective floor
    body.append(f'<rect y="{hz - 140}" width="{W}" height="140" fill="url(#whz)"/>')
    for i in range(-40, 41):
        body.append(f'<line x1="{W / 2 + i * 6}" y1="{hz}" x2="{W / 2 + i * W * 2 / 40:.0f}" y2="{H}" stroke="{MAG}" stroke-width="1.3" opacity=".45"/>')
    for k in range(1, 18):
        y = hz + (H - hz) * (k / 17) ** 2.2
        body.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" stroke="{MAG}" stroke-width="1.3" opacity="{.15 + .5 * k / 17:.2f}"/>')
    body.append(f'<rect y="{hz - 2}" width="{W}" height="4" fill="{CYAN}" filter="url(#bigglow)"/>')
    # spectrum skyline on the horizon
    pts = []
    for x in range(0, W + 1, 8):
        v = .05 + r.random() * .05
        for c, w, s in [(260, 30, .5), (520, 8, .9), (760, 60, .35), (1010, 12, .8), (1240, 40, .55), (1500, 6, 1), (1700, 25, .6)]:
            v += s * math.exp(-((x - c) / w) ** 2)
        pts.append(f"{x},{hz - v * 260:.1f}")
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{CYAN}" stroke-width="2.4" filter="url(#softglow)"/>')
    # lattice mast on the right
    mx, top = W * .83, 150
    body.append(f'<g stroke="{TEXT}" stroke-width="2" fill="none" opacity=".85">'
                f'<path d="M{mx - 46},{hz} L{mx},{top} L{mx + 46},{hz}"/>'
                + "".join(f'<path d="M{mx - 46 * (1 - (k / 10)):.1f},{hz - (hz - top) * k / 10:.1f} L{mx + 46 * (1 - ((k + 1) / 10)):.1f},{hz - (hz - top) * (k + 1) / 10:.1f}"/>' for k in range(10))
                + f'<path d="M{mx - 40},{top + 60} H{mx + 40} M{mx - 30},{top + 40} H{mx + 30} M{mx - 22},{top + 20} H{mx + 22}"/></g>')
    for k in range(1, 5):
        body.append(f'<path d="M{mx - 40 * k},{top - 6 - 18 * k} A{60 * k},{60 * k} 0 0 1 {mx + 40 * k},{top - 6 - 18 * k}" fill="none" stroke="{MAG}" stroke-width="2" opacity="{.9 - k * .18:.2f}" filter="url(#softglow)"/>')
    body.append(f'<circle cx="{mx}" cy="{top}" r="6" fill="{RED}" filter="url(#glow)"/>')
    body.append(warmark(W * .42, 360, 120, "S I G I N T   //   S D R   //   W A R D R I V E"))
    body.append(tag(60, H - 40, "DRAGONOS NOBLE BASE  //  KALI + BLACKARCH LAYERS"))
    body.append(brackets(28, 70, CYAN))
    defs = (lin("wsky", [(0, "#02030a", 1), (.7, "#14082a", 1), (1, "#2a0a3a", 1)])
            + lin("whz", [(0, MAG, 0), (1, MAG, .35)]))
    svg("sig-warmachine", "".join(body), extra_defs=defs)


WALLPAPERS = [
    ("sig-warmachine", "Warmachine", warmachine), ("sig-waterfall", "Waterfall", waterfall),
    ("sig-spectrum", "Spectrum", spectrum), ("sig-constellation", "Constellation", constellation),
    ("sig-adsb-scope", "ADS-B Scope", adsb_scope), ("sig-wardrive-map", "Wardrive Map", wardrive_map),
    ("sig-orbits", "Orbits", orbits), ("sig-yagi", "Yagi", yagi), ("sig-tuning-dial", "Tuning Dial", tuning_dial),
    ("sig-smith", "Smith Chart", smith), ("sig-cell-hex", "Cell Survey", cell_hex),
    ("sig-decode-wall", "Decode Wall", decode_wall), ("sig-oscilloscope", "Oscilloscope", oscilloscope),
    ("sig-ble-swarm", "BLE Swarm", ble_swarm),
]

if __name__ == "__main__":
    for _, _, fn in WALLPAPERS:
        fn()
    names = wp1.OUT / "names.tsv"
    existing = names.read_text() if names.exists() else ""
    extra = "".join(f"af-{s}\t{n}\n" for s, n, _ in WALLPAPERS if f"af-{s}\t" not in existing)
    names.write_text(existing + extra)
    print(f"wrote {len(WALLPAPERS)} wallpapers to {wp1.OUT}")

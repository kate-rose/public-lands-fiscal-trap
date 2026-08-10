#!/usr/bin/env python3
"""Spike: crochet chart generator for an oval (stadium) face worked in the round.

Given a target face size (length x width, inches) and a single-crochet gauge,
this computes the round-by-round plan for a classic crocheted oval —
foundation chain up the middle, then continuous rounds with 3 increases at
each end cap per round — and emits:

  * an SVG symbol chart (Craft Yarn Council-style symbols: chain ovals,
    "+" for sc, V-stems for increases, alternating round colors, numbered
    rounds, legend, per-round stitch counts)
  * a written pattern (US terms) as plain text

This is a proof-of-concept for chart rendering + stitch math. The full
engine (see ../README.md) generalizes shapes, stitch heights, gauge
calibration from physical feedback, etc.

Usage:
  python3 oval_chart.py --length 6.0 --width 3.0 --spi 3.5 --rpi 4.0 \
      --title "Sample face" --out output/sample-stadium-6x3

Stdlib only. Python 3.9+.
"""

import argparse
import math
import os

INK = "#232323"      # odd rounds
ALT = "#d81b7a"      # even rounds
MUTED = "#666666"

STITCH_PITCH = 16.0  # px between stitch centers along a round
ROUND_PITCH = 15.0   # px between rounds (radial)


def round_half_up(x: float) -> int:
    return int(math.floor(x + 0.5))


# ---------------------------------------------------------------- plan model

def build_plan(length_in: float, width_in: float, spi: float, rpi: float):
    """Solve the stadium face: foundation chain + rounds with cap increases.

    Model: the face is a rectangle (length-width) long with a semicircular
    cap (radius width/2) at each end. The foundation chain spans the
    rectangle; each round adds 3 sc at each cap (the flat-circle rule of
    +6 sc per round, split across the two ends).
    """
    if length_in < width_in:
        length_in, width_in = width_in, length_in
    straight_in = length_in - width_in
    side_sts = max(1, round_half_up(straight_in * spi))
    rounds = max(2, round_half_up((width_in / 2.0) * rpi))
    counts = [2 * side_sts + 6 * r for r in range(1, rounds + 1)]
    return {
        "length_in": length_in,
        "width_in": width_in,
        "spi": spi,
        "rpi": rpi,
        "side_sts": side_sts,          # plain sc per straight side
        "rounds": rounds,
        "foundation_ch": side_sts + 2,
        "counts": counts,              # stitch count after each round
    }


def cap_multiplicities(r: int):
    """For one end cap at round r>=2: children per parent stitch.

    The cap on round r-1 holds 3(r-1) sts; 3 of them are doubled (inc),
    evenly spaced, with the increase positions staggered on alternate
    rounds so the caps stay round instead of forming corners.
    Returns a list of length 3(r-1) whose entries are 1 or 2 (sum = 3r).
    """
    g = r - 1
    n = 3 * g
    off = (g // 2) if (r % 2 == 0) else 0
    mult = [1] * n
    for k in range(3):
        mult[(off + k * g) % n] = 2
    return mult


# ---------------------------------------------------------- chart geometry

def cap_point(cx: float, d: float, alpha_deg: float):
    a = math.radians(alpha_deg)
    return (cx + d * math.cos(a), d * math.sin(a))


def cap_slots(r_index: int, d: float, ax: float, side: str, n: int):
    """Even slots along one semicircular cap, in round-traversal order.

    Traversal is counter-clockwise as drawn: top side right->left,
    left cap top->bottom (via the far-left apex), bottom side left->right,
    right cap bottom->top (via the far-right apex).
    Returns [(x, y, radial_angle_deg), ...].
    """
    out = []
    for j in range(n):
        frac = (j + 0.5) * 180.0 / n
        if side == "left":
            alpha = 270.0 - frac          # 270 -> 90 through 180 (left apex)
            cx = -ax / 2.0
        else:
            alpha = 90.0 - frac           # 90 -> -90 through 0 (right apex)
            cx = ax / 2.0
        x, y = cap_point(cx, d, alpha)
        out.append((x, y, alpha))
    return out


def side_slots(d: float, ax: float, side_sts: int, which: str):
    xs = []
    for i in range(side_sts):
        step = (i + 0.5) * STITCH_PITCH
        if which == "top":                # right -> left
            xs.append((ax / 2.0 - step, -d, 90.0))
        else:                             # bottom: left -> right
            xs.append((-ax / 2.0 + step, d, 90.0))
    return xs


# ------------------------------------------------------------- svg helpers

class SVG:
    def __init__(self):
        self.parts = []

    def add(self, s):
        self.parts.append(s)

    def line(self, x1, y1, x2, y2, color, width=1.0):
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def sc(self, x, y, angle, color):
        """Single crochet '+': one bar radial, one tangential."""
        self.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({angle:.1f})">'
                 f'<line x1="-4.6" y1="0" x2="4.6" y2="0" stroke="{color}" stroke-width="1.8" stroke-linecap="round"/>'
                 f'<line x1="0" y1="-4.6" x2="0" y2="4.6" stroke="{color}" stroke-width="1.8" stroke-linecap="round"/>'
                 f'</g>')

    def chain(self, x, y, angle, color):
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5.4" ry="3.3" '
                 f'transform="rotate({angle:.1f} {x:.1f} {y:.1f})" '
                 f'fill="none" stroke="{color}" stroke-width="1.6"/>')

    def badge(self, x, y, num, color):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.2" fill="white" '
                 f'stroke="{color}" stroke-width="1.2"/>')
        self.add(f'<text x="{x:.1f}" y="{y + 2.9:.1f}" font-size="8.5" font-weight="bold" '
                 f'text-anchor="middle" fill="{color}" '
                 f'font-family="Helvetica,Arial,sans-serif">{num}</text>')

    def text(self, x, y, s, size=11, color=INK, weight="normal", anchor="start"):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" '
                 f'font-weight="{weight}" text-anchor="{anchor}" '
                 f'font-family="Helvetica,Arial,sans-serif">{s}</text>')


def render_chart(plan, title, subtitle, note=""):
    S = plan["side_sts"]
    R = plan["rounds"]
    ax = S * STITCH_PITCH

    svg = SVG()
    stems = SVG()   # drawn beneath symbols

    # foundation chain along the spine
    n_ch = plan["foundation_ch"]
    span = ax + STITCH_PITCH
    for k in range(n_ch):
        x = -span / 2.0 + k * (span / (n_ch - 1))
        svg.chain(x, 0.0, 0.0, INK)

    start_marker = None
    for r in range(1, R + 1):
        d = r * ROUND_PITCH
        color = ALT if r % 2 == 0 else INK
        cap_n = 3 * r

        top = side_slots(d, ax, S, "top")
        bottom = side_slots(d, ax, S, "bottom")
        left = cap_slots(r, d, ax, "left", cap_n)
        right = cap_slots(r, d, ax, "right", cap_n)

        for (x, y, ang) in top + bottom:
            svg.sc(x, y, ang, color)
        for (x, y, ang) in left + right:
            svg.sc(x, y, ang, color)

        if r == 1:
            start_marker = top[0]  # first stitch worked

        # increase stems: children of a doubled parent share a V to the
        # parent stitch on the previous round's cap
        if r >= 2:
            mult = cap_multiplicities(r)
            for side, slots in (("left", left), ("right", right)):
                parents = cap_slots(r - 1, (r - 1) * ROUND_PITCH, ax, side, 3 * (r - 1))
                child = 0
                for p, m in enumerate(mult):
                    if m == 2:
                        px, py, pang = parents[p]
                        pa = math.radians(pang)
                        pbx = px + 4.0 * math.cos(pa)
                        pby = py + 4.0 * math.sin(pa)
                        for c in (child, child + 1):
                            cx_, cy_, cang = slots[c]
                            ca = math.radians(cang)
                            cbx = cx_ - 5.5 * math.cos(ca)
                            cby = cy_ - 5.5 * math.sin(ca)
                            stems.line(cbx, cby, pbx, pby, color, 1.0)
                    child += m

        # round-number badge riding the round path at the upper-right
        # diagonal, snapped to the midpoint between two cap stitches so the
        # badge never covers a symbol (symbol count must equal stitch count)
        target = -40.0
        gaps = [90.0 - j * 180.0 / cap_n for j in range(cap_n + 1)]
        alpha_b = min(gaps, key=lambda a: abs(a - target))
        bx, by = cap_point(ax / 2.0, d, alpha_b)
        svg.badge(bx, by, r, color)

    # start marker: small solid triangle pointing in the direction of work
    sx, sy, _ = start_marker
    svg.add(f'<path d="M {sx + 13.5:.1f} {sy - 4.0:.1f} L {sx + 13.5:.1f} {sy + 4.0:.1f} '
            f'L {sx + 6.5:.1f} {sy:.1f} Z" fill="{INK}"/>')

    # ---- assemble page
    half_w = ax / 2.0 + R * ROUND_PITCH + 14
    half_h = R * ROUND_PITCH + 14
    pad = 30
    title_h = 76 if note else 58
    legend_h = 96
    W = 2 * half_w + 2 * pad
    H = title_h + 2 * half_h + legend_h + 2 * pad
    ox = W / 2.0
    oy = title_h + pad + half_h

    out = []
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" '
               f'viewBox="0 0 {W:.0f} {H:.0f}">')
    out.append(f'<rect width="{W:.0f}" height="{H:.0f}" fill="white"/>')
    out.append(f'<text x="{pad}" y="34" font-size="17" font-weight="bold" fill="{INK}" '
               f'font-family="Helvetica,Arial,sans-serif">{title}</text>')
    out.append(f'<text x="{pad}" y="52" font-size="11" fill="{MUTED}" '
               f'font-family="Helvetica,Arial,sans-serif">{subtitle}</text>')
    if note:
        out.append(f'<text x="{pad}" y="68" font-size="10" fill="{MUTED}" '
                   f'font-family="Helvetica,Arial,sans-serif">{note}</text>')
    out.append(f'<g transform="translate({ox:.1f} {oy:.1f})">')
    out.extend(stems.parts)
    out.extend(svg.parts)
    out.append('</g>')

    # ---- legend
    ly = title_h + 2 * pad + 2 * half_h + 12
    lg = SVG()
    lg.chain(pad + 10, ly, 0.0, INK)
    lg.text(pad + 24, ly + 4, "chain (ch)")
    lg.sc(pad + 116, ly, 0.0, INK)
    lg.text(pad + 130, ly + 4, "single crochet (sc)")
    # inc glyph: two sc whose stems converge on the shared stitch below
    ix = pad + 262
    lg.line(ix - 7, ly - 3, ix, ly + 7, INK, 1.0)
    lg.line(ix + 7, ly - 3, ix, ly + 7, INK, 1.0)
    lg.sc(ix - 7, ly - 8, 0, INK)
    lg.sc(ix + 7, ly - 8, 0, INK)
    lg.text(ix + 20, ly + 4, "inc — 2 sc in same st")
    ly2 = ly + 22
    lg.add(f'<path d="M {pad + 16:.1f} {ly2 - 4:.1f} L {pad + 16:.1f} {ly2 + 4:.1f} '
           f'L {pad + 9:.1f} {ly2:.1f} Z" fill="{INK}"/>')
    lg.text(pad + 24, ly2 + 4,
            "start of Rnd 1 · continuous spiral, worked counter-clockwise")
    lg.text(pad + 16, ly2 + 22, "odd rounds", 11, INK, "bold")
    lg.text(pad + 92, ly2 + 22, "even rounds", 11, ALT, "bold")
    counts = " · ".join(f"Rnd {i + 1}: {c}" for i, c in enumerate(plan["counts"]))
    lg.text(pad + 16, ly2 + 42,
            f"Foundation: ch {plan['foundation_ch']} · stitch counts per round:",
            10, MUTED)
    lg.text(pad + 16, ly2 + 56, counts, 10, MUTED)
    out.extend(lg.parts)
    out.append('</svg>')
    return "\n".join(out)


# --------------------------------------------------------- written pattern

def cap_tokens(r: int):
    """One end cap as [('sc', n) | ('inc', 1), ...] tokens."""
    out = []
    for m in cap_multiplicities(r):
        if m == 1:
            if out and out[-1][0] == "sc":
                out[-1] = ("sc", out[-1][1] + 1)
            else:
                out.append(("sc", 1))
        else:
            out.append(("inc", 1))
    return out


def round_text(r: int, side_sts: int) -> str:
    cap = cap_tokens(r)
    tokens = []
    for tok in [("sc", side_sts)] + cap + [("sc", side_sts)] + cap:
        if tok[0] == "sc" and tokens and tokens[-1][0] == "sc":
            tokens[-1] = ("sc", tokens[-1][1] + tok[1])
        else:
            tokens.append(tok)
    return ", ".join("inc" if t == "inc" else f"sc {n}" for t, n in tokens)


def render_pattern(plan, title, subtitle):
    S = plan["side_sts"]
    lines = []
    lines.append(title.upper())
    lines.append(subtitle)
    lines.append("US terms. inc = 2 sc in the same stitch. Worked in a continuous")
    lines.append("spiral (no joins) — mark the first st of each round.")
    lines.append("")
    lines.append(f"Foundation: ch {plan['foundation_ch']}.")
    lines.append(
        f"Rnd 1: starting in 2nd ch from hook, sc in {S} chs, 3 sc in end ch; "
        f"rotate and work the free loops of the other side: sc in {S} chs, "
        f"3 sc in end ch — {plan['counts'][0]} sts."
    )
    lines.append(
        "        (Off by one at an end? Add or skip one sc in the end ch to "
        "hit the count — the caps absorb it.)"
    )
    for r in range(2, plan["rounds"] + 1):
        lines.append(
            f"Rnd {r}: {round_text(r, S)} — {plan['counts'][r - 1]} sts."
        )
    n = plan["counts"][-1]
    lines.append("")
    lines.append(
        f"Turning rnd: sc in back loop only of each st around ({n} sts) — or your"
    )
    lines.append(
        "front-post turn — to break the fabric 90° into the sides. Then work"
    )
    lines.append("even rnds ({} sc) to the depth of the object.".format(n))
    lines.append("")
    lines.append("generated by cozychart spike v0")
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--length", type=float, required=True, help="face length, inches")
    ap.add_argument("--width", type=float, required=True, help="face width, inches")
    ap.add_argument("--spi", type=float, default=3.5, help="stitches per inch (default worsted sc: 3.5)")
    ap.add_argument("--rpi", type=float, default=4.0, help="rounds per inch (default worsted sc: 4.0)")
    ap.add_argument("--title", default="Face chart")
    ap.add_argument("--note", default="", help="extra note appended to the subtitle")
    ap.add_argument("--out", required=True, help="output path prefix (writes .svg and .txt)")
    args = ap.parse_args()

    plan = build_plan(args.length, args.width, args.spi, args.rpi)
    subtitle = (f"{plan['length_in']:.1f} × {plan['width_in']:.1f} in stadium · sc fill · "
                f"gauge {plan['spi']:g} sts × {plan['rpi']:g} rnds per inch")

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out + ".svg", "w") as f:
        f.write(render_chart(plan, args.title, subtitle, args.note))
    with open(args.out + ".txt", "w") as f:
        f.write(render_pattern(plan, args.title,
                               subtitle + (f" · {args.note}" if args.note else "")))

    print(f"side sts {plan['side_sts']} · rounds {plan['rounds']} · "
          f"foundation ch {plan['foundation_ch']}")
    print("counts:", ", ".join(map(str, plan["counts"])))
    print(f"wrote {args.out}.svg and {args.out}.txt")


if __name__ == "__main__":
    main()

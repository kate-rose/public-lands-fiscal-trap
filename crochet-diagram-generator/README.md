# cozychart — crochet diagram generator (plan, v0)

A generator that turns **object dimensions + your gauge** into an
**easy-to-read crochet symbol chart** (plus a written pattern) for the
front/top face of a cozy — so covering a strange object at the right size
is a matter of measuring, not guessing. Working name `cozychart`; rename at
will.

This is the toolkit behind an adversarial art project — crocheted cozies
for surveillance cameras and other strange devices. The tool's whole job
is making the diagram fit the object and read like a published chart; the
art is yours.

## The loop it supports

```
model sheet ──▶ stitch plan ──▶ chart + written pattern ──▶ you crochet it
   ▲  (device dims,   (rounds,        (SVG diagram,              │
   │    face shape)    counts)         US-terms text)            ▼
   └────────────── feedback: measured size, ruffle/cup, photos ──┘
                   (recalibrates gauge + increase rate)
```

The chart covers the **face** (front/top). At the last face round you work
your turning round — BLO or front-post — and run even rounds down the
sides, so the face chart is the part that has to be dimensionally right.

## Recommended approach

**A small Python CLI + data files in a repo, operated through Claude
sessions** — the same repo-plus-CLI shape as your other Claude-driven
projects, but deliberately standalone: this repo shares nothing (history,
references, hosting) with any other project. No server, nothing to deploy
or maintain; every generated pattern is a committed, versioned file you
can print or publish.

The division of labor that makes this work:

- **Claude does the language-shaped parts.** Reading a manufacturer spec
  sheet PDF or product page and extracting face dimensions into a device
  model sheet (with the source cited); interpreting feedback like "it came
  out a half inch wide and ruffled from round 5" into parameter changes;
  running the CLI and iterating.
- **The tool does the deterministic parts.** Stitch math, increase
  scheduling, symbol layout, rendering. Same inputs, same chart, every
  time — and unit-testable, which matters because crocheters count.

Why not a web app first: the hard, valuable part is the **engine** (math +
rendering). A static pattern-viewer or entry form can wrap the same engine
later (phase 3) if it earns its keep; starting there would slow down the
part you actually need — test diagrams for real objects.

## Layout (target)

```
.
├── README.md            ← this plan
├── devices/             ← model sheets, one TOML per device (stdlib-readable)
│   └── flock-falcon.toml     (placeholder dims — to fill from spec sheet)
├── cozychart/           ← the engine (phase 1)
│   ├── plan.py          face solvers: circle, stadium, rounded-rect, rect-rows
│   ├── chart.py         SVG symbol renderer
│   ├── pattern.py       written instructions (US terms)
│   └── calibrate.py     feedback → adjusted gauge/increase rate (phase 2)
├── makes/               ← one file per physical test: yarn, hook, measured
│   │                      gauge, deviations, what changed next (phase 2)
├── patterns/            ← generated releases: SVG + txt (+ HTML page, phase 3)
└── spike/               ← proof-of-concept (working now — see below)
```

## The math that matters

- **Gauge is the whole ballgame.** Inputs are stitches-per-inch and
  rounds-per-inch from *your* swatch (defaults per yarn weight for first
  drafts). Every dimension converts through gauge; nothing is hardcoded.
- **Faces worked in the round** (circle, oval/stadium, rounded rect):
  foundation chain spans `length − width`; each round adds increases at
  the curved ends. The spike uses the classic sc rule (+6/round, 3 per end
  cap, staggered so caps stay round). Phase 1 upgrade: derive the increase
  rate *geometrically* from gauge (`2π × round-height ÷ stitch-width`),
  which reproduces the folk rules (≈6 for sc, ≈12 for dc) and corrects
  them when a gauge is off-square — the usual cause of ruffling/cupping.
- **Faces worked flat** (plain rectangle): rows × stitches straight from
  gauge; trivial but worth having for boxy devices.
- **Ease**: a percentage knob per device (0 = exact face; slightly
  negative = snug). Sides inherit the last face count after the turning
  round.
- **Every output states per-round stitch counts**, and the chart draws
  exactly that many symbols — counts are the contract with the maker.

## Chart output (what "easy to read" means here)

Standard symbol-chart conventions, print-first (the spike implements all
of these already):

- Craft Yarn Council-style symbols: chain ovals, `+` for sc, V-stems for
  increases; taller stitches (hdc/dc T-bars) in phase 2.
- Rounds alternate two ink colors so your eye can hold a round.
- Round-number badges snapped to gaps between stitches (a covered symbol
  is a miscounted symbol), start marker, direction note (counter-clockwise
  spiral), legend, and the per-round count line.
- SVG output: crisp at any print size; print from the browser, or batch to
  PDF later. Release format (phase 3): one HTML page per device — chart +
  written pattern + notes + a photo of the finished cozy.

## Feedback → calibration (phase 2, the payoff feature)

Each physical test gets a small `makes/` entry: yarn, hook, target vs
measured dimensions, fabric behavior (ruffled/cupped/flat), free-text
notes. From that the tool computes your **effective project gauge**
(measured ÷ target, applied to spi/rpi) and adjusts the increase rate if
the fabric misbehaved, then regenerates. Two or three iterations should
converge on a device-accurate pattern — recorded, so the *next* device
starts from your calibrated gauge instead of a guess.

## Device model sheets

One TOML per device (`devices/`) — see `flock-falcon.toml` for the schema:
face shape + dimensions, body depth, ease, closure style, and a `source`
block (URL, date, confidence: placeholder / manufacturer / measured).
The intake flow: hand Claude a spec sheet PDF, a product-page link, or
tape-measure numbers → Claude writes the TOML with the source cited →
generate. Note: this remote environment's network policy blocks most
outside fetches, so intake is upload/paste-first; that's also the more
reliable path (manufacturer PDFs beat scraped pages).

## Phases

- **P0 — spike** ✅ (in `spike/`): stadium face, sc, chart + written
  pattern from dims + gauge. Proves the renderer.
- **P1 — engine + tests**: package the spike into `cozychart/` with the
  geometric increase solver, all four face shapes, a real CLI
  (`cozychart generate --device devices/flock-falcon.toml --spi … --rpi …`),
  and pytest coverage for the count invariants (counts match geometry,
  symbols match counts, symmetry).
- **P2 — calibration + fabric options**: `makes/` feedback loop, hdc/dc,
  turning-round variants (BLO vs front-post), side depth, lens openings.
- **P3 — release**: per-device HTML pattern pages, a devices library
  others can PR into, optional static web viewer if wanted.

## Try the spike

```
cd spike
python3 oval_chart.py --length 6.0 --width 3.0 --spi 3.5 --rpi 4.0 \
    --title "Sample face chart" --out output/sample-stadium-6x3
```

Stdlib only, Python 3.9+. Sample output is committed in `spike/output/`.
Caveats, on purpose: sc + stadium only; the fixed +6/round rule (the
geometric solver replaces it in P1); the Rnd-1 chain anatomy is written to
one common canonicalization and flags that end caps absorb a ±1 — first
physical swatch settles the exact phrasing.

## Open questions (for Kate)

1. **Your gauge** for the reference cozy (sts + rounds over 4", yarn,
   hook) — the defaults are generic worsted.
2. **Falcon face dims** — placeholder until we read them off a spec sheet
   or you measure; also whether its face is best treated as stadium or
   rounded-rect.
3. **US terms** assumed throughout — right?
4. **Name** — `cozychart` is a working title; happy to rename before P1.
5. **License**, before the repo ever goes public — e.g. MIT for the code,
   CC BY-NC-SA for released patterns.

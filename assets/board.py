"""Split-flap departure board for the GitHub profile. Run: python3 board.py OUTDIR"""
import sys, random
from html import escape
random.seed(78)

W = 840
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
INK, TILE, SEAM, HOUSING, MUTED = "#f2f1ec", "#1b1c1f", "#0a0a0b", "#0e0e10", "#6b6e75"
YELLOW, GREEN, RED = "#ffc21a", "#3ddc84", "#ff5a4f"
GLYPHS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

COLS = [("TIME", 5), ("DESTINATION", 14), ("VIA", 13), ("STATUS", 10)]
ROWS = [
    ("03:00", "PRODUCTION",     "VIBES",      "DELAYED",    YELLOW, False),
    ("08:30", "SUTD CS+DESIGN", "LECTURE",    "BOARDING",   GREEN,  False),
    ("11:00", "LIFE",           "TRIAL & ERROR", "ON TIME", INK,    False),
    ("23:59", "DEADLINE",       "PANIC",      "FINAL CALL", YELLOW, True),
    ("--:--", "SLEEP",          "---",        "CANCELLED",  RED,    False),
]
TICKER = ("PLEASE STAND CLEAR OF THE CLOSING PULL REQUEST   ···   "
          "SUTD COMPUTER SCIENCE AND DESIGN   ···   "
          "CONNECTIONS AT LINKEDIN.COM/IN/SURAJTHESUN   ···   ")

PITCH, TW, TH, GAP = 17.4, 15.6, 24, 12
X0, FRAME = 28, 0.07
out = []

def cell(x, y, ch, colour, start, blink=False, size=16):
    """One flap tile. Cycles through random glyphs, then lands on ch."""
    out.append(f'<rect x="{x:.1f}" y="{y}" width="{TW}" height="{TH}" rx="2" fill="{TILE}"/>')
    cx, by = x + TW / 2, y + TH / 2 + size * 0.36
    if ch != " ":
        n = random.randint(4, 15)
        for i in range(n):
            g = random.choice(GLYPHS)
            out.append(f'<text class="fr" style="animation-delay:{start + i*FRAME:.2f}s" x="{cx:.1f}" y="{by:.1f}" '
                       f'fill="#8d8f94" font-size="{size}">{g}</text>')
        land = start + n * FRAME
        cls = "fin blink" if blink else "fin"
        delay = f"{land:.2f}s, 2.40s" if blink else f"{land:.2f}s"
        out.append(f'<text class="{cls}" style="animation-delay:{delay}" x="{cx:.1f}" y="{by:.1f}" '
                   f'fill="{colour}" font-size="{size}">{escape(ch)}</text>')
    out.append(f'<rect x="{x:.1f}" y="{y + TH/2 - 0.5}" width="{TW}" height="1" fill="{SEAM}"/>')

def build():
    H = 384
    out.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
 aria-label="Departure board. Suraj Kumar, SUTD. 03:00 Production via vibes, delayed. 08:30 SUTD CS plus Design via lecture, boarding. 11:00 Life via trial and error, on time. 23:59 Deadline via panic, final call. Sleep, cancelled. Please stand clear of the closing pull request. SUTD Computer Science and Design. Connections at linkedin.com/in/surajthesun.">
<style>
  text {{ font-family: {SANS}; font-weight: 700; text-anchor: middle; }}
  .fr {{ opacity: 0; animation: blip {FRAME}s steps(1); }}
  .fin {{ opacity: 0; animation: land .01s linear forwards; }}
  .blink {{ animation: land .01s linear forwards, blink 1.2s steps(1) infinite; }}
  .label {{ font-size: 10px; letter-spacing: .14em; fill: {MUTED}; text-anchor: start; font-weight: 600; }}
  .tick {{ animation: tick {{D}}s linear infinite; }}
  @keyframes blip {{ 0%, 100% {{ opacity: 1; }} }}
  @keyframes land {{ to {{ opacity: 1; }} }}
  @keyframes blink {{ 0% {{ opacity: 1; }} 50% {{ opacity: .15; }} }}
  @keyframes tick {{ to {{ transform: translateX(-{{L}}px); }} }}
  @media (prefers-reduced-motion: reduce) {{
    .fr {{ display: none; }} .fin, .blink {{ animation: none; opacity: 1; }} .tick {{ animation: none; }}
  }}
</style>
<rect width="{W}" height="{H}" rx="12" fill="{HOUSING}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="11" fill="none" stroke="#26272b"/>
<text x="{X0}" y="58" style="text-anchor:start;font-size:30px;letter-spacing:-.01em" fill="{INK}">SURAJ KUMAR</text>
<text x="{X0}" y="80" class="label" style="fill:{YELLOW}">DEPARTURES  ·  SUTD TERMINAL</text>''')
    # clock, stuck at 03:00
    cx0 = W - X0 - 5 * PITCH
    for i, ch in enumerate("03:00"):
        cell(cx0 + i * PITCH, 38, ch, YELLOW, 0.2 + i * 0.05)
    out.append(f'<text x="{W - X0}" y="80" class="label" style="text-anchor:end">LOCAL TIME, ALWAYS</text>')
    # column labels
    x = X0
    starts = []
    for name, n in COLS:
        starts.append(x)
        out.append(f'<text x="{x}" y="118" class="label">{name}</text>')
        x += n * PITCH + GAP
    out.append(f'<line x1="{X0}" y1="126" x2="{W-X0}" y2="126" stroke="#26272b"/>')
    # rows
    y = 138
    for r, (t, dest, via, status, colour, blink) in enumerate(ROWS):
        for c, (text, (name, n)) in enumerate(zip((t, dest, via, status), COLS)):
            text = text.ljust(n)
            for i, ch in enumerate(text):
                col = colour if c == 3 else INK
                cell(starts[c] + i * PITCH, y, ch, col, 0.4 + r * 0.12, blink=blink and c == 3)
        y += 34
    # ticker
    ty = y + 14
    L = round(len(TICKER) * 8.6)
    out.append(f'<clipPath id="strip"><rect x="{X0}" y="{ty}" width="{W - 2*X0}" height="34" rx="3"/></clipPath>')
    out.append(f'<rect x="{X0}" y="{ty}" width="{W - 2*X0}" height="34" rx="3" fill="#120d02"/>')
    out.append(f'<g clip-path="url(#strip)"><g class="tick">')
    for k in range(3):
        out.append(f'<text x="{X0 + 16 + k*L}" y="{ty + 22}" textLength="{L}" lengthAdjust="spacing" '
                   f'style="text-anchor:start;font-family:{MONO};font-size:14px;font-weight:600" fill="{YELLOW}">{escape(TICKER)}</text>')
    out.append('</g></g>')
    out.append('<linearGradient id="fl"><stop offset="0" stop-color="#120d02"/><stop offset="1" stop-color="#120d02" stop-opacity="0"/></linearGradient>')
    out.append('<linearGradient id="fr" x1="1" x2="0"><stop offset="0" stop-color="#120d02"/><stop offset="1" stop-color="#120d02" stop-opacity="0"/></linearGradient>')
    out.append(f'<rect x="{X0}" y="{ty}" width="40" height="34" fill="url(#fl)"/><rect x="{W-X0-40}" y="{ty}" width="40" height="34" fill="url(#fr)"/>')
    out.append('</svg>\n')
    return "\n".join(out).replace("{L}", str(L)).replace("{D}", f"{L / 70:.1f}")

open(f"{sys.argv[1]}/board.svg", "w").write(build())

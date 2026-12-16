"""Route map of projects over time for the GitHub profile. Run: python3 routemap.py OUTDIR"""
import sys
from html import escape

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
INK, MUTED, LINE, HOUSING = "#f2f1ec", "#6b6e75", "#26272b", "#0e0e10"
YELLOW, BLUE = "#ffc21a", "#6cb6ff"

# (name, date label) in order; dates are each repo's creation month
EARLY = [("WEBSITE", "JUN 23"), ("AWS PROJECT", "JUL 23"), ("TJC WAYFINDER", "DEC 23"), ("UNIBRIDGE", "APR 24")]
LATE = [("WILDDEX", "AUG 26"), ("ML NOTEBOOKS", "SEP 26"), ("FALL DETECTION", "SEP 26"),
        ("KEYGLANCE", "NOV 26"), ("TELEBOT", "DEC 26"), ("MYLIFEOS", "DEC 26"), ("LYT", "DEC 26")]

W, H, Y = 840, 206, 128

def build():
    o = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
 aria-label="Route map. 2023 to 2024: website, AWS project, TJC WayFinder, UniBridge. Express section with no stops. 2026: WildDex, ML notebooks, fall detection, Keyglance, TELEBOT, MyLifeOS, Lyt. You are here.">
<style>
  .pulse {{ transform-origin: var(--o); animation: pulse 2s ease-out infinite; }}
  @keyframes pulse {{ 0% {{ transform: scale(1); opacity: .7; }} 100% {{ transform: scale(3.2); opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; opacity: 0; }} }}
</style>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{HOUSING}" stroke="{LINE}"/>''']
    x0, step_a = 52, 62
    xa = [x0 + i * step_a for i in range(len(EARLY))]
    gap_start, gap_end = xa[-1], xa[-1] + 168
    step_b = (W - 52 - gap_end) / (len(LATE) - 1)
    xb = [gap_end + i * step_b for i in range(len(LATE))]
    # line segments
    o.append(f'<line x1="{xa[0]}" y1="{Y}" x2="{xa[-1]}" y2="{Y}" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<line x1="{gap_start}" y1="{Y}" x2="{gap_end}" y2="{Y}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    o.append(f'<line x1="{xb[0]}" y1="{Y}" x2="{xb[-1]}" y2="{Y}" stroke="{YELLOW}" stroke-width="5" stroke-linecap="round"/>')
    mid = (gap_start + gap_end) / 2
    o.append(f'<text x="{mid}" y="{Y-14}" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="9.5" letter-spacing="1.3" fill="{MUTED}">EXPRESS</text>')
    o.append(f'<text x="{mid}" y="{Y+26}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{MUTED}">NO STOPS</text>')
    # line names
    o.append(f'<text x="{xa[0]-8}" y="{Y+52}" font-family="{SANS}" font-weight="700" font-size="9.5" letter-spacing="1.3" fill="{BLUE}">WEB LINE · 2023–24</text>')
    o.append(f'<text x="{xb[0]-8}" y="{Y+52}" font-family="{SANS}" font-weight="700" font-size="9.5" letter-spacing="1.3" fill="{YELLOW}">BUILD LINE · 2026</text>')
    stations = [(x, n, d, BLUE) for x, (n, d) in zip(xa, EARLY)] + [(x, n, d, YELLOW) for x, (n, d) in zip(xb, LATE)]
    for i, (x, name, date, col) in enumerate(stations):
        last = i == len(stations) - 1
        o.append(f'<text transform="translate({x:.1f} {Y-16}) rotate(-38)" font-family="{SANS}" font-weight="700" font-size="11.5" letter-spacing=".6" fill="{INK}">{escape(name)}</text>')
        o.append(f'<text x="{x:.1f}" y="{Y+26}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{MUTED}">{date}</text>')
        if last:
            o.append(f'<circle class="pulse" style="--o:{x:.1f}px {Y}px" cx="{x:.1f}" cy="{Y}" r="7" fill="{YELLOW}"/>')
            o.append(f'<circle cx="{x:.1f}" cy="{Y}" r="8" fill="{YELLOW}" stroke="{HOUSING}" stroke-width="3"/>')
        elif i == 0:
            o.append(f'<circle cx="{x:.1f}" cy="{Y}" r="7.5" fill="{HOUSING}" stroke="{INK}" stroke-width="3"/>')
        else:
            o.append(f'<circle cx="{x:.1f}" cy="{Y}" r="5" fill="{HOUSING}" stroke="{col}" stroke-width="3"/>')
    o.append(f'<text x="{xb[-1]+8:.1f}" y="{Y+52}" text-anchor="end" font-family="{SANS}" font-weight="700" font-size="9.5" letter-spacing="1.3" fill="{YELLOW}">YOU ARE HERE</text>')
    o.append('</svg>\n')
    return "\n".join(o)

open(f"{sys.argv[1]}/routemap.svg", "w").write(build())

for suffix, label, muted, line in (("dark", YELLOW, MUTED, LINE), ("light", "#9a6700", "#656d76", "#d8dee4")):
    open(f"{sys.argv[1]}/routemap-header-{suffix}.svg", "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="44" viewBox="0 0 840 44" role="img" aria-label="Route map">
<text x="2" y="24" font-family="{SANS}" font-weight="700" font-size="11" letter-spacing="1.8" fill="{label}">ROUTE MAP</text>
<text x="838" y="24" text-anchor="end" font-family="{SANS}" font-weight="600" font-size="11" letter-spacing="1.8" fill="{muted}">THE STORY SO FAR</text>
<line x1="2" y1="36" x2="838" y2="36" stroke="{line}"/>
</svg>
''')

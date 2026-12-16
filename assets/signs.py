"""Wayfinding link signs and the end-of-line footer. Run: python3 signs.py OUTDIR"""
import sys

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
INK, MUTED, LINE, HOUSING, YELLOW = "#f2f1ec", "#6b6e75", "#26272b", "#0e0e10", "#ffc21a"
ARROW = "M-6 6 L6 -6 M-3 -6 H6 V3"  # up-right arrow, centred on 0,0

SIGNS = [("linkedin", "LINKEDIN", "CONNECTIONS"), ("website", "WEBSITE", "TSK78.GITHUB.IO"), ("repos", "ALL REPOS", "FULL TIMETABLE")]
W, H = 274, 64

for slug, label, sub in SIGNS:
    open(f"{sys.argv[1]}/sign-{slug}.svg", "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label.title()}">
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="8" fill="{HOUSING}" stroke="{LINE}"/>
<rect x="12" y="12" width="40" height="40" rx="4" fill="{YELLOW}"/>
<path transform="translate(32 32)" d="{ARROW}" fill="none" stroke="{HOUSING}" stroke-width="3.2" stroke-linecap="square"/>
<text x="66" y="31" font-family="{SANS}" font-weight="700" font-size="17" letter-spacing=".8" fill="{INK}">{label}</text>
<text x="66" y="47" font-family="{SANS}" font-weight="600" font-size="9.5" letter-spacing="1.3" fill="{MUTED}">{sub}</text>
</svg>
''')

open(f"{sys.argv[1]}/end-of-line.svg", "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="52" viewBox="0 0 840 52" role="img" aria-label="End of line. This README was written by a human. Allegedly.">
<rect x=".5" y=".5" width="839" height="51" rx="8" fill="{HOUSING}" stroke="{LINE}"/>
<rect x="14" y="14" width="24" height="24" rx="3" fill="{YELLOW}"/>
<rect x="20" y="24.5" width="12" height="3" fill="{HOUSING}"/>
<text x="52" y="31" font-family="{SANS}" font-weight="700" font-size="11" letter-spacing="1.8" fill="{YELLOW}">END OF LINE</text>
<text x="822" y="31" text-anchor="end" font-family="{SANS}" font-weight="600" font-size="11" letter-spacing="1.3" fill="{MUTED}">THIS README WAS WRITTEN BY A HUMAN. ALLEGEDLY.</text>
</svg>
''')

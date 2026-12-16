"""Platform-sign project cards for the GitHub profile. Run: python3 platforms.py OUTDIR"""
import sys
from html import escape

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
INK, DESC, MUTED, LINE, HOUSING, TILE, SEAM = "#f2f1ec", "#b4b6bb", "#6b6e75", "#26272b", "#0e0e10", "#1b1c1f", "#0a0a0b"
YELLOW, GREEN, BLUE = "#ffc21a", "#3ddc84", "#6cb6ff"

# slug, name, status, status colour, two description lines, tags
PROJECTS = [
    ("lyt", "Lyt", "IN SERVICE", GREEN,
     ("Screen edges glow in the album's colours.", "Lyrics play along, word by word."), "SWIFT · MACOS · MENU BAR"),
    ("keyglance", "Keyglance", "IN SERVICE", GREEN,
     ("A floating cheat sheet of your keyboard layout,", "for learning Colemak, Dvorak and co."), "SWIFT · RAYCAST"),
    ("mylifeos", "MyLifeOS", "DOWNLOAD", BLUE,
     ("Check-ins, habits, tasks, goals and a journal.", "Everything stays on your Mac."), "MACOS · LOCAL-FIRST"),
    ("telebot", "TELEBOT", "IN SERVICE", GREEN,
     ("Reads Telegram group chats for events, then", "sends you the deadlines and reminders."), "PYTHON · CLAUDE API · TELEGRAM"),
    ("fallsense", "Wi-Fi Fall Detection", "HACKATHON", YELLOW,
     ("Senses falls from Wi-Fi signals between", "an ESP32 and a grid of phones."), "ESP32 · ESP-IDF · PYTHON"),
    ("wilddex", "Mandai WildDex", "HACKATHON", YELLOW,
     ("Offline wildlife-spotting app: map, camera,", "quests and a journal."), "TYPESCRIPT · PWA · AWS × KIRO"),
]

W, H = 410, 172

def card(n, name, status, scol, desc, tags):
    t = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Platform {n}: {escape(name)}. {escape(' '.join(desc))}">
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{HOUSING}" stroke="{LINE}"/>
<rect x="20" y="20" width="40" height="52" rx="3" fill="{TILE}"/>
<text x="40" y="57" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="32" fill="{YELLOW}">{n}</text>
<rect x="20" y="45.5" width="40" height="1" fill="{SEAM}"/>
<text x="74" y="34" font-family="{SANS}" font-weight="600" font-size="10" letter-spacing="1.4" fill="{MUTED}">PLATFORM {n}</text>
<text x="74" y="64" font-family="{SANS}" font-weight="700" font-size="24" letter-spacing="-.3" fill="{INK}">{escape(name)}</text>
<circle cx="{W-20-len(status)*7.6-9}" cy="30.5" r="3" fill="{scol}"/>
<text x="{W-20}" y="34" text-anchor="end" textLength="{len(status)*7.6:.1f}" lengthAdjust="spacingAndGlyphs" font-family="{SANS}" font-weight="700" font-size="10" fill="{scol}">{status}</text>
<text font-family="{SANS}" font-size="13.5" fill="{DESC}"><tspan x="20" y="102">{escape(desc[0])}</tspan><tspan x="20" y="121">{escape(desc[1])}</tspan></text>
<line x1="20" y1="138" x2="{W-20}" y2="138" stroke="{LINE}"/>
<text x="20" y="157" font-family="{MONO}" font-size="10.5" letter-spacing=".6" fill="{MUTED}">{escape(tags)}</text>
<text x="{W-20}" y="157" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing=".6" fill="{YELLOW}">OPEN ›</text>
</svg>
''']
    return "".join(t)

for i, (slug, *rest) in enumerate(PROJECTS, 1):
    open(f"{sys.argv[1]}/platform-{slug}.svg", "w").write(card(i, *rest))

# section header, same width and scale as the board; light variant for GitHub's light theme
for suffix, label, muted, line in (("dark", YELLOW, MUTED, LINE), ("light", "#9a6700", "#656d76", "#d8dee4")):
    open(f"{sys.argv[1]}/platforms-header-{suffix}.svg", "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="44" viewBox="0 0 840 44" role="img" aria-label="Platforms">
<text x="2" y="24" font-family="{SANS}" font-weight="700" font-size="11" letter-spacing="1.8" fill="{label}">PLATFORMS</text>
<text x="838" y="24" text-anchor="end" font-family="{SANS}" font-weight="600" font-size="11" letter-spacing="1.8" fill="{muted}">CURRENT SERVICES</text>
<line x1="2" y1="36" x2="838" y2="36" stroke="{line}"/>
</svg>
''')

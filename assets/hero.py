import sys
from html import escape
THEMES = {
 "dark":  dict(bg="#0d1117", panel="#11161d", line="#232a33", text="#e6edf3", muted="#7d8590", faint="#4b535d", accent="#ff7a59"),
 "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d8dee4", text="#1f2328", muted="#656d76", faint="#9aa1a9", accent="#d9480f"),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
chat = [
 ("user",  "what do you do?"),
 ("suraj", "Build for the web. Break it. Rebuild it slightly less broken."),
 ("user",  "and the AI?"),
 ("suraj", "It writes the first draft. I write the next four."),
 ("user",  "how do I reach you?"),
 ("suraj", "LinkedIn. Or open an issue. I reply when the model's down."),
]
card = [("context window", "3 tabs"), ("temperature", "0.9"), ("trained on", "TypeScript · React · Node · Python · Java · C++")]

def build(t):
    W, H = 840, 470
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Suraj Kumar. Senior prompt engineer. Junior everything else.">
<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
  .msg {{ opacity: 0; animation: in .45s cubic-bezier(.2,.7,.2,1) forwards; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
  .caret {{ opacity: 0; animation: in .01s linear forwards, blink 1.05s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .msg, .caret {{ animation: none; opacity: 1; }} }}
</style>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{t['panel']}" stroke="{t['line']}"/>
<text x="40" y="44" class="mono" font-size="12" fill="{t['muted']}" letter-spacing=".04em">suraj-1.0-preview</text>
<text x="{W-40}" y="44" text-anchor="end" class="mono" font-size="12" fill="{t['muted']}" letter-spacing=".04em">SUTD · COMPUTER SCIENCE AND DESIGN</text>
<text x="38" y="108" class="sans" font-size="46" font-weight="700" fill="{t['text']}" letter-spacing="-.02em">Suraj Kumar</text>
<text x="40" y="142" class="sans" font-size="19" fill="{t['muted']}">Senior prompt engineer. <tspan fill="{t['text']}">Junior everything else.</tspan></text>
<line x1="40" y1="174" x2="{W-40}" y2="174" stroke="{t['line']}"/>
''']
    y, delay = 212, 0.5
    for i, (who, msg) in enumerate(chat):
        col = t['accent'] if who == "suraj" else t['faint']
        mcol = t['text'] if who == "suraj" else t['muted']
        out.append(f'<g class="msg" style="animation-delay:{delay:.2f}s"><text x="40" y="{y}" class="mono" font-size="14" fill="{col}">{who}</text>'
                   f'<text x="104" y="{y}" class="mono" font-size="14" fill="{mcol}">{escape(msg)}</text></g>\n')
        if who == "suraj" and i < len(chat)-1:
            y += 38; delay += 1.1
        else:
            y += 24; delay += 0.6
    last_w = len(chat[-1][1]) * 8.43
    out.append(f'<rect class="caret" style="animation-delay:{delay-0.6+0.3:.2f}s, {delay:.2f}s" x="{104+last_w+4:.0f}" y="{y-24-12}" width="8" height="15" fill="{t["accent"]}"/>\n')
    fy = H - 40
    out.append(f'<line x1="40" y1="{fy-30}" x2="{W-40}" y2="{fy-30}" stroke="{t["line"]}"/>\n')
    x = 40
    for k, v in card:
        out.append(f'<text x="{x}" y="{fy}" class="mono" font-size="12"><tspan fill="{t["faint"]}">{k}</tspan><tspan fill="{t["muted"]}" dx="8">{escape(v)}</tspan></text>\n')
        x += (len(k)+len(v)+1)*7.25 + 32
    out.append('</svg>\n')
    return "".join(out)

for name, t in THEMES.items():
    open(f"{sys.argv[1]}/hero-{name}.svg", "w").write(build(t))

#!/usr/bin/env python3
"""Generate the profile README artwork in assets/ (light + dark variants).

Edit the CONTENT section below, then run:  python3 tools/build_assets.py
Brand logos come from Simple Icons (CC0), stored in tools/icons.json.
"""
import json
import os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
ICONS = json.load(open(os.path.join(ROOT, "tools", "icons.json")))

# ----------------------------------------------------------------- CONTENT --
NAME = "Arnab Dutta"
TAGLINE = "Full-stack engineer · system design · agentic AI · SaaS, IoT & EdTech"
STATUS = "Building 4 platforms at ETIOT"
TYPING = [
    "designing multi-tenant SaaS platforms",
    "building human-in-the-loop AI",
    "streaming IoT telemetry in real time",
    "shipping Go, Python & TypeScript",
    "engineering alongside AI agents",
]
CHIPS = [("TypeScript", "a1"), ("Python", "a3"), ("Go", "a5"), ("System Design", "a2"), ("Agentic AI", "a4")]
CODE = [
    [("const ", "a2"), ("arnab", "title"), (" = {", "sub")],
    [("  langs", "a1"), (": [", "sub"), ('"TS"', "a3"), (", ", "sub"), ('"Py"', "a3"), (", ", "sub"), ('"Go"', "a3"), ("],", "sub")],
    [("  builds", "a1"), (": ", "sub"), ('"SaaS·IoT·EdTech"', "a3"), (",", "sub")],
    [("  designs", "a1"), (": ", "sub"), ('"systems"', "a3"), (",", "sub")],
    [("  pairsWith", "a1"), (": ", "sub"), ('"AI agents"', "a3"), (",", "sub")],
    [("  ships", "a1"), (": ", "sub"), ("true", "a4")],
    [("};", "sub")],
]

STATS = [
    ("257K+", "lines of code", "across 4 ETIOT codebases", "a1"),
    ("4", "full-stack platforms", "SaaS · IoT · EdTech · Data", "a2"),
    ("3", "core languages", "TypeScript · Python · Go", "a3"),
    ("35+", "technologies", "frontend to infrastructure", "a4"),
]
LANGS = [("TypeScript", 44.2, "#3178C6"), ("Python", 36.7, "#F2C230"), ("Go", 12.8, "#00ADD8"), ("Other", 6.3, None)]

SERVICES = [
    ("web", "Product Engineering", "a1",
     ["Next.js & React 19 web apps", "Expo / React Native mobile apps", "Offline-first kiosk PWAs"]),
    ("systems", "System Design & APIs", "a2",
     ["Modular monoliths, ports & adapters", "Multi-tenant RBAC, SSO & audit", "Go, FastAPI & Node.js services"]),
    ("data", "AI, Data & Real-time", "a3",
     ["Human-in-the-loop AI governance", "IoT telemetry: MQTT & WebSockets", "Data reconciliation pipelines"]),
]

PROJECTS = [
    ("visitor", "VMS · Visitor Management SaaS", "a1",
     "Multi-tenant platform for the visitor, contractor & vendor lifecycle across multi-site enterprises.",
     ["FastAPI modular monolith with 15 domain modules",
      "Next.js site, React operator console & offline kiosk PWA",
      "AI advisory (OCR, face match, anomaly scan) with human review"],
     ["fastapi", "react", "celery", "postgresql", "redis", "kubernetes", "terraform"]),
    ("pulse", "Asset Pulse · Hospital IoT Tracking", "a4",
     "Real-time location & health monitoring of hospital equipment using BLE tags and gateways.",
     ["MQTT-over-TLS ingestion into location & health engines",
      "Live operational dashboards over secure WebSockets",
      "PostgreSQL + TimescaleDB time-series storage via Prisma"],
     ["nodedotjs", "typescript", "mqtt", "prisma", "timescale", "react", "vite"]),
    ("edu", "Vidyaet · EdTech ERP, Web & Mobile", "a3",
     "School & college ERP covering academics, attendance, finance, communications and insights.",
     ["Go API (chi + pgx) organised into 12 domain modules",
      "Next.js role-based portals and an Expo mobile app",
      "CI/CD with GitHub Actions, nginx and systemd deploys"],
     ["go", "nextdotjs", "expo", "postgresql", "tailwindcss", "githubactions"]),
    ("recon", "Recon360 · Data Reconciliation", "a2",
     "Automated matching of large datasets with scheduling, force-match, carry-forward and rollback.",
     ["Async FastAPI service with Celery & APScheduler jobs",
      "pandas matching over SFTP and Azure Blob data sources",
      "TOTP 2FA, RBAC, audit logs and encrypted release builds"],
     ["fastapi", "python", "pandas", "celery", "sqlalchemy", "postgresql"]),
]

STACK = [
    ("Languages", ["typescript", "python", "go", "javascript"]),
    ("Frontend & mobile", ["react", "nextdotjs", "expo", "tailwindcss", "vite", "radixui", "reactquery"]),
    ("Backend", ["fastapi", "nodedotjs", "express", "prisma", "pydantic", "sqlalchemy", "celery"]),
    ("Data & messaging", ["postgresql", "timescale", "redis", "mqtt", "pandas", "minio"]),
    ("DevOps & infra", ["docker", "kubernetes", "terraform", "githubactions", "nginx", "opentelemetry", "turborepo"]),
    ("Quality & AI tools", ["vitest", "pytest", "storybook", "claude"]),
]
LABEL_OVERRIDE = {"claude": "Claude Code", "nodedotjs": "Node.js", "reactquery": "TanStack Query"}

# ------------------------------------------------------------------ THEMES --
THEMES = {
    "dark": dict(name="dark", bg1="#0d1117", bg2="#131a2a", panel="#161b22", panel2="#1c2230", grid="#ffffff", gridop=0.045,
                 title="#f0f6fc", text="#c9d1d9", sub="#8b949e", border="#30363d",
                 a1="#58a6ff", a2="#bc8cff", a3="#3fb950", a4="#ff7b72", a5="#39c5cf",
                 chip="#ffffff", chipop=0.06, track="#21262d"),
    "light": dict(name="light", bg1="#ffffff", bg2="#f4f7fc", panel="#ffffff", panel2="#f6f8fa", grid="#0d1117", gridop=0.05,
                  title="#1f2328", text="#31373d", sub="#59636e", border="#d0d7de",
                  a1="#0969da", a2="#8250df", a3="#1a7f37", a4="#cf222e", a5="#0a7ea4",
                  chip="#ffffff", chipop=1, track="#eaeef2"),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

LINE_ICONS = {
    "web": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="M2 9h20"/><path d="M9 13.5l-2 1.75L9 17M15 13.5l2 1.75L15 17"/>',
    "systems": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/>'
               '<rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    "data": '<path d="M12 2l2.4 5.6L20 10l-5.6 2.4L12 18l-2.4-5.6L4 10l5.6-2.4z"/><path d="M19 17l.9 2.1L22 20l-2.1.9L19 23l-.9-2.1L16 20l2.1-.9z"/>',
    "visitor": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="9" cy="11" r="2.2"/><path d="M5.6 16.2c.7-1.5 1.9-2.2 3.4-2.2s2.7.7 3.4 2.2"/><path d="M14.5 10h4M14.5 13.5h3"/>',
    "pulse": '<path d="M2 12h4.5l2.2-5.5 4.6 11 2.2-5.5H22"/>',
    "edu": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.6 2.7 3 6 3s6-1.4 6-3v-5"/><path d="M22 9v5"/>',
    "recon": '<path d="M4 8h14l-3.5-3.5"/><path d="M20 16H6l3.5 3.5"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
}

E = lambda s: escape(s, {'"': "&quot;"})


def lum(hexv):
    r, g, b = (int(hexv[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def brand(slug, t):
    """Brand colour, lifted when it would vanish on the current background."""
    h = ICONS[slug]["hex"]
    L = lum(h)
    if t["name"] == "dark" and L < 0.06:
        return "#e6edf3"
    if t["name"] == "light" and L > 0.55:
        return {"F7DF1E": "#c9b200", "00FF74": "#14a85a", "FDB515": "#d99a00"}.get(h, "#57606a")
    return "#" + h


def icon(slug, t, x, y, size):
    s = size / 24
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})"><path d="{ICONS[slug]["path"]}" fill="{brand(slug, t)}"/></g>'


def label(slug):
    return LABEL_OVERRIDE.get(slug, ICONS[slug]["title"])


def svg_open(w, h, title=None, desc=None):
    if title is None:
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">\n'
    d = f'<desc id="d">{E(desc)}</desc>' if desc else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="t{" d" if desc else ""}">\n<title id="t">{E(title)}</title>{d}\n')


def defs(t, w, h):
    return f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["a1"]}"/><stop offset=".55" stop-color="{t["a2"]}"/><stop offset="1" stop-color="{t["a4"]}"/></linearGradient>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{t["grid"]}" stroke-opacity="{t["gridop"]}"/></pattern>
  <radialGradient id="fadeR" cx=".8" cy=".3" r=".75"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <mask id="gridMask"><rect width="{w}" height="{h}" fill="url(#fadeR)"/></mask>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="10"/></filter>
  <clipPath id="frame"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18"/></clipPath>
</defs>
'''


def frame(t, w, h, blobs=True):
    s = f'''<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gridMask)"/>
'''
    if blobs:
        s += f'''  <g filter="url(#blur)" opacity="{0.55 if t["name"] == "dark" else 0.35}">
    <g class="drift1"><circle cx="{w * 0.78:.0f}" cy="{h * 0.15:.0f}" r="{min(h * 0.42, 190):.0f}" fill="{t["a2"]}"/></g>
    <g class="drift2"><circle cx="{w * 0.55:.0f}" cy="{h:.0f}" r="{min(h * 0.38, 170):.0f}" fill="{t["a1"]}"/></g>
    <g class="drift3"><circle cx="{w * 0.98:.0f}" cy="{h * 0.9:.0f}" r="{min(h * 0.3, 140):.0f}" fill="{t["a4"]}" opacity=".6"/></g>
  </g>
'''
    s += f'''  <rect width="{w}" height="3" fill="url(#accent)"/>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{t["border"]}"/>
'''
    return s


CSS = '''<style>
  .drift1 { animation: d1 18s ease-in-out infinite alternate; }
  .drift2 { animation: d2 22s ease-in-out infinite alternate; }
  .drift3 { animation: d3 26s ease-in-out infinite alternate; }
  .float  { animation: fl 6s ease-in-out infinite; }
  .blink  { animation: bl 1s steps(1) infinite; }
  .pulse  { animation: pu 2s ease-out infinite; transform-box: fill-box; transform-origin: center; }
  .flow   { stroke-dasharray: 4 7; animation: flow 1.2s linear infinite; }
  .shimmer { animation: sh 2.4s ease-in-out infinite; }
  @keyframes d1 { to { transform: translate(-140px, 40px); } }
  @keyframes d2 { to { transform: translate(160px, -50px); } }
  @keyframes d3 { to { transform: translate(-90px, -60px); } }
  @keyframes fl { 50% { transform: translateY(-8px); } }
  @keyframes bl { 50% { opacity: 0; } }
  @keyframes pu { 0% { transform: scale(1); opacity: .7; } 100% { transform: scale(3.2); opacity: 0; } }
  @keyframes flow { to { stroke-dashoffset: -22; } }
  @keyframes sh { from { transform: translateX(-110px); } to { transform: translateX(250px); } }
  .static { display: none; }
  @media (prefers-reduced-motion: reduce) {
    .drift1, .drift2, .drift3, .float, .blink, .pulse, .flow, .shimmer { animation: none !important; }
    .typing { display: none; } .static { display: inline; }
  }
</style>
'''


def pill(t, x, y, text, color, h=30, size=13, dot=True, fill_op=None, fill=None):
    w = (30 if dot else 24) + len(text) * size * 0.56
    fo = t["chipop"] if fill_op is None else fill_op
    d = f'<circle cx="15" cy="{h / 2}" r="4" fill="{color}"/>' if dot else ""
    tx = 27 if dot else 12
    return (f'<g transform="translate({x:.1f} {y:.1f})"><rect width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{fill or t["chip"]}" '
            f'fill-opacity="{fo}" stroke="{t["border"]}"/>{d}<text x="{tx}" y="{h / 2 + size * 0.36:.1f}" font-family="{SANS}" '
            f'font-size="{size}" font-weight="500" fill="{t["text"]}">{E(text)}</text></g>'), w


# ------------------------------------------------------------------- HERO ---
def typing_block(t, x, y, size=24):
    """SMIL typewriter: types, holds, deletes and cycles through TYPING."""
    cw = size * 0.6
    type_s, del_s, hold, gap = 0.06, 0.028, 1.8, 0.35
    spans, total = [], 0.0
    for p in TYPING:
        d = len(p) * type_s + hold + len(p) * del_s + gap
        spans.append((total, d))
        total += d
    out = [f'<g class="typing" font-family="{MONO}" font-size="{size}">']
    for i, p in enumerate(TYPING):
        n = len(p)
        start, dur = spans[i]
        times, widths = [0.0], [0]
        for k in range(1, n + 1):
            times.append(start + k * type_s); widths.append(k)
        t1 = start + n * type_s + hold
        for k in range(n - 1, -1, -1):
            t1 += del_s; times.append(t1); widths.append(k)
        if times[-1] < total:
            times.append(total); widths.append(0)
        kt = ";".join(f"{min(tt / total, 1):.5f}" for tt in times)
        vw = ";".join(f"{wv * cw:.1f}" for wv in widths)
        vx = ";".join(f"{x + wv * cw:.1f}" for wv in widths)
        if start > 0:
            vis_kt, vis_v = f"0;{start / total:.5f};{min((start + dur) / total, 1):.5f};1", "0;1;0;0"
        else:
            vis_kt, vis_v = f"0;{dur / total:.5f};1", "1;0;0"
        out.append(f'''  <clipPath id="tc{i}"><rect x="{x}" y="{y - size}" height="{size * 1.5}" width="0">
    <animate attributeName="width" dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{vw}"/></rect></clipPath>
  <text x="{x}" y="{y}" textLength="{n * cw:.1f}" lengthAdjust="spacing" fill="url(#accent)" clip-path="url(#tc{i})" xml:space="preserve">{E(p)}</text>
  <rect y="{y - size * 0.82:.1f}" width="{size * 0.5:.0f}" height="{size * 1.02:.1f}" rx="2" fill="{t["a1"]}" opacity="0" x="{x}">
    <animate attributeName="x" dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{vx}"/>
    <animate attributeName="opacity" dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{vis_kt}" values="{vis_v}"/>
  </rect>''')
    out.append("</g>")
    out.append(f'<text class="static" x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="url(#accent)">{E(TYPING[0])}</text>')
    return "\n".join(out)


def hero(t):
    w, h = 1200, 380
    s = svg_open(w, h, f"Hi, I'm {NAME}", f"{TAGLINE}. Currently: " + "; ".join(TYPING) + ".")
    s += defs(t, w, h) + CSS + frame(t, w, h)
    sw = 40 + len(STATUS) * 7.4
    s += f'''<g transform="translate(64 54)">
  <rect width="{sw:.0f}" height="32" rx="16" fill="{t["chip"]}" fill-opacity="{t["chipop"]}" stroke="{t["border"]}"/>
  <circle class="pulse" cx="18" cy="16" r="4.5" fill="{t["a3"]}"/><circle cx="18" cy="16" r="4.5" fill="{t["a3"]}"/>
  <text x="32" y="21" font-family="{SANS}" font-size="13.5" font-weight="500" fill="{t["text"]}">{E(STATUS)}</text>
</g>
<text x="62" y="154" font-family="{SANS}" font-size="64" font-weight="800" letter-spacing="-2" fill="{t["title"]}">Hi, I’m <tspan fill="url(#accent)">{E(NAME)}</tspan><tspan font-weight="400"> 👋</tspan></text>
<text x="64" y="206" font-family="{MONO}" font-size="24" fill="{t["sub"]}">›</text>
{typing_block(t, 92, 206)}
<text x="64" y="254" font-family="{SANS}" font-size="19" fill="{t["sub"]}">{E(TAGLINE)}</text>
'''
    x = 64
    for text, acc in CHIPS:
        p, pw = pill(t, x, 286, text, t[acc], h=34, size=14)
        s += p + "\n"
        x += pw + 10
    lines = ""
    for i, parts in enumerate(CODE):
        spans = "".join(f'<tspan fill="{t[c]}">{E(txt)}</tspan>' for txt, c in parts)
        lines += f'<text x="20" y="{76 + i * 24}" xml:space="preserve">{spans}</text>\n'
    last_y = 76 + (len(CODE) - 1) * 24
    s += f'''<g transform="translate(842 64)"><g class="float">
  <rect x="6" y="14" width="296" height="250" rx="14" fill="#000" opacity=".22" filter="url(#soft)"/>
  <rect width="296" height="252" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>
  <circle cx="22" cy="21" r="5.5" fill="#ff5f57"/><circle cx="41" cy="21" r="5.5" fill="#febc2e"/><circle cx="60" cy="21" r="5.5" fill="#28c840"/>
  <text x="148" y="25.5" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["sub"]}">arnab.ts</text>
  <line x1="0" y1="42" x2="296" y2="42" stroke="{t["border"]}"/>
  <g font-family="{MONO}" font-size="13.5">
{lines}  </g>
  <rect class="blink" x="42" y="{last_y - 13}" width="8" height="16" fill="{t["a1"]}"/>
</g></g>
</svg>
'''
    return s


# ------------------------------------------------------------------ STATS ---
def stats(t):
    w, h = 1200, 236
    s = svg_open(w, h, "At a glance", "; ".join(f"{v} {l} ({d})" for v, l, d, _ in STATS)
                 + ". Language mix: " + ", ".join(f"{n} {p}%" for n, p, _ in LANGS) + ".")
    s += defs(t, w, h) + CSS + frame(t, w, h, blobs=False)
    cw = (w - 80 - 3 * 16) / 4
    for i, (val, lab, desc, acc) in enumerate(STATS):
        x = 40 + i * (cw + 16)
        c = t[acc]
        s += f'''<g class="rise" style="animation-delay:{i * .12:.2f}s"><g transform="translate({x:.1f} 30)">
  <rect width="{cw:.1f}" height="104" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>
  <rect x="0" y="22" width="3" height="60" rx="1.5" fill="{c}"/>
  <text x="24" y="54" font-family="{SANS}" font-size="34" font-weight="800" letter-spacing="-1" fill="{c}">{E(val)}</text>
  <text x="24" y="76" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["title"]}">{E(lab)}</text>
  <text x="24" y="94" font-family="{SANS}" font-size="12.5" fill="{t["sub"]}">{E(desc)}</text>
</g></g>
'''
    # language bar
    bx, by, bw = 40, 166, w - 80
    s += f'<text x="{bx}" y="{by - 10}" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{t["sub"]}">LANGUAGE MIX · LINES OF CODE</text>\n'
    s += f'<clipPath id="lbar"><rect x="{bx}" y="{by}" width="{bw}" height="12" rx="6"/></clipPath><g clip-path="url(#lbar)"><g class="grow">'
    x = bx
    cols = []
    for name, pct, slug in LANGS:
        col = slug or t["sub"]
        cols.append(col)
        seg = bw * pct / 100
        s += f'<rect x="{x:.1f}" y="{by}" width="{seg + 1:.1f}" height="12" fill="{col}"/>'
        x += seg
    s += "</g></g>\n"
    lx = bx
    for (name, pct, slug), col in zip(LANGS, cols):
        txt = f"{name} {pct:.1f}%"
        s += (f'<circle cx="{lx + 5}" cy="{by + 34}" r="5" fill="{col}"/><text x="{lx + 16}" y="{by + 38.5}" font-family="{SANS}" '
              f'font-size="13" fill="{t["text"]}"><tspan font-weight="600">{E(name)}</tspan> <tspan fill="{t["sub"]}">{pct:.1f}%</tspan></text>')
        lx += 40 + len(txt) * 7.6
    return s + "\n</svg>\n"


# --------------------------------------------------------------- SERVICES ---
def services(t):
    w, h = 1200, 290
    s = svg_open(w, h, "What I do", " ".join(f"{ti}: {', '.join(it)}." for _, ti, _, it in SERVICES))
    s += CSS + "<defs>\n"
    for key, _, acc, _ in SERVICES:
        s += (f'<linearGradient id="g{key}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t[acc]}" stop-opacity=".13"/>'
              f'<stop offset=".6" stop-color="{t[acc]}" stop-opacity="0"/></linearGradient>\n')
    s += "</defs>\n"
    cw, gap = 384, 22
    for i, (key, title, acc, items) in enumerate(SERVICES):
        x, c = 1 + i * (cw + gap), t[acc]
        rows = "".join(
            f'<g transform="translate(30 {166 + j * 32})"><circle cx="7" cy="-5" r="9" fill="{c}" fill-opacity=".14"/>'
            f'<path d="M3.5 -5l2.5 2.5 5-5" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="26" y="0" font-family="{SANS}" font-size="15.5" fill="{t["text"]}">{E(it)}</text></g>'
            for j, it in enumerate(items))
        s += f'''<g class="rise" style="animation-delay:{i * .15:.2f}s"><g transform="translate({x} 1)">
  <rect width="{cw}" height="{h - 2}" rx="16" fill="{t["panel"]}" stroke="{t["border"]}"/>
  <rect width="{cw}" height="{h - 2}" rx="16" fill="url(#g{key})"/>
  <rect x="30" y="0" width="56" height="3" rx="1.5" fill="{c}"/>
  <g transform="translate(30 32)"><rect width="52" height="52" rx="13" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-opacity=".35"/>
    <g transform="translate(14 14)" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{LINE_ICONS[key]}</g></g>
  <text x="30" y="122" font-family="{SANS}" font-size="22" font-weight="700" fill="{t["title"]}">{E(title)}</text>
  <text x="{cw - 30}" y="64" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["sub"]}">0{i + 1}</text>
  {rows}
</g></g>
'''
    return s + "</svg>\n"


# --------------------------------------------------------------- PROJECTS ---
PROJECT_COMMITS = {"edu": 70, "recon": 28, "visitor": 10, "pulse": 7}  # commits per repo, from git history


def projects(t):
    ordered = sorted(PROJECTS, key=lambda p: -PROJECT_COMMITS[p[0]])
    cw, ch, gap = 588, 318, 22
    w, h = 1200, 2 * ch + gap + 2
    s = svg_open(w, h, "Featured EtiotDev projects, built at ETIOT",
                 " ".join(f"#{n + 1} {ti} ({PROJECT_COMMITS[k]} commits): {d} Highlights: {'; '.join(hl)}. "
                          f"Built with {', '.join(label(x) for x in tech)}."
                          for n, (k, ti, _, d, hl, tech) in enumerate(sorted(PROJECTS, key=lambda p: -PROJECT_COMMITS[p[0]]))))
    s += CSS + "<defs>\n"
    for key, _, acc, *_ in PROJECTS:
        s += (f'<radialGradient id="p{key}" cx="0" cy="0" r="1"><stop offset="0" stop-color="{t[acc]}" stop-opacity=".16"/>'
              f'<stop offset=".7" stop-color="{t[acc]}" stop-opacity="0"/></radialGradient>\n')
    s += "</defs>\n"
    for i, (key, title, acc, desc, hl, tech) in enumerate(ordered):
        x = 1 + (i % 2) * (cw + gap)
        y = 1 + (i // 2) * (ch + gap)
        c = t[acc]
        # wrap description to two lines
        words, l1, l2 = desc.split(), "", ""
        for wd in words:
            if len(l1) + len(wd) < 72 and not l2:
                l1 += ("" if not l1 else " ") + wd
            else:
                l2 += ("" if not l2 else " ") + wd
        bullets = "".join(
            f'<g transform="translate(28 {152 + j * 28})"><rect x="0" y="-9" width="6" height="6" rx="1.5" fill="{c}" transform="rotate(45 3 -6)"/>'
            f'<text x="18" y="-2" font-family="{SANS}" font-size="14.5" fill="{t["text"]}">{E(b)}</text></g>' for j, b in enumerate(hl))
        tiles = ""
        for k, slug in enumerate(tech):
            tx = 28 + k * 44
            tiles += (f'<g transform="translate({tx} 256)"><rect width="36" height="36" rx="10" fill="{t["panel2"]}" stroke="{t["border"]}"/>'
                      f'{icon(slug, t, 8, 8, 20)}</g>')
        s += f'''<g class="rise" style="animation-delay:{i * .12:.2f}s"><g transform="translate({x} {y})">
  <rect width="{cw}" height="{ch}" rx="16" fill="{t["panel"]}" stroke="{t["border"]}"/>
  <rect width="{cw}" height="{ch}" rx="16" fill="url(#p{key})"/>
  <g transform="translate(28 28)"><rect width="46" height="46" rx="12" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-opacity=".35"/>
    <g transform="translate(11 11)" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{LINE_ICONS[key]}</g></g>
  <text x="88" y="50" font-family="{SANS}" font-size="20" font-weight="700" fill="{t["title"]}">{E(title)}</text>
  <text x="88" y="70" font-family="{MONO}" font-size="12" fill="{c}">#{i + 1} · {PROJECT_COMMITS[key]} commits · EtiotDev</text>
  <g transform="translate({cw - 50} 34)" fill="none" stroke="{t["sub"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><g transform="scale(.8)">{LINE_ICONS["lock"]}</g></g>
  <text x="28" y="104" font-family="{SANS}" font-size="14" fill="{t["sub"]}">{E(l1)}</text>
  <text x="28" y="122" font-family="{SANS}" font-size="14" fill="{t["sub"]}">{E(l2)}</text>
  {bullets}
  <line x1="28" y1="240" x2="{cw - 28}" y2="240" stroke="{t["border"]}"/>
  {tiles}
</g></g>
'''
    return s + "</svg>\n"


# ----------------------------------------------------------- ARCHITECTURE ---
def architecture(t):
    w, h = 1200, 560
    s = svg_open(w, h, "How I design systems",
                 "Clients (Next.js web, React console, offline kiosk PWA, Expo mobile, IoT gateways) connect over REST, "
                 "WebSockets and MQTT to an API edge with OIDC/SAML/JWT auth. A modular-monolith domain core with ports and "
                 "adapters handles tenancy, RBAC, audit, idempotency and workflows, alongside an AI advisory module with human "
                 "review and async Celery workers. Data lives in PostgreSQL/TimescaleDB, Redis and object storage, with "
                 "OpenTelemetry observability.")
    s += defs(t, w, h) + CSS + frame(t, w, h, blobs=False)
    s += f'''<text x="40" y="58" font-family="{SANS}" font-size="24" font-weight="700" fill="{t["title"]}">How I design systems</text>
<text x="40" y="84" font-family="{SANS}" font-size="15" fill="{t["sub"]}">The architecture pattern behind my platforms: clear boundaries, real-time by default, AI kept accountable</text>
'''
    X0, AW = 200, 960

    def band_label(y, hh, text, sub):
        return (f'<text x="40" y="{y + hh / 2 - 2}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.2" fill="{t["text"]}">{text}</text>'
                f'<text x="40" y="{y + hh / 2 + 15}" font-family="{SANS}" font-size="12" fill="{t["sub"]}">{E(sub)}</text>')

    def node(x, y, nw, nh, title, sub, c, slug=None, strong=False):
        ic = ""
        tx = 16
        if slug:
            ic = icon(slug, t, x + 14, y + nh / 2 - 10, 20)
            tx = 44
        fill_op = ".10" if strong else ".0"
        return (f'<rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="12" fill="{t["panel"]}" stroke="{c}" stroke-opacity=".55"/>'
                f'<rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="12" fill="{c}" fill-opacity="{fill_op}"/>{ic}'
                f'<text x="{x + tx}" y="{y + nh / 2 - 3}" font-family="{SANS}" font-size="14" font-weight="650" fill="{t["title"]}">{E(title)}</text>'
                f'<text x="{x + tx}" y="{y + nh / 2 + 14}" font-family="{SANS}" font-size="12" fill="{t["sub"]}">{E(sub)}</text>')

    def flow(x1, y1, x2, y2, c):
        return f'<path class="flow" d="M{x1} {y1} C{x1} {(y1 + y2) / 2} {x2} {(y1 + y2) / 2} {x2} {y2}" fill="none" stroke="{c}" stroke-width="1.6" stroke-opacity=".8"/>'

    # bands
    B1, B2, B3, B4 = 118, 222, 312, 470
    H1, H2, H3, H4 = 58, 52, 122, 56
    for y, hh in [(B1, H1), (B2, H2), (B3, H3), (B4, H4)]:
        s += f'<rect x="{X0 - 12}" y="{y - 10}" width="{AW + 24}" height="{hh + 20}" rx="14" fill="{t["panel2"]}" fill-opacity=".55" stroke="{t["border"]}" stroke-dasharray="3 5"/>'
    s += band_label(B1, H1, "CLIENTS", "web · mobile · edge")
    s += band_label(B2, H2, "EDGE", "transport & identity")
    s += band_label(B3, H3, "CORE", "business logic")
    s += band_label(B4, H4, "DATA", "state & signals")

    clients = [("Web app", "Next.js · SSR", "nextdotjs"), ("Operator console", "React · Vite", "react"),
               ("Kiosk PWA", "offline-first", "vite"), ("Mobile", "Expo · React Native", "expo"),
               ("IoT gateways", "BLE tags", "mqtt")]
    cw = (AW - 4 * 16) / 5
    cx = [X0 + i * (cw + 16) for i in range(5)]
    edge = [("REST API", "/api/v1 · OpenAPI", None, t["a1"]), ("Realtime", "WebSocket fan-out", None, t["a1"]),
            ("MQTT over TLS", "device ingestion", None, t["a4"]), ("Identity", "OIDC · SAML · JWT", None, t["a2"])]
    ew = (AW - 3 * 16) / 4
    ex = [X0 + i * (ew + 16) for i in range(4)]
    data = [("PostgreSQL", "+ TimescaleDB", "postgresql"), ("Redis", "cache · pub/sub", "redis"),
            ("Object storage", "MinIO · Azure Blob", "minio"), ("Observability", "OpenTelemetry", "opentelemetry")]
    dx = ex

    # connectors (drawn first, under nodes)
    core_w = 500
    ai_x, wk_x = X0 + core_w + 16, X0 + core_w + 16 + (AW - core_w - 32) / 2 + 16
    side_w = (AW - core_w - 32) / 2
    for i in range(5):
        s += flow(cx[i] + cw / 2, B1 + H1, cx[i] + cw / 2, B2, t["a1"])
    for b in range(4):
        s += flow(ex[b] + ew / 2, B2 + H2, ex[b] + ew / 2, B3, t["a2"])
        s += flow(dx[b] + ew / 2, B3 + H3, dx[b] + ew / 2, B4, t["a3"])
    s += f'<path class="flow" d="M{X0 + core_w} {B3 + 40} H{ai_x}" stroke="{t["a4"]}" stroke-width="1.6" fill="none"/>'
    s += f'<path class="flow" d="M{ai_x + side_w} {B3 + 40} H{wk_x}" stroke="{t["a3"]}" stroke-width="1.6" fill="none"/>'

    for i, (ti, su, sl) in enumerate(clients):
        s += node(cx[i], B1, cw, H1, ti, su, t["a1"], sl)
    for i, (ti, su, sl, c) in enumerate(edge):
        s += node(ex[i], B2, ew, H2, ti, su, c, sl)
    for i, (ti, su, sl) in enumerate(data):
        s += node(dx[i], B4, ew, H4, ti, su, t["a3"], sl)

    # core main node
    c = t["a2"]
    s += (f'<rect x="{X0}" y="{B3}" width="{core_w}" height="{H3}" rx="14" fill="{t["panel"]}" stroke="{c}" stroke-opacity=".7"/>'
          f'<rect x="{X0}" y="{B3}" width="{core_w}" height="{H3}" rx="14" fill="{c}" fill-opacity=".09"/>'
          f'{icon("fastapi", t, X0 + 16, B3 + 16, 20)}{icon("go", t, X0 + 42, B3 + 16, 20)}{icon("nodedotjs", t, X0 + 68, B3 + 16, 20)}'
          f'<text x="{X0 + 100}" y="{B3 + 32}" font-family="{SANS}" font-size="15.5" font-weight="700" fill="{t["title"]}">Domain core · modular monolith</text>'
          f'<text x="{X0 + 16}" y="{B3 + 56}" font-family="{SANS}" font-size="12.5" fill="{t["sub"]}">Ports &amp; adapters · enforced module boundaries · one deployable, many domains</text>')
    mx = X0 + 16
    for k, m in enumerate(["Multi-tenancy", "RBAC", "Audit log", "Idempotency", "Workflows", "Feature flags"]):
        p, pw = pill(t, mx, B3 + 74, m, [t["a1"], t["a2"], t["a3"], t["a4"], t["a5"], t["a2"]][k], h=28, size=12, fill_op=1, fill=t["panel"])
        if mx + pw > X0 + core_w - 10:
            break
        s += p
        mx += pw + 8
    # AI + workers
    for nx, title, sub, lines, col, slug in [
        (ai_x, "AI advisory", "human-in-the-loop", ["OCR · face match", "anomaly scan · chat", "review queue + audit"], t["a4"], "claude"),
        (wk_x, "Async workers", "Celery + Beat", ["notifications", "SLA timers · reports", "external syncs"], t["a3"], "celery")]:
        s += (f'<rect x="{nx}" y="{B3}" width="{side_w}" height="{H3}" rx="14" fill="{t["panel"]}" stroke="{col}" stroke-opacity=".6"/>'
              f'<rect x="{nx}" y="{B3}" width="{side_w}" height="{H3}" rx="14" fill="{col}" fill-opacity=".08"/>'
              f'{icon(slug, t, nx + 14, B3 + 16, 20)}'
              f'<text x="{nx + 42}" y="{B3 + 31}" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{t["title"]}">{E(title)}</text>'
              f'<text x="{nx + 14}" y="{B3 + 56}" font-family="{MONO}" font-size="11.5" fill="{col}">{E(sub)}</text>')
        for j, ln in enumerate(lines):
            s += f'<text x="{nx + 14}" y="{B3 + 78 + j * 17}" font-family="{SANS}" font-size="12" fill="{t["sub"]}">{E(ln)}</text>'
    return s + "\n</svg>\n"


# ------------------------------------------------------------------ STACK ---
def stack(t):
    row_h, top = 62, 24
    w, h = 1200, top * 2 + len(STACK) * row_h - 8
    s = svg_open(w, h, "Tech stack", " ".join(f"{cat}: {', '.join(label(x) for x in items)}." for cat, items in STACK))
    s += defs(t, w, h) + CSS + frame(t, w, h, blobs=False)
    k = 0
    for r, (cat, items) in enumerate(STACK):
        y = top + r * row_h
        if r:
            s += f'<line x1="32" y1="{y - 8}" x2="{w - 32}" y2="{y - 8}" stroke="{t["border"]}" stroke-opacity=".7"/>'
        s += f'<text x="36" y="{y + 28}" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing=".8" fill="{t["sub"]}">{E(cat.upper())}</text>'
        x = 232
        for slug in items:
            lab = label(slug)
            pw = 50 + len(lab) * 7.7
            s += (f'<g class="rise" style="animation-delay:{k * .03:.2f}s"><g transform="translate({x:.1f} {y + 2})">'
                  f'<rect width="{pw:.0f}" height="42" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>'
                  f'{icon(slug, t, 13, 11, 20)}'
                  f'<text x="42" y="26" font-family="{SANS}" font-size="14" font-weight="600" fill="{t["text"]}">{E(lab)}</text></g></g>')
            x += pw + 10
            k += 1
        assert x < w - 20, (cat, x)
    return s + "\n</svg>\n"


# ----------------------------------------------------------------- FOOTER ---
def footer(t):
    w, h = 1200, 70
    s = svg_open(w, h)
    s += f'''<defs><linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["a1"]}"/><stop offset=".55" stop-color="{t["a2"]}"/><stop offset="1" stop-color="{t["a4"]}"/></linearGradient></defs>
<style>
  .w1 {{ animation: wv 9s linear infinite; }} .w2 {{ animation: wv 14s linear infinite reverse; }}
  @keyframes wv {{ to {{ transform: translateX(-600px); }} }}
  @media (prefers-reduced-motion: reduce) {{ .w1, .w2 {{ animation: none; }} }}
</style>
'''

    def wave(amp, base):
        d = f"M0 {base}"
        for k in range(6):
            x0 = k * 300
            d += f" C{x0 + 75} {base - amp} {x0 + 225} {base + amp} {x0 + 300} {base}"
        return d + f" V{h} H0 Z"
    s += f'''<g class="w2" opacity=".25"><path d="{wave(18, 28)}" fill="url(#accent)"/></g>
<g class="w1" opacity=".45"><path d="{wave(14, 40)}" fill="url(#accent)"/></g>
</svg>
'''
    return s


PARTS = [("hero", hero), ("stats", stats), ("services", services), ("projects", projects),
         ("architecture", architecture), ("stack", stack), ("footer", footer)]


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, t in THEMES.items():
        for part, fn in PARTS:
            with open(os.path.join(OUT, f"{part}-{name}.svg"), "w") as fh:
                fh.write(fn(t))
    print("wrote", ", ".join(p for p, _ in PARTS), "x", len(THEMES), "themes")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Genera los SVG del README de perfil de GitHub (sebachoh).

Cada pieza sale en 4 variantes: escritorio/móvil x oscuro/claro.
Uso:  python3 build.py   ->  escribe en ./assets/
Para cambiar textos, edita el bloque CONTENT de abajo y vuelve a ejecutar.
"""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
ICONS = os.path.join(HERE, "icons")
os.makedirs(OUT, exist_ok=True)

# ----------------------------------------------------------------- CONTENT --
NAME = "sebastián ruiz"
ROLE = "Administrateur Réseaux et Systèmes"
TAGLINES = [  # se escriben letra a letra, una tras otra
    "Automatisation & IA @ Wiremind.",
    "From sensors to software, and back.",
    "AI, IoT and 5G edge applications.",
    "In Spanish, English and French.",
]
STATUS = ("Lille, France", "IMT Nord Europe · BAC+5")

BUTTONS = {  # nombre de archivo: (icono, título, subtítulo)
    "linkedin": ("linkedin", "LinkedIn", "Connect with me"),
    "portfolio": ("portfolio", "Portfolio", "See my work"),
    "projects": ("projects", "Projects", "Browse my repos"),
    "hello": ("hello", "Say hola", "Send me a note"),
}

TOOLS = [  # (simple-icon, nombre, para qué)
    ("arduino", "Arduino", "Prototyping"),
    ("espressif", "ESP32", "IoT devices"),
    ("raspberrypi", "Raspberry Pi", "Edge computing"),
    ("ollama", "Ollama", "Local models"),
    ("blender", "Blender", "3D & art"),
    ("figma", "Figma", "Interface design"),
]
FEATURE = ("AI that knows the rules", "RAG chatbot · my thesis", "LLaMA 3 · AnythingLLM")
STACK = ["python", "cplusplus", "javascript", "typescript", "react", "nodedotjs",
         "html5", "css", "mysql", "linux", "raspberrypi", "git"]
LANGS = [("Español", "Native", 1.0), ("English", "C1", 0.82), ("Français", "B2", 0.66)]

# --------------------------------------------------------------- DEGRADADO --
# Cuatro manchas de color difuminadas: (oscuro, claro). Cambia GRADIENT para elegir.
GRADIENT = "cafe"
GRADIENTS = {
    "original":  dict(dark=["#1F6FEB", "#2EA88F", "#F0883E", "#8957E5"], light=["#9EC5FF", "#9FE3D0", "#FFC79A", "#D4C2FF"]),
    "oceano":    dict(dark=["#0B3D91", "#0FA3B1", "#1F6FEB", "#2DD4BF"], light=["#A5C8FF", "#9BE7EE", "#C3D9FF", "#B2F1E4"]),
    "atardecer": dict(dark=["#E0565B", "#F59E0B", "#DB2777", "#F97316"], light=["#FFB4B6", "#FFE08A", "#FFB8D9", "#FFCBA4"]),
    "aurora":    dict(dark=["#10B981", "#0EA5E9", "#7C3AED", "#22C55E"], light=["#A7F3D0", "#BAE6FD", "#DDD6FE", "#BBF7D0"]),
    "cafe":      dict(dark=["#7C4A2D", "#C2410C", "#D4A373", "#3F2A1E"], light=["#E6C7A8", "#FFC9A3", "#F3E1C7", "#D9BFA8"]),
    "colombia":  dict(dark=["#EAB308", "#1D4ED8", "#DC2626", "#F59E0B"], light=["#FDE68A", "#BFDBFE", "#FECACA", "#FDE7B0"]),
    "neon":      dict(dark=["#D946EF", "#06B6D4", "#8B5CF6", "#EC4899"], light=["#F5C2FB", "#A5F3FC", "#DDD6FE", "#FBCFE8"]),
    "grafito":   dict(dark=["#30363D", "#58A6FF", "#484F58", "#1F6FEB"], light=["#D0D7DE", "#B6D7FF", "#E6EBF1", "#C8DCFF"]),
}

# ----------------------------------------------------------------- PALETTE --
DARK = dict(bg="#0D1117", card="#0D1117", line="#3D444D", fg="#F0F6FC", fg2="#C0C8D1",
            mute="#9198A1", tile="#151B23", accent="#58C96B", heroink="#F0F6FC",
            fade="#0D1117")
LIGHT = dict(bg="#FFFFFF", card="#FFFFFF", line="#D1D9E0", fg="#1F2328", fg2="#454C54",
             mute="#59636E", tile="#F6F8FA", accent="#2F9A45", heroink="#1F2328",
             fade="#FFFFFF")

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,system-ui,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

# Animaciones: suaves, finitas y apagadas si el usuario pide menos movimiento.
CSS = """@media (prefers-reduced-motion:no-preference){
.in{animation:in .8s cubic-bezier(.23,1,.32,1) backwards}
@keyframes in{from{opacity:0;transform:translateY(10px)}}
.pop{animation:pop .55s cubic-bezier(.34,1.56,.64,1) backwards;transform-box:fill-box;transform-origin:center}
@keyframes pop{from{opacity:0;transform:scale(.6)}}
.pu{animation:pu 2.4s ease-out 1.4s 10 backwards;transform-box:fill-box;transform-origin:center}
@keyframes pu{from{opacity:.45;transform:scale(1)}70%,to{opacity:0;transform:scale(2.4)}}
.drift{animation:drift 14s ease-in-out 6 alternate}
@keyframes drift{to{transform:translate(var(--dx),var(--dy)) scale(1.08)}}
.float{animation:float 3.4s ease-in-out 14 alternate}
@keyframes float{from{transform:translateY(3px)}to{transform:translateY(-4px)}}
.blink{animation:blink 4.2s step-end 12;transform-box:fill-box;transform-origin:center}
@keyframes blink{0%,46%,50%,96%{transform:scaleY(1)}47%,97%{transform:scaleY(.12)}}
.glow{animation:glow 1.6s ease-in-out 30 alternate}
@keyframes glow{from{opacity:.35}}
.scan{animation:scan 2.8s ease-in-out 1s 12}
@keyframes scan{0%{transform:translateX(0);opacity:0}15%,85%{opacity:.9}to{transform:translateX(var(--w));opacity:0}}
.bar{animation:bar 1.4s cubic-bezier(.23,1,.32,1) .5s backwards;transform-box:fill-box;transform-origin:left}
@keyframes bar{from{transform:scaleX(0)}}
}"""


MEASURED = {  # (texto, tamaño, peso) -> ancho en px, medido en el navegador
    ("Administrateur Réseaux et Systèmes", 19, 600): 325.3, ("Administrateur Réseaux et Systèmes", 17, 600): 292.8,
    ("Automatisation & IA @ Wiremind.", 17, 400): 250.7, ("From sensors to software, and back.", 17, 400): 276.3,
    ("AI, IoT and 5G edge applications.", 17, 400): 249.4, ("In Spanish, English and French.", 17, 400): 236.6,
    ("Automatisation & IA @ Wiremind.", 15, 400): 225.7, ("From sensors to software, and back.", 15, 400): 248.9,
    ("AI, IoT and 5G edge applications.", 15, 400): 224.9, ("In Spanish, English and French.", 15, 400): 213.3,
}


def width(t, size, weight=400):
    return MEASURED.get((t, size, weight), round(len(t) * size * (0.55 if weight >= 600 else 0.5), 1))


def typewriter(lines, x, y, size, color, cursor):
    """Frases que se escriben y se borran letra a letra, con cursor. Devuelve (svg, css)."""
    n, slot = len(lines), 5.0          # segundos por frase
    total = n * slot
    pc = lambda sec: f"{sec / total * 100:.2f}%"
    css, defs, body = [], [], []
    for i, t in enumerate(lines):
        w, ch = width(t, size), len(t)
        typ, hold, dele = 1.6, 2.6, 0.5  # suma < 5 s para no solaparse
        k_ty = (f"@keyframes ty{i}{{0%{{transform:scaleX(0);animation-timing-function:steps({ch},end)}}"
                f"{pc(typ)}{{transform:scaleX(1)}}{pc(typ+hold)}{{transform:scaleX(1);animation-timing-function:steps({ch},end)}}"
                f"{pc(typ+hold+dele)},to{{transform:scaleX(0)}}}}")
        k_cu = (f"@keyframes cu{i}{{0%{{opacity:1;transform:translateX(0);animation-timing-function:steps({ch},end)}}"
                f"{pc(typ)}{{transform:translateX({w}px)}}{pc(typ+hold)}{{transform:translateX({w}px);animation-timing-function:steps({ch},end)}}"
                f"{pc(typ+hold+dele-.01)}{{opacity:1;transform:translateX(0)}}{pc(typ+hold+dele)},to{{opacity:0}}}}")
        css.append(k_ty + k_cu +
                   f".ty{i}{{animation:ty{i} {total}s {i*slot}s 6 backwards}}"
                   f".cu{i}{{animation:cu{i} {total}s {i*slot}s 6 backwards}}")
        defs.append(f'<clipPath id="tw{i}"><rect class="twc ty{i}" x="{x}" y="{y-size}" width="{w+4}" height="{size*1.5}" '
                    f'style="transform-box:fill-box;transform-origin:left;{"" if i == 0 else "transform:scaleX(0)"}"/></clipPath>')
        body.append(f'<text clip-path="url(#tw{i})" x="{x}" y="{y}" font-size="{size}" textLength="{w}" '
                    f'lengthAdjust="spacingAndGlyphs" fill="{color}">{esc(t)}</text>')
        body.append(f'<g class="cu{i}" style="opacity:{1 if i == 0 else 0};{"transform:translateX(%spx)" % w if i == 0 else ""}">'
                    f'<rect class="caret" x="{x+1}" y="{y-size*.82:.1f}" width="2" height="{size*1.05:.1f}" rx="1" fill="{cursor}"/></g>')
    css.append("@keyframes caret{50%{opacity:0}}.caret{animation:caret 1s step-end 120}")
    css_s = "@media (prefers-reduced-motion:no-preference){" + "".join(css) + "}"
    return "<defs>" + "".join(defs) + "</defs>" + "".join(body), css_s


def esc(s):
    return html.escape(s, quote=True)


def svg(w, h, label, body, p, extra_css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}" font-family="{FONT}"><title>{esc(label)}</title>'
            f'<style>{CSS}{extra_css}</style>{body}</svg>')


def card(x, y, w, h, p, r=14):
    return (f'<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="{h-1}" rx="{r}" '
            f'fill="{p["card"]}" stroke="{p["line"]}"/>')


def icon_path(name):
    s = open(os.path.join(ICONS, name + ".svg")).read()
    return re.search(r' d="([^"]+)"', s).group(1)


def brand(name, x, y, size, fill):
    k = size / 24
    return f'<path transform="translate({x} {y}) scale({k:.4f})" d="{icon_path(name)}" fill="{fill}"/>'


# Iconos de línea propios (24x24, trazo) para botones y cabeceras.
LINE_ICONS = {
    "linkedin": None,  # se usa el path relleno de abajo
    "portfolio": '<rect x="3" y="3" width="13" height="13" rx="2.5"/><path d="M8 21h10.5A2.5 2.5 0 0 0 21 18.5V8"/>',
    "projects": '<path d="M3 7.5A2.5 2.5 0 0 1 5.5 5H10l2 2.5h6.5A2.5 2.5 0 0 1 21 10v7.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 17.5z"/><path d="m10 12.5-2 1.75L10 16M14 12.5l2 1.75L14 16"/>',
    "hello": '<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v7a2.5 2.5 0 0 1-2.5 2.5H10l-4.5 4v-4h0A2.5 2.5 0 0 1 4 13.5z"/><path d="M9 9.5h6M9 12.5h3.5"/>',
    "tools": '<path d="M14.5 4.5a4 4 0 0 0-5 5L4 15a2.1 2.1 0 0 0 3 3l5.5-5.5a4 4 0 0 0 5-5l-2.5 2.5-2.5-.5-.5-2.5z"/>',
    "stack": '<path d="m12 3 9 4.5-9 4.5-9-4.5z"/><path d="m3 12 9 4.5 9-4.5M3 16.5 12 21l9-4.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.7 5.6 3.7 9s-1.2 6.4-3.7 9c-2.5-2.6-3.7-5.6-3.7-9S9.5 5.6 12 3z"/>',
    "pin": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
}
LINKEDIN_D = icon_path_li = ("M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 "
    "2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 "
    "7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 "
    "2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 "
    "24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z")


def line_icon(name, x, y, size, color, sw=1.7):
    if name == "linkedin":
        return f'<path transform="translate({x} {y}) scale({size/24:.4f})" d="{LINKEDIN_D}" fill="{color}"/>'
    return (f'<g transform="translate({x} {y}) scale({size/24:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{LINE_ICONS[name]}</g>')


# ------------------------------------------------------------------- HERO ---
def hero(p, mobile):
    W, H = (420, 330) if mobile else (846, 296)
    dark = p is DARK
    # Degradado propio: aurora en tonos "café de Colombia + azul Lille".
    cols = GRADIENTS[GRADIENT]["dark" if dark else "light"]
    pos = [(0.12, 0.10, 0.55, "30px", "18px"), (0.55, 0.00, 0.45, "-40px", "22px"),
           (0.90, 0.25, 0.40, "-30px", "-10px"), (0.35, 0.45, 0.35, "50px", "-14px")]
    blobs = [(cx, cy, r, c, dx, dy) for (cx, cy, r, dx, dy), c in zip(pos, cols)]
    defs = (f'<defs><clipPath id="c"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>'
            f'<filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{38 if not mobile else 28}"/></filter>'
            f'<linearGradient id="f" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{p["fade"]}" stop-opacity="0"/>'
            f'<stop offset=".42" stop-color="{p["fade"]}" stop-opacity=".15"/>'
            f'<stop offset=".78" stop-color="{p["fade"]}" stop-opacity=".97"/>'
            f'<stop offset="1" stop-color="{p["fade"]}"/></linearGradient>'
            f'<pattern id="g" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0v22" fill="none" stroke="{p["fg"]}" stroke-opacity=".05"/></pattern>'
            '</defs>')
    body = [defs, f'<rect width="{W}" height="{H}" rx="18" fill="{p["bg"]}"/>', '<g clip-path="url(#c)">',
            f'<g filter="url(#b)" opacity="{.9 if dark else .85}">']
    for cx, cy, r, col, dx, dy in blobs:
        body.append(f'<circle class="drift" style="--dx:{dx};--dy:{dy}" cx="{cx*W:.0f}" cy="{cy*H:.0f}" '
                    f'r="{r*W:.0f}" fill="{col}"/>')
    body.append('</g>')
    body.append(f'<rect width="{W}" height="{H}" fill="url(#g)"/>')
    body.append(f'<rect width="{W}" height="{H}" fill="url(#f)"/></g>')
    body.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{p["line"]}"/>')

    # mini "circuito" decorativo arriba a la derecha (guiño mecatrónico)
    if not mobile:
        cx0 = W - 150
        body.append(f'<g class="in" style="animation-delay:.3s" stroke="{p["heroink"]}" stroke-opacity=".35" fill="none" stroke-width="1.4">'
                    f'<path d="M{cx0} 40h40l14 14h46M{cx0+20} 64h30l10-10M{cx0+54} 78h50"/></g>'
                    f'<g fill="{p["heroink"]}" fill-opacity=".55"><circle cx="{cx0}" cy="40" r="3"/>'
                    f'<circle cx="{cx0+100}" cy="54" r="3"/><circle cx="{cx0+20}" cy="64" r="3"/>'
                    f'<circle cx="{cx0+104}" cy="78" r="3"/></g>'
                    f'<circle class="scan" style="--w:100px" cx="{cx0}" cy="40" r="2.6" fill="{p["accent"]}"/>')

    if mobile:
        nx, ny, fs = 28, 118, 58
        lines = ["sebastián", "ruiz"]
        lens = [252, 104]  # ancho fijo (textLength) para que el punto quede siempre pegado
        name = "".join(f'<text x="{nx}" y="{ny + i*56}" font-size="{fs}" font-weight="700" letter-spacing="-2.4" '
                       f'textLength="{lens[i]}" lengthAdjust="spacingAndGlyphs" '
                       f'fill="{p["heroink"]}">{esc(t)}</text>' for i, t in enumerate(lines))
        dotx, doty = nx + lens[1] + 14, ny + 56 - 6
        ry, tag_y = 214, 244
    else:
        nx, ny, fs = 44, 150, 92
        nl = 530  # ancho fijo (textLength) del nombre
        name = (f'<text x="{nx}" y="{ny}" font-size="{fs}" font-weight="700" letter-spacing="-4" '
                f'textLength="{nl}" lengthAdjust="spacingAndGlyphs" fill="{p["heroink"]}">{esc(NAME)}</text>')
        dotx, doty = nx + nl + 16, ny - 8
        ry, tag_y = 206, 234
    body.append(f'<g class="in">{name}</g>')
    body.append(f'<circle class="pu" cx="{dotx}" cy="{doty}" r="9" fill="{p["accent"]}"/>'
                f'<circle class="pop" style="animation-delay:.7s" cx="{dotx}" cy="{doty}" r="9" fill="{p["accent"]}"/>')
    body.append(f'<text class="in" style="animation-delay:.15s" x="{nx}" y="{ry}" font-size="{19 if not mobile else 17}" '
                f'font-weight="600" textLength="{width(ROLE, 19 if not mobile else 17, 600)}" lengthAdjust="spacingAndGlyphs" '
                f'fill="{p["fg"]}">{esc(ROLE)}</text>')
    tw, tw_css = typewriter(TAGLINES, nx, tag_y, 17 if not mobile else 15, p["mute"], p["accent"])
    body.append(tw)

    if mobile:
        sy = 290
        body.append(line_icon("pin", nx, sy - 14, 17, p["mute"]) +
                    f'<text x="{nx+24}" y="{sy}" font-size="14" fill="{p["mute"]}">{esc(STATUS[0])} · {esc(STATUS[1])}</text>')
    else:
        sx = W - 250
        body.append(f'<g class="in" style="animation-delay:.35s">' + line_icon("pin", sx, ry - 15, 17, p["mute"]) +
                    f'<text x="{sx+26}" y="{ry}" font-size="15" fill="{p["mute"]}">{esc(STATUS[0])}</text>'
                    f'<circle cx="{sx+8.5}" cy="{tag_y-5}" r="4" fill="{p["accent"]}" class="glow"/>'
                    f'<text x="{sx+26}" y="{tag_y}" font-size="15" fill="{p["mute"]}">{esc(STATUS[1])}</text></g>')
    label = f"{NAME.title()}, {ROLE}. " + " ".join(TAGLINES) + f" {STATUS[0]}. {STATUS[1]}."
    return svg(W, H, label, "".join(body), p, tw_css)


# ---------------------------------------------------------------- BUTTONS ---
def button(key, p, mobile):
    ic, title, sub = BUTTONS[key]
    if mobile:  # en móvil los botones se ven pequeños: solo icono + título, más grande
        W, H = 200, 84
        body = (card(3, 3, W - 6, H - 6, p, 16) + line_icon(ic, 26, 30, 24, p["fg"]) +
                f'<text x="64" y="50" font-size="21" font-weight="600" fill="{p["fg"]}">{esc(title)}</text>')
    else:
        W, H = 212, 70
        body = (card(3, 0, W - 5, H, p, 13) + line_icon(ic, 21, 24, 21, p["fg"]) +
                f'<text x="57.5" y="32" font-size="16" font-weight="600" fill="{p["fg"]}">{esc(title)}</text>'
                f'<text x="57.5" y="51.5" font-size="13.5" fill="{p["mute"]}">{esc(sub)}</text>')
    return svg(W, H, f"{title}. {sub}", body, p)


# ------------------------------------------------------------------ ROBOT ---
def robot(cx, cy, s, p):
    """Mascota propia: un robotito mecatrónico que flota, parpadea y tiene una antena que brilla."""
    dark = p is DARK
    shell = "#2B3440" if dark else "#E6EBF1"
    face = "#0B1F26" if dark else "#14323C"
    eye = "#7EF0C8"
    k = s / 100
    g = [f'<g transform="translate({cx} {cy}) scale({k:.3f})">',
         f'<ellipse cx="0" cy="62" rx="34" ry="5" fill="{p["fg"]}" opacity=".12"/>',
         '<g class="float">',
         f'<defs><radialGradient id="rg" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="{"#3A4655" if dark else "#FFFFFF"}"/>'
         f'<stop offset="1" stop-color="{shell}"/></radialGradient>'
         f'<radialGradient id="halo"><stop offset="0" stop-color="{p["accent"]}" stop-opacity=".55"/>'
         f'<stop offset="1" stop-color="{p["accent"]}" stop-opacity="0"/></radialGradient></defs>',
         f'<circle cx="0" cy="0" r="70" fill="url(#halo)" opacity=".5" class="glow"/>',
         # antena
         f'<path d="M0-38v-14" stroke="{p["fg2"]}" stroke-width="3" stroke-linecap="round"/>',
         f'<circle class="pu" cx="0" cy="-56" r="6" fill="{p["accent"]}"/>',
         f'<circle class="glow" cx="0" cy="-56" r="6" fill="{p["accent"]}"/>',
         # orejas / servos
         f'<rect x="-52" y="-12" width="10" height="24" rx="4" fill="{p["fg2"]}" opacity=".8"/>',
         f'<rect x="42" y="-12" width="10" height="24" rx="4" fill="{p["fg2"]}" opacity=".8"/>',
         # cabeza
         f'<rect x="-44" y="-38" width="88" height="76" rx="26" fill="url(#rg)" stroke="{p["line"]}"/>',
         f'<rect x="-33" y="-25" width="66" height="44" rx="17" fill="{face}"/>',
         # ojos
         f'<g class="blink"><rect x="-17" y="-12" width="9" height="17" rx="4.5" fill="{eye}"/>'
         f'<rect x="8" y="-12" width="9" height="17" rx="4.5" fill="{eye}"/></g>',
         # boca/led
         f'<rect x="-8" y="27" width="16" height="4" rx="2" fill="{p["accent"]}" class="glow"/>',
         '</g></g>']
    return "".join(g)


# ------------------------------------------------------------------ CARDS ---
def section_head(x, y, ic, text, p):
    return (line_icon(ic, x, y - 14, 17, p["mute"]) +
            f'<text x="{x+26}" y="{y}" font-size="15" font-weight="600" fill="{p["mute"]}">{esc(text)}</text>')


def tool_item(x, y, t, p, delay):
    ic, name, what = t
    return (f'<g class="in" style="animation-delay:{delay:.2f}s">'
            f'<rect x="{x}" y="{y}" width="40" height="40" rx="10" fill="{p["tile"]}" stroke="{p["line"]}" stroke-opacity=".6"/>'
            + brand(ic, x + 10, y + 10, 20, p["fg2"]) +
            f'<text x="{x+52}" y="{y+17}" font-size="14.5" font-weight="600" fill="{p["fg"]}">{esc(name)}</text>'
            f'<text x="{x+52}" y="{y+35}" font-size="13" fill="{p["mute"]}">{esc(what)}</text></g>')


def tools_card(x, y, w, h, p, cols=2):
    out = [card(x, y, w, h, p), section_head(x + 22, y + 34, "tools", "Tools", p)]
    colw = (w - 44) / cols
    for i, t in enumerate(TOOLS):
        r, c = divmod(i, cols)
        out.append(tool_item(x + 22 + c * colw, y + 56 + r * 54, t, p, .1 + i * .07))
    return "".join(out)


def feature_card(x, y, w, h, p, mobile=False):
    t1, t2, t3 = FEATURE
    out = [card(x, y, w, h, p)]
    if mobile:
        out.append(robot(x + w / 2, y + 92, 82, p))
        out.append(f'<g class="in" style="animation-delay:.3s" text-anchor="middle">'
                   f'<text x="{x+w/2}" y="{y+184}" font-size="19" font-weight="650" fill="{p["fg"]}">{esc(t1)}</text>'
                   f'<text x="{x+w/2}" y="{y+208}" font-size="14" fill="{p["mute"]}">{esc(t2)}</text>'
                   f'<text x="{x+w/2}" y="{y+228}" font-size="14" fill="{p["mute"]}">{esc(t3)}</text></g>')
    else:
        out.append(robot(x + 92, y + h / 2 + 6, 82, p))
        tx = x + 178
        out.append(f'<g class="in" style="animation-delay:.3s">'
                   f'<text x="{tx}" y="{y+h/2-12}" font-size="19" font-weight="650" fill="{p["fg"]}">{esc(t1)}</text>'
                   f'<text x="{tx}" y="{y+h/2+14}" font-size="14" fill="{p["mute"]}">{esc(t2)}</text>'
                   f'<text x="{tx}" y="{y+h/2+35}" font-size="14" fill="{p["mute"]}">{esc(t3)}</text></g>')
    return "".join(out)


def stack_card(x, y, w, p, per_row):
    rows = -(-len(STACK) // per_row)
    tile, gap = 40, (w - 44 - per_row * 40) / (per_row - 1)
    h = 62 + rows * 40 + (rows - 1) * 12 + 22
    out = [card(x, y, w, h, p), section_head(x + 22, y + 34, "stack", "Tech stack", p)]
    for i, ic in enumerate(STACK):
        r, c = divmod(i, per_row)
        tx, ty = x + 22 + c * (tile + gap), y + 54 + r * 52
        out.append(f'<g class="pop" style="animation-delay:{.15 + i*.05:.2f}s">'
                   f'<rect x="{tx:.1f}" y="{ty}" width="{tile}" height="{tile}" rx="10" fill="{p["tile"]}" stroke="{p["line"]}" stroke-opacity=".6"/>'
                   + brand(ic, round(tx + 10, 1), ty + 10, 20, p["fg2"]) + '</g>')
    return "".join(out), h


def langs_card(x, y, w, p, mobile):
    out = [section_head(x + 22, y + 34, "globe", "Languages", p)]
    if mobile:
        h = 64 + len(LANGS) * 44
        for i, (lang, lvl, v) in enumerate(LANGS):
            ly = y + 64 + i * 44
            bw = w - 44
            out.append(f'<text x="{x+22}" y="{ly}" font-size="14.5" font-weight="600" fill="{p["fg"]}">{esc(lang)}</text>'
                       f'<text x="{x+w-22}" y="{ly}" font-size="13" text-anchor="end" fill="{p["mute"]}">{esc(lvl)}</text>'
                       f'<rect x="{x+22}" y="{ly+10}" width="{bw}" height="6" rx="3" fill="{p["tile"]}" stroke="{p["line"]}" stroke-opacity=".5"/>'
                       f'<rect class="bar" style="animation-delay:{.4+i*.15}s" x="{x+22}" y="{ly+10}" width="{bw*v:.0f}" height="6" rx="3" fill="{p["accent"]}"/>')
    else:
        h = 104
        colw = (w - 44 - 2 * 28) / 3
        for i, (lang, lvl, v) in enumerate(LANGS):
            lx, ly = x + 22 + i * (colw + 28), y + 66
            out.append(f'<text x="{lx}" y="{ly}" font-size="14.5" font-weight="600" fill="{p["fg"]}">{esc(lang)}</text>'
                       f'<text x="{lx+colw:.0f}" y="{ly}" font-size="13" text-anchor="end" fill="{p["mute"]}">{esc(lvl)}</text>'
                       f'<rect x="{lx}" y="{ly+12}" width="{colw:.0f}" height="6" rx="3" fill="{p["tile"]}" stroke="{p["line"]}" stroke-opacity=".5"/>'
                       f'<rect class="bar" style="animation-delay:{.4+i*.15}s" x="{lx}" y="{ly+12}" width="{colw*v:.0f}" height="6" rx="3" fill="{p["accent"]}"/>')
    return card(x, y, w, h, p) + "".join(out), h


def cards(p, mobile):
    if mobile:
        W = 420
        parts, y = [], 0
        parts.append(feature_card(0, y, W, 250, p, mobile=True)); y += 250 + 12
        th = 56 + 3 * 54 + 14
        parts.append(tools_card(0, y, W, th, p)); y += th + 12
        s, h = stack_card(0, y, W, p, per_row=6); parts.append(s); y += h + 12
        s, h = langs_card(0, y, W, p, mobile=True); parts.append(s); y += h
        H = y
    else:
        W = 846
        half = (W - 12) / 2
        parts = [tools_card(0, 0, half, 222, p), feature_card(half + 12, 0, half, 222, p)]
        s, h = stack_card(0, 234, W, p, per_row=len(STACK)); parts.append(s)
        y = 234 + h + 12
        s, h2 = langs_card(0, y, W, p, mobile=False); parts.append(s)
        H = y + h2
    label = ("Tools: " + ", ".join(f"{n} ({w})" for _, n, w in TOOLS) + ". " + ". ".join(FEATURE) +
             ". Tech stack: " + ", ".join(STACK) + ". Languages: " +
             ", ".join(f"{l} {v}" for l, v, _ in LANGS) + ".")
    return svg(W, H, label, "".join(parts), p)


# ------------------------------------------------------------------ WRITE ---
def write(name, fn):
    for mobile in (False, True):
        for mode, p in (("dark", DARK), ("light", LIGHT)):
            fname = f"{name}{'-m' if mobile else ''}-{mode}.svg"
            with open(os.path.join(OUT, fname), "w") as f:
                f.write(fn(p, mobile))


import sys
if "--preview" in sys.argv:  # genera un hero por cada degradado en ./gradientes/
    OUT = os.path.join(HERE, "gradientes"); os.makedirs(OUT, exist_ok=True)
    for g in GRADIENTS:
        GRADIENT = g
        for mode, p in (("dark", DARK), ("light", LIGHT)):
            open(os.path.join(OUT, f"{g}-{mode}.svg"), "w").write(hero(p, False))
    print("previews ->", OUT); sys.exit()

write("hero", hero)
write("cards", cards)
for k in BUTTONS:
    write(k, lambda p, m, k=k: button(k, p, m))
print("ok ->", OUT, len(os.listdir(OUT)), "files")

import math
import re
from pathlib import Path

SRC = Path(__file__).parent
OUT = SRC / "asset"
ICONS = (OUT / "skillicons.svg").read_text(encoding="utf-8")
ICONS = re.sub(r"</svg>\s*$", "", re.sub(r"^\s*<svg\b[^>]*>", "", ICONS))

THEMES = {
    "light": dict(bg="#eef8ff", pri="#00658c", text="#121c22", sub="#3e4b54",
                  blob="#bfe4fb", blob2="#d6eefc", pc="#c6e7ff", onpc="#001e2d"),
    "dark": dict(bg="#0f1a21", pri="#8fd0f5", text="#dde3ea", sub="#b4c3cd",
                 blob="#12384d", blob2="#0e2c3d", pc="#004c6b", onpc="#c6e7ff"),
}

FONT = "'Google Sans','Roboto','Segoe UI',system-ui,sans-serif"
CSS = f"""<style>text{{font-family:{FONT}}}
.up{{animation:up .8s cubic-bezier(.05,.7,.1,1) both}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.34,1.56,.64,1) both}}
.spin{{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}}
.spin-r{{transform-box:fill-box;transform-origin:center;animation:spin 28s linear infinite reverse}}
.bob{{transform-box:fill-box;transform-origin:center;animation:bob 7s ease-in-out infinite}}
.wave{{animation:wave 2.4s linear infinite}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.6)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes bob{{0%,100%{{transform:translateY(0) rotate(0)}}50%{{transform:translateY(-10px) rotate(12deg)}}}}
@keyframes wave{{from{{transform:translateX(0)}}to{{transform:translateX(-48px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"""


def tw(s, fs):
    return sum(fs * (0.98 if ord(c) > 0x3000 else 0.56 if c.isupper() else 0.5) for c in s)


def cookie(cx, cy, r, bumps=9, amp=0.09):
    pts = []
    for i in range(181):
        a = 2 * math.pi * i / 180
        rr = r * (1 + amp * math.cos(bumps * a))
        pts.append(f"{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"


def star(cx, cy, r, n=4, inner=0.45):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n - math.pi / 2
        rr = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"


def T(x, y, s, fill, fs, fw=500, cls="", delay=0):
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" fill="{fill}" text-anchor="start" '
            f'style="font-size:{fs}px;font-weight:{fw};animation-delay:{delay:.2f}s"{c}>{s}</text>')


def banner(theme):
    p = THEMES[theme]
    hello = "Hi, I'm pavelc4"
    tagline = "just an ordinary student"
    b = (f'<clipPath id="c"><rect width="840" height="300" rx="32"/></clipPath>'
         f'<rect width="840" height="300" rx="32" fill="{p["bg"]}"/>'
         f'<g clip-path="url(#c)">'
         f'<path class="spin" d="{cookie(760, 40, 150, 10, .08)}" fill="{p["blob"]}"/>'
         f'<path class="spin-r" d="{cookie(690, 290, 90, 7, .12)}" fill="{p["blob2"]}"/>'
         f'<path class="bob" d="{star(640, 90, 22)}" fill="{p["pri"]}"/>'
         f'<circle class="bob" style="animation-delay:-2s" cx="770" cy="210" r="12" '
         f'fill="{p["pri"]}" opacity=".7"/></g>'
         f'<g class="pop"><rect x="48" y="58" width="{tw("Hello there", 14) + 28:.0f}" '
         f'height="34" rx="17" fill="{p["pc"]}"/>'
         + T(62, 80, "Hello there", p["onpc"], 14, 600) + '</g>'
         + T(48, 158, hello, p["text"], 46, 750, cls="up", delay=.1)
         + T(50, 202, tagline, p["sub"], 20, 450, cls="up", delay=.25)
         + f'<rect class="up" style="animation-delay:.4s" x="50" y="232" width="72" height="8" rx="4" fill="{p["pri"]}"/>'
         + f'<rect class="up" style="animation-delay:.5s" x="130" y="232" width="24" height="8" rx="4" fill="{p["pri"]}" opacity=".5"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="300" viewBox="0 0 840 300" '
            f'role="img" aria-label="{hello}"><title>{hello}</title>{CSS}{b}</svg>')


def stack(theme):
    p = THEMES[theme]
    w, h, pad = 590.25, 72, 18
    b = (f'<rect width="{w}" height="{h}" rx="16" fill="{p["bg"]}"/>'
         f'<g transform="translate({pad},12) scale(.1875)">{ICONS}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h}" viewBox="0 0 {w:g} {h}" '
            f'role="img" aria-label="Tech stack"><title>Tech stack</title>{b}</svg>')


def wave(theme):
    pri = THEMES[theme]["pri"]
    d = "M0 20 " + " ".join(f"Q{x + 12} 8 {x + 24} 20 T{x + 48} 20" for x in range(0, 912, 48))
    b = f'<g class="wave"><path d="{d}" stroke="{pri}" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="40" viewBox="0 0 840 40" '
            f'role="img" aria-label="Wavy line"><title>Wavy line</title>{CSS}{b}</svg>')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        (OUT / f"banner-{theme}.svg").write_text(banner(theme), encoding="utf-8")
        (OUT / f"stack-{theme}.svg").write_text(stack(theme), encoding="utf-8")
        (OUT / f"wave-{theme}.svg").write_text(wave(theme), encoding="utf-8")

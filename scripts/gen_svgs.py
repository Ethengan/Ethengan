#!/usr/bin/env python3
"""Generate theme-aware SVG cards for the GitHub profile README.

Usage: python3 scripts/gen_svgs.py
Outputs light/dark variants of hero, about, project, stack and footer cards
into assets/.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "light": dict(
        bg="#FFFFFF", surface="#FAFAFA", surface2="#F4F4F5", border="#E4E4E7",
        text="#09090B", body="#3F3F46", muted="#71717A", faint="#A1A1AA",
        accent="#3B82F6", glow_op="0.14", ring="#E4E4E7",
    ),
    "dark": dict(
        bg="#0D1117", surface="#161B22", surface2="#0D1117", border="#21262D",
        text="#F0F6FC", body="#C9D1D9", muted="#8B949E", faint="#6E7681",
        accent="#58A6FF", glow_op="0.16", ring="#21262D",
    ),
}


def defs(t, w, h, rx):
    return f'''  <defs>
    <radialGradient id="glow" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1090 0) rotate(90) scale(360)">
      <stop stop-color="{t['accent']}" stop-opacity="{t['glow_op']}"/>
      <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="clip"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
  </defs>'''


def label(t, x, y, text):
    return (f'  <text x="{x}" y="{y}" font-family="{MONO}" font-size="13" letter-spacing="3" '
            f'fill="{t["accent"]}">{escape(text)}</text>')


def frame(t, w, h, rx):
    hx, hy = 0.75, 0.75
    return (f'  <rect x="{hx}" y="{hy}" width="{w - 1.5}" height="{h - 1.5}" rx="{rx - 0.75}" '
            f'fill="none" stroke="{t["border"]}" stroke-width="1.5"/>')


def wrap(t, w, h, rx, aria, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(aria)}">
{body}
</svg>
'''


def hero(t, name="EthanGan"):
    w, h, rx = 1200, 340, 20
    body = f'''{defs(t, w, h, rx)}
  <g clip-path="url(#clip)">
    <rect width="{w}" height="{h}" fill="{t['bg']}"/>
    <g class="drift"><circle cx="1090" cy="10" r="340" fill="url(#glow)"/></g>

    <g stroke="{t['ring']}" stroke-width="1.5">
      <circle cx="1170" cy="30" r="70"/>
      <circle cx="1170" cy="30" r="130"/>
      <circle cx="1170" cy="30" r="250"/>
      <circle cx="1170" cy="30" r="310"/>
    </g>
    <circle cx="1170" cy="30" r="190" stroke="{t['accent']}" stroke-opacity="0.5" stroke-width="1.5"/>
    <circle cx="1170" cy="30" r="190" stroke="{t['accent']}" stroke-opacity="0.85" stroke-width="1.5" stroke-dasharray="2 18" stroke-linecap="round">
      <animateTransform attributeName="transform" type="rotate" from="0 1170 30" to="360 1170 30" dur="36s" repeatCount="indefinite"/>
    </circle>

    <circle cx="1057.4" cy="95" r="5" fill="{t['accent']}"/>
    <circle cx="1057.4" cy="95" r="5" stroke="{t['accent']}" stroke-width="1.5">
      <animate attributeName="r" values="5;22" dur="2.8s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.6;0" dur="2.8s" repeatCount="indefinite"/>
    </circle>

    <circle cx="78" cy="86" r="5" fill="{t['accent']}"/>
    <text x="96" y="91" font-family="{MONO}" font-size="15" letter-spacing="3.5" fill="{t['muted']}">ETHENGAN · DEVELOPER</text>

    <text x="70" y="196" font-family="{SANS}" font-size="96" font-weight="700" letter-spacing="-2.5" fill="{t['text']}">{escape(name)}</text>
    <text x="74" y="250" font-family="{SANS}" font-size="22" fill="{t['muted']}">把复杂留给自己，把简单交给用户。</text>

    <text x="74" y="304" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t['faint']}">WEB  ·  OPEN SOURCE  ·  MINIMALISM</text>
  </g>
{frame(t, w, h, rx)}
  <style>
    .drift {{ animation: drift 14s ease-in-out infinite alternate; }}
    @keyframes drift {{ from {{ transform: translate(0, 0); }} to {{ transform: translate(-36px, 20px); }} }}
  </style>'''
    return wrap(t, w, h, rx, f"{name} — 把复杂留给自己，把简单交给用户。", body)


def about(t):
    w, h, rx = 1200, 220, 16
    rows = [("正在做", "一个你引以为傲的项目"), ("正在学", "一项新东西"), ("可以问", "你的擅长领域")]
    row_svg = "\n".join(
        f'    <text x="712" y="{96 + i * 38}" font-family="{SANS}" font-size="15" fill="{t["faint"]}">{k}</text>\n'
        f'    <text x="820" y="{96 + i * 38}" font-family="{SANS}" font-size="18" fill="{t["text"]}">{v}</text>'
        for i, (k, v) in enumerate(rows)
    )
    body = f'''  <rect width="{w}" height="{h}" rx="{rx}" fill="{t['surface']}"/>
{label(t, 56, 58, "01 — 关于")}
  <g font-family="{SANS}" font-size="20" fill="{t['body']}">
    <text x="56" y="106">开发者，专注构建简单而好用的产品。</text>
    <text x="56" y="140">相信好的设计是「少即是多」——</text>
    <text x="56" y="174">把一件事做对，比做很多件事更重要。</text>
  </g>
  <line x1="676" y1="40" x2="676" y2="180" stroke="{t['border']}" stroke-width="1.5"/>
{row_svg}
{frame(t, w, h, rx)}'''
    return wrap(t, w, h, rx, "关于 EthanGan", body)


def project(t):
    w, h, rx = 1200, 200, 16
    # mini snake tile (4x4 grid)
    cell, gap = 18, 5
    gx = 1040 + (112 - (4 * cell + 3 * gap)) / 2
    gy = 44 + (112 - (4 * cell + 3 * gap)) / 2

    def c(col, row, op):
        x = gx + col * (cell + gap)
        y = gy + row * (cell + gap)
        return f'    <rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="6" fill="{t["text"]}" opacity="{op}"/>'

    snake = "\n".join([c(0, 2, 0.35), c(1, 2, 0.65), c(1, 1, 0.88), c(2, 1, 1)])
    food_x = gx + 3 * (cell + gap) + cell / 2
    food_y = gy + 2 * (cell + gap) + cell / 2
    body = f'''  <rect width="{w}" height="{h}" rx="{rx}" fill="{t['surface']}"/>
{label(t, 56, 52, "02 — 项目")}
  <text x="56" y="112" font-family="{SANS}" font-size="36" font-weight="700" letter-spacing="-0.5" fill="{t['text']}">snake</text>
  <g stroke="{t['accent']}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <line x1="184" y1="103" x2="200" y2="87"/>
    <polyline points="188,87 200,87 200,99"/>
  </g>
  <text x="56" y="148" font-family="{SANS}" font-size="18" fill="{t['muted']}">现代风格的网页版贪吃蛇小游戏，原生 HTML / CSS / JS + Canvas。</text>
  <text x="56" y="180" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{t['faint']}">JavaScript  ·  Canvas  ·  零依赖</text>

  <rect x="1040" y="44" width="112" height="112" rx="20" fill="{t['surface2']}" stroke="{t['border']}" stroke-width="1.5"/>
{snake}
  <circle cx="{food_x:.1f}" cy="{food_y:.1f}" r="5.5" fill="{t['accent']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
{frame(t, w, h, rx)}'''
    return wrap(t, w, h, rx, "项目：snake —— 网页版贪吃蛇小游戏", body)


def stack(t):
    w, h, rx = 1200, 150, 16
    pills = ["JavaScript", "TypeScript", "Python", "HTML", "CSS", "Canvas", "Git", "Docker"]
    x, y, ph = 56, 78, 42
    parts = []
    for p in pills:
        tw = len(p) * 9  # monospace 15px ≈ 9px/char
        pw = tw + 36
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="{ph / 2}" fill="{t["surface2"]}" stroke="{t["border"]}" stroke-width="1.5"/>'
        )
        parts.append(
            f'  <text x="{x + 18}" y="{y + 27}" font-family="{MONO}" font-size="15" fill="{t["body"]}">{escape(p)}</text>'
        )
        x += pw + 12
    body = f'''  <rect width="{w}" height="{h}" rx="{rx}" fill="{t['surface']}"/>
{label(t, 56, 52, "03 — 技术栈")}
{chr(10).join(parts)}
{frame(t, w, h, rx)}'''
    return wrap(t, w, h, rx, "技术栈：" + "、".join(pills), body)


def footer(t):
    w, h, rx = 1200, 130, 16
    body = f'''  <rect width="{w}" height="{h}" rx="{rx}" fill="{t['surface']}"/>
{label(t, 56, 46, "04 — 联系")}
  <text x="56" y="96" font-family="{SANS}" font-size="28" font-weight="700" letter-spacing="-0.3" fill="{t['text']}">一起做点好东西</text>
  <g stroke="{t['accent']}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <line x1="304" y1="86" x2="332" y2="86"/>
    <polyline points="324,78 332,86 324,94"/>
  </g>
  <text x="1144" y="76" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t['muted']}">ethengan.github.io/Ethengan</text>
  <text x="1144" y="102" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t['faint']}">github.com/Ethengan</text>
{frame(t, w, h, rx)}'''
    return wrap(t, w, h, rx, "联系 EthanGan — 一起做点好东西", body)


BUILDERS = {"hero": hero, "about": about, "project": project, "stack": stack, "footer": footer}


def main():
    OUT.mkdir(exist_ok=True)
    for theme, palette in THEMES.items():
        for name, fn in BUILDERS.items():
            path = OUT / f"{name}-{theme}.svg"
            path.write_text(fn(palette), encoding="utf-8")
            print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()

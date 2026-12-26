#!/usr/bin/env python
"""Generate hero banner SVGs for CLANKAK GitHub profile."""
import os

W, H = 900, 320

THEMES = {
    "dark": {
        "bg1": "#0D1117", "bg2": "#161B22",
        "a1": "#58A6FF", "a2": "#BC8CFF",
        "green": "#3FB950",
        "text": "#E6EDF3", "muted": "#8B949E",
        "dim": "#30363D",
        "pill_bg": "#161B22", "pill_border": "#30363D",
        "dot_color": "#58A6FF", "dot_op": "0.06",
        "glow_op": "0.03",
    },
    "light": {
        "bg1": "#FFFFFF", "bg2": "#F6F8FA",
        "a1": "#0969DA", "a2": "#8250DF",
        "green": "#1A7F37",
        "text": "#24292F", "muted": "#57606A",
        "dim": "#D0D7DE",
        "pill_bg": "#F6F8FA", "pill_border": "#D0D7DE",
        "dot_color": "#0969DA", "dot_op": "0.04",
        "glow_op": "0.02",
    },
}


def gen(c):
    pills = [
        ("Morocco", c["text"], 230, 95),
        ("Software Eng.", c["text"], 340, 120),
        ("Building", c["green"], 475, 90),
        ("Shipping", c["a2"], 580, 90),
    ]
    pills_svg = ""
    for label, color, x, w in pills:
        cx = x + w // 2
        pills_svg += (
            f'      <rect x="{x}" y="225" width="{w}" height="26" rx="13" '
            f'fill="{c["pill_bg"]}" stroke="{c["pill_border"]}" stroke-width="1"/>\n'
            f'      <text x="{cx}" y="242" text-anchor="middle" '
            f"font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"11\" "
            f'fill="{color}">{label}</text>\n'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/>
    </linearGradient>
    <linearGradient id="ng" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{c['a1']}">
        <animate attributeName="stop-color" values="{c['a1']};{c['a2']};{c['a1']}" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="{c['a2']}">
        <animate attributeName="stop-color" values="{c['a2']};{c['a1']};{c['a2']}" dur="6s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>
    <linearGradient id="sh">
      <stop offset="0%" stop-color="{c['a1']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{c['a2']}"/>
      <stop offset="100%" stop-color="{c['a1']}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="dots" width="30" height="30" patternUnits="userSpaceOnUse">
      <circle cx="15" cy="15" r="0.6" fill="{c['dot_color']}" opacity="{c['dot_op']}"/>
    </pattern>
    <clipPath id="rr"><rect width="{W}" height="{H}" rx="10"/></clipPath>
    <clipPath id="lc"><rect x="260" y="125" width="380" height="4"/></clipPath>
  </defs>

  <g clip-path="url(#rr)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>

    <circle cx="180" cy="80" r="140" fill="{c['a1']}" opacity="{c['glow_op']}">
      <animate attributeName="opacity" values="{c['glow_op']};0.06;{c['glow_op']}" dur="8s" repeatCount="indefinite"/>
    </circle>
    <circle cx="720" cy="240" r="140" fill="{c['a2']}" opacity="{c['glow_op']}">
      <animate attributeName="opacity" values="{c['glow_op']};0.05;{c['glow_op']}" dur="10s" repeatCount="indefinite"/>
    </circle>

    <path d="M 25 48 L 25 25 L 48 25" stroke="{c['a1']}" stroke-width="1.5" fill="none" opacity="0.35">
      <animate attributeName="opacity" values="0.25;0.5;0.25" dur="4s" repeatCount="indefinite"/>
    </path>
    <path d="M 875 48 L 875 25 L 852 25" stroke="{c['a2']}" stroke-width="1.5" fill="none" opacity="0.35">
      <animate attributeName="opacity" values="0.35;0.5;0.35" dur="5s" repeatCount="indefinite"/>
    </path>
    <path d="M 25 272 L 25 295 L 48 295" stroke="{c['a2']}" stroke-width="1.5" fill="none" opacity="0.3"/>
    <path d="M 875 272 L 875 295 L 852 295" stroke="{c['a1']}" stroke-width="1.5" fill="none" opacity="0.3"/>

    <rect x="420" y="50" width="60" height="2" rx="1" fill="{c['a1']}" opacity="0.5"/>

    <text x="450" y="110" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="54" font-weight="bold" fill="url(#ng)" letter-spacing="8">CLANKAK</text>

    <g clip-path="url(#lc)">
      <rect x="260" y="126" width="380" height="2" rx="1" fill="{c['dim']}"/>
      <rect x="210" y="126" width="80" height="2" rx="1" fill="url(#sh)">
        <animate attributeName="x" from="210" to="590" dur="2.5s" repeatCount="indefinite"/>
      </rect>
    </g>

    <text x="450" y="158" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="17" fill="{c['a1']}" letter-spacing="5" opacity="0">SOFTWARE ENGINEER<animate attributeName="opacity" from="0" to="1" dur="0.6s" begin="0.3s" fill="freeze"/></text>

    <text x="450" y="190" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="13" fill="{c['muted']}" opacity="0">Building modern mobile &amp; web experiences<animate attributeName="opacity" from="0" to="1" dur="0.6s" begin="0.6s" fill="freeze"/></text>

    <g opacity="0">
      <animate attributeName="opacity" from="0" to="1" dur="0.6s" begin="0.9s" fill="freeze"/>
{pills_svg}    </g>

    <rect y="{H - 4}" width="{W}" height="4" fill="{c['a1']}" opacity="0.12"/>
    <rect y="{H - 4}" width="200" height="4" fill="url(#sh)">
      <animate attributeName="x" from="-200" to="{W}" dur="3s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>"""


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "..")
    for name, theme in THEMES.items():
        path = os.path.join(out_dir, f"{name}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(gen(theme))
        print(f"  wrote {path}")
    print("Done.")

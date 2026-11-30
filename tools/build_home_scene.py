#!/usr/bin/env python3
"""Builds the home cutaway SVG and emits the hotspot/room coordinates that match it.

One source of truth: every object is placed here, so the drawing and the clickable
coordinates can never drift apart. Run with:  python3 tools/build_home_scene.py
"""
import pathlib

W, H = 1200, 700

# palette
INK      = "#14161a"
PAPER    = "#f7f5ef"
WALL     = "#e9e4d8"
WALL_D   = "#d6cebd"
FLOOR    = "#f1eee5"
WOOD     = "#c8a684"
WOOD_D   = "#a5835f"
FABRIC   = "#93a49a"
FABRIC_D = "#76877d"
RUST     = "#b4451f"
GREEN    = "#2f6f4e"
DARK     = "#2b2f36"
SCREEN   = "#1d222a"
GLASS    = "#cfd9d6"
METAL    = "#b8b3a6"

out = []
def add(s): out.append(s)

def rect(x, y, w, h, fill, stroke=INK, sw=1.5, rx=0, opacity=None):
    o = f' opacity="{opacity}"' if opacity else ""
    r = f' rx="{rx}"' if rx else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{r}{o}/>')

def box(x, y, w, h, fill, depth=6, sw=1.5, rx=0):
    """A shape with a slightly offset darker face behind it: cheap, consistent depth."""
    return (f'<g><rect x="{x+depth}" y="{y+depth}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{WALL_D}" stroke="{INK}" stroke-width="{sw}" opacity=".55"/>'
            f'{rect(x, y, w, h, fill, sw=sw, rx=rx)}</g>')

def shadow(cx, cy, rx, ry):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{INK}" opacity=".07"/>'

def label(x, y, text, size=9, anchor="middle", fill="#7b8089", spacing=0.8):
    return (f'<text x="{x}" y="{y}" font-family="ui-monospace, monospace" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{text}</text>')

def plant(x, y, s=1.0):
    """Pot at (x,y) sitting on a surface; leaves fan upward."""
    p = f'<g transform="translate({x},{y}) scale({s})">'
    p += f'<path d="M-13 0 h26 l-4 20 h-18 z" fill="{RUST}" stroke="{INK}" stroke-width="1.4"/>'
    for dx, dy, rot in [(-9, -26, -28), (0, -34, 0), (9, -26, 26), (-5, -18, -14), (6, -18, 12)]:
        p += (f'<path d="M0 0 q {dx*0.6} {dy*0.6} {dx} {dy}" fill="none" stroke="{GREEN}" '
              f'stroke-width="2" transform="rotate({rot})"/>')
        p += (f'<ellipse cx="{dx*0.85}" cy="{dy*0.95}" rx="6" ry="9" fill="{GREEN}" opacity=".85" '
              f'transform="rotate({rot} {dx*0.85} {dy*0.95})"/>')
    return p + "</g>"

# ---------------------------------------------------------------- objects
# each entry: id -> (label, x, y, w, h)  — x,y is top-left of its visual box
OBJ = {}

def obj(name, x, y, w, h):
    OBJ[name] = (x, y, w, h)

add(f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="scene-home-title scene-home-desc" xmlns="http://www.w3.org/2000/svg">')
add('<title id="scene-home-title">A cutaway of an ordinary home</title>')
add('<desc id="scene-home-desc">A house shown in cross-section with five rooms: living room, kitchen, hallway, '
    'a child\'s bedroom and a study. Labelled objects include a television, a router, a voice assistant, an air '
    'conditioner, a fridge, a bin of paperwork, a front door with a camera and a smart lock, a games console, a '
    'tablet, a speaker, a sensor, a laptop, a network drive and a printer.</desc>')

add('''<defs>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#14161a" flood-opacity=".10"/>
  </filter>
  <filter id="paper" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" result="n"/>
    <feColorMatrix in="n" type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="linear" slope="0.035"/></feComponentTransfer>
  </filter>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#e8ecec"/><stop offset="1" stop-color="#f7f5ef"/>
  </linearGradient>
  <linearGradient id="screen" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#2b3340"/><stop offset="1" stop-color="#12161c"/>
  </linearGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#dbe6e3"/><stop offset="1" stop-color="#c3d2ce"/>
  </linearGradient>
  <pattern id="roof" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="10" height="10" fill="#2b2f36"/><line x1="0" y1="0" x2="0" y2="10" stroke="#3b4048" stroke-width="2"/>
  </pattern>
  <pattern id="floor" width="24" height="24" patternUnits="userSpaceOnUse">
    <rect width="24" height="24" fill="#f1eee5"/>
    <path d="M0 24 L24 0" stroke="#e3ddcf" stroke-width="1"/>
  </pattern>
  <filter id="liftblur" x="-30%" y="-60%" width="160%" height="220%">
    <feGaussianBlur stdDeviation="3.2"/>
  </filter>
</defs>''')

# ---------------------------------------------------------------- shell
add(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
add(f'<rect y="640" width="{W}" height="60" fill="#e7e1d3"/>')
add(f'<path d="M0 640 H{W}" stroke="{WALL_D}" stroke-width="2"/>')

# roof
add(f'<path d="M36 132 L600 40 L1164 132 Z" fill="url(#roof)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
add(f'<path d="M36 132 H1164" stroke="{INK}" stroke-width="2.4"/>')
add(f'<rect x="556" y="70" width="30" height="52" fill="{DARK}" stroke="{INK}" stroke-width="1.6"/>')  # chimney

# body
add(f'<rect x="60" y="132" width="1080" height="508" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>')
add(f'<rect x="60" y="132" width="1080" height="508" fill="url(#floor)" opacity=".55"/>')
add(f'<rect x="60" y="620" width="1080" height="20" fill="{WALL}" stroke="{INK}" stroke-width="1.4"/>')

# interior walls (with thickness)
for x in (296, 528, 756, 948):
    add(f'<rect x="{x}" y="132" width="12" height="508" fill="{WALL}" stroke="{INK}" stroke-width="1.4"/>')
    add(f'<rect x="{x}" y="132" width="3" height="508" fill="{WALL_D}" opacity=".8"/>')

# room labels
for x, name in [(178, "LIVING"), (412, "KITCHEN"), (642, "HALL"), (852, "KIDS' ROOM"), (1044, "STUDY")]:
    add(label(x, 158, name, size=9, spacing=2.2, fill="#9a9384"))
    add(f'<path d="M{x-34} 166 H{x+34}" stroke="#d9d2c2" stroke-width="1"/>')

FURN_AT = len(out)   # shadows go in here, behind the furniture
# ---------------------------------------------------------------- LIVING
add(f'<rect x="60" y="600" width="236" height="40" fill="{FLOOR}"/>')
add(shadow(170, 566, 82, 9))

# sofa
add(box(96, 516, 148, 44, FABRIC, depth=7, rx=6))
add(box(96, 486, 148, 34, FABRIC_D, depth=7, rx=6))
add(box(84, 500, 16, 62, FABRIC, depth=6, rx=4))
add(box(240, 500, 16, 62, FABRIC, depth=6, rx=4))
for cx in (130, 208):
    add(f'<rect x="{cx-30}" y="520" width="60" height="34" rx="5" fill="{FABRIC_D}" stroke="{INK}" stroke-width="1.2" opacity=".55"/>')
add(f'<path d="M110 486 v-10 M230 486 v-10" stroke="{INK}" stroke-width="1.4"/>')

# media unit + television
add(box(118, 424, 156, 26, WOOD, depth=6, rx=2))
add(f'<rect x="128" y="450" width="6" height="10" fill="{WOOD_D}" stroke="{INK}" stroke-width="1"/>')
add(f'<rect x="258" y="450" width="6" height="10" fill="{WOOD_D}" stroke="{INK}" stroke-width="1"/>')
add(f'<rect x="136" y="330" width="120" height="76" rx="3" fill="{DARK}" stroke="{INK}" stroke-width="2"/>')
add(f'<rect x="143" y="337" width="106" height="62" rx="2" fill="url(#screen)"/>')
add(f'<path d="M150 388 l26 -18 l18 12 l22 -20 l30 26" stroke="#4c6b63" stroke-width="1.6" fill="none" opacity=".7"/>')
add(f'<rect x="186" y="406" width="20" height="10" fill="{METAL}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<rect x="160" y="416" width="72" height="8" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.2"/>')
obj("tv", 136, 330, 120, 76)

# air conditioning
add(f'<rect x="176" y="196" width="104" height="26" rx="5" fill="#f2f0ea" stroke="{INK}" stroke-width="1.6"/>')
add(f'<path d="M186 214 h84" stroke="{METAL}" stroke-width="2"/>')
add(f'<circle cx="266" cy="203" r="2" fill="{GREEN}"/>')
obj("ac", 176, 196, 104, 26)

# router on the media unit
add(f'<rect x="228" y="404" width="46" height="20" rx="3" fill="{DARK}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<path d="M236 404 l-6 -14 M266 404 l6 -14" stroke="{INK}" stroke-width="1.6"/>')
add(f'<circle cx="238" cy="414" r="1.8" fill="{GREEN}"/><circle cx="246" cy="408" r="1.8" fill="{RUST}"/>')
obj("router", 228, 404, 46, 20)

# voice assistant on a side table
add(box(258, 470, 34, 34, WOOD, depth=5, rx=2))
add(f'<path d="M268 470 v-18 a7 7 0 0 1 14 0 v18 z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<circle cx="275" cy="459" r="1.8" fill="{GREEN}"/>')
obj("assistant", 268, 452, 14, 18)

add(plant(74, 604, 0.85))

# ---------------------------------------------------------------- KITCHEN
add(f'<rect x="308" y="600" width="220" height="40" fill="{FLOOR}"/>')
add(shadow(420, 606, 100, 10))
# base cabinets + worktop
add(box(316, 500, 208, 76, "#dcd6c8", depth=6))
add(f'<rect x="312" y="492" width="216" height="12" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>')
for i in range(4):
    add(f'<rect x="{326+i*50}" y="512" width="42" height="52" rx="2" fill="none" stroke="{INK}" stroke-width="1"/>')
    add(f'<circle cx="{347+i*50}" cy="536" r="2" fill="{INK}"/>')
# sink + tap
add(f'<rect x="336" y="478" width="46" height="18" rx="3" fill="{METAL}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<path d="M356 478 v-16 h14" stroke="{INK}" stroke-width="2" fill="none"/>')
# hob
add(f'<rect x="424" y="480" width="52" height="16" rx="2" fill="{DARK}" stroke="{INK}" stroke-width="1.2"/>')
for bx in (436, 452, 468):
    add(f'<circle cx="{bx}" cy="488" r="3.4" fill="none" stroke="{METAL}" stroke-width="1.2"/>')
# upper cabinets
add(box(316, 250, 96, 58, "#e3ddd0", depth=5))
add(f'<path d="M364 250 v58" stroke="{INK}" stroke-width="1.2"/>')
add(box(424, 250, 100, 58, "#e3ddd0", depth=5))
add(f'<path d="M474 250 v58" stroke="{INK}" stroke-width="1.2"/>')
# fridge
add(box(316, 322, 84, 158, "#eae5d9", depth=7, rx=3))
add(f'<path d="M316 402 h84" stroke="{INK}" stroke-width="1.6"/>')
add(f'<rect x="330" y="340" width="4" height="34" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1"/>')
add(f'<rect x="330" y="418" width="4" height="26" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1"/>')
obj("fridge", 316, 322, 84, 158)

# bin with paperwork
add(shadow(500, 604, 30, 7))
add(f'<path d="M474 560 h52 l-5 62 h-42 z" fill="#8d9a92" stroke="{INK}" stroke-width="1.6"/>')
add(f'<path d="M470 552 h60 v9 h-60 z" fill="{WALL_D}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<path d="M482 566 l10 12 M496 562 l12 14 M486 584 h20" stroke="{PAPER}" stroke-width="2.4"/>')
obj("bills", 470, 552, 60, 70)

add(f'<rect x="440" y="196" width="46" height="40" rx="3" fill="#f0ede6" stroke="{INK}" stroke-width="1.4"/>')
add(f'<path d="M448 208 h30 M448 218 h20" stroke="{METAL}" stroke-width="1.6"/>')

# ---------------------------------------------------------------- HALL
add(f'<rect x="536" y="600" width="220" height="40" fill="{FLOOR}"/>')
# front door
add(box(600, 452, 112, 176, "#b9805a", depth=7, rx=3))
add(f'<rect x="612" y="470" width="88" height="60" rx="2" fill="none" stroke="{INK}" stroke-width="1.2"/>')
add(f'<rect x="612" y="544" width="88" height="62" rx="2" fill="none" stroke="{INK}" stroke-width="1.2"/>')
add(f'<circle cx="694" cy="542" r="3.4" fill="{DARK}" stroke="{INK}" stroke-width="1"/>')
add(f'<rect x="618" y="524" width="34" height="6" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<path d="M596 632 h120" stroke="{INK}" stroke-width="2"/>')
# smart lock
add(f'<rect x="670" y="492" width="16" height="30" rx="3" fill="{DARK}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<circle cx="678" cy="500" r="2" fill="{GREEN}"/>')
obj("lock", 670, 492, 16, 30)
# doorbell + camera
add(f'<rect x="576" y="486" width="18" height="30" rx="3" fill="#f0ede6" stroke="{INK}" stroke-width="1.4"/>')
add(f'<circle cx="585" cy="495" r="3" fill="{DARK}"/>')
obj("doorbell", 576, 486, 18, 30)
add(f'<rect x="572" y="420" width="40" height="16" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<path d="M604 420 l6 -8" stroke="{INK}" stroke-width="1.6"/>')
add(f'<circle cx="580" cy="428" r="3.4" fill="{DARK}"/>')
obj("camera", 572, 412, 46, 24)

# coat hooks and coats
add(f'<path d="M700 380 h56" stroke="{INK}" stroke-width="2.4"/>')
for hx, col in [(710, RUST), (734, GREEN)]:
    add(f'<path d="M{hx} 380 v6" stroke="{INK}" stroke-width="1.6"/>')
    add(f'<path d="M{hx-9} 386 h18 l-4 46 h-10 z" fill="{col}" stroke="{INK}" stroke-width="1.2" opacity=".9"/>')

# zigbee hub on a shelf
add(box(700, 464, 44, 10, WOOD, depth=4, rx=1))
add(f'<rect x="708" y="440" width="28" height="24" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<path d="M716 440 v-10 M728 440 v-10" stroke="{INK}" stroke-width="1.4"/>')
add(f'<circle cx="722" cy="452" r="1.8" fill="{GREEN}"/>')
obj("hub", 708, 430, 28, 34)

# parcels by the door
add(box(714, 596, 44, 34, "#c9a887", depth=5))
add(f'<path d="M736 596 v34" stroke="{INK}" stroke-width="1.2"/>')
add(box(760, 606, 30, 24, "#d3b294", depth=5))

# ---------------------------------------------------------------- KIDS
add(f'<rect x="764" y="600" width="184" height="40" fill="{FLOOR}"/>')
add(shadow(850, 598, 70, 8))
# bed
add(box(776, 540, 150, 56, "#d9cfc0", depth=6, rx=3))
add(box(776, 520, 34, 76, "#c9bfae", depth=6, rx=3))
add(f'<rect x="816" y="532" width="44" height="26" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<path d="M812 566 h108" stroke="{INK}" stroke-width="1.4"/>')
# console + telly
add(box(790, 424, 110, 20, WOOD, depth=5))
add(f'<rect x="800" y="352" width="92" height="60" rx="2" fill="{DARK}" stroke="{INK}" stroke-width="1.8"/>')
add(f'<rect x="806" y="358" width="80" height="48" rx="2" fill="url(#screen)"/>')
add(f'<rect x="830" y="412" width="32" height="10" fill="{METAL}" stroke="{INK}" stroke-width="1.2"/>')
obj("console", 800, 352, 92, 60)
# speaker
add(f'<path d="M866 470 c0 -14 7 -22 15 -22 s15 8 15 22 v14 h-30 z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<circle cx="881" cy="462" r="1.8" fill="{GREEN}"/>')
obj("speaker", 866, 448, 30, 36)
# tablet on the bed
add(f'<rect x="884" y="536" width="40" height="28" rx="3" fill="{DARK}" stroke="{INK}" stroke-width="1.2" transform="rotate(-6 904 550)"/>')
obj("tablet", 884, 536, 40, 28)
# sensor
add(f'<rect x="928" y="330" width="14" height="18" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<circle cx="935" cy="338" r="1.8" fill="{RUST}"/>')
obj("sensor", 928, 330, 14, 18)
# toy box
add(box(900, 578, 42, 28, "#c2b7a4", depth=5))

# ---------------------------------------------------------------- STUDY
add(f'<rect x="956" y="600" width="184" height="40" fill="{FLOOR}"/>')
add(shadow(1044, 604, 78, 8))
# desk
add(f'<rect x="968" y="486" width="164" height="10" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>')
add(f'<rect x="976" y="496" width="7" height="46" fill="{WOOD_D}" stroke="{INK}" stroke-width="1"/>')
add(f'<rect x="1112" y="496" width="7" height="46" fill="{WOOD_D}" stroke="{INK}" stroke-width="1"/>')
# laptop
add(f'<path d="M1002 434 h74 v40 h-74 z" fill="{DARK}" stroke="{INK}" stroke-width="1.6"/>')
add(f'<path d="M1008 440 h62 v28 h-62 z" fill="url(#screen)"/>')
add(f'<path d="M992 474 h94 l-6 10 h-82 z" fill="{METAL}" stroke="{INK}" stroke-width="1.4"/>')
obj("laptop", 992, 434, 94, 50)
# monitor on the desk? keep laptop only
# chair
add(f'<rect x="1024" y="500" width="52" height="10" rx="4" fill="{FABRIC}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<path d="M1050 510 v18 M1038 528 h24" stroke="{INK}" stroke-width="2"/>')
# NAS on wall shelf
add(box(1088, 392, 52, 8, WOOD, depth=4, rx=1))
add(f'<rect x="1098" y="340" width="30" height="52" rx="3" fill="{DARK}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<path d="M1104 352 h18 M1104 362 h18 M1104 372 h18" stroke="{GREEN}" stroke-width="1.6"/>')
obj("nas", 1098, 340, 30, 52)
# printer on a side table
add(box(972, 556, 66, 44, "#e6e1d5", depth=5))
add(f'<rect x="980" y="540" width="50" height="16" rx="2" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
add(f'<rect x="996" y="560" width="18" height="4" fill="{METAL}" stroke="none"/>')
obj("printer", 972, 540, 66, 60)
add(plant(1124, 604, 0.7))

# ---------------------------------------------------------------- click targets
# object id -> (accessible label, issue url or None, device url or None)
LINKS = {
 "tv":       ("The television that watches back", "home/issues/smart-tv-watching-back/", "devices/smart-tv/"),
 "router":   ("The router nobody has logged into", "home/issues/router-never-configured/", "devices/wifi-router/"),
 "camera":   ("The camera by the door", "home/issues/camera-default-password/", "devices/cameras/"),
 "doorbell": ("The doorbell", None, "devices/cameras/"),
 "nas":      ("The network drive open to the internet", "home/issues/nas-exposed-to-internet/", "devices/network-drive/"),
 "laptop":   ("The work laptop on the home network", "home/issues/work-laptop-on-home-network/", "devices/laptop/"),
 "speaker":  ("The microphone in the bedroom", "home/issues/voice-assistant-in-bedroom/", "devices/voice-assistants/"),
 "assistant":("The voice assistant", None, "devices/voice-assistants/"),
 "bills":    ("Bank statements in the recycling", "home/issues/paper-trail-in-the-bin/", None),
 "ac":       ("Air conditioning", None, "devices/air-conditioning/"),
 "fridge":   ("The smart fridge", None, "devices/smart-appliances/"),
 "lock":     ("The smart lock", None, "devices/smart-locks/"),
 "hub":      ("The Zigbee hub", None, "devices/mesh-radios/"),
 "console":  ("The games console", None, "devices/game-consoles/"),
 "tablet":   ("The tablet", None, "devices/phones/"),
 "sensor":   ("The temperature sensor", None, "devices/environment-sensors/"),
 "printer":  ("The printer", None, "devices/printers/"),
}

add('<g class="hit-layer">')
for name, (lab, issue, device) in LINKS.items():
    x, y, w, h = OBJ[name]
    pad = 5
    href = issue or device
    P = '{{ site.Home.RelPermalink }}'   # resolved by Hugo at build time
    di = (P + issue) if issue else ""
    dd = (P + device) if device else ""
    add(f'<a class="hot" href="{P}{href}" data-obj="{name}" data-issue="{di}" data-device="{dd}" '
        f'aria-label="{lab}"><title>{lab}</title>'
        f'<rect class="halo" x="{x-pad}" y="{y-pad}" width="{w+pad*2}" height="{h+pad*2}" rx="7"/></a>')
add('</g>')

lift = ['<g class="lift-layer" filter="url(#liftblur)">']
for _n in LINKS:
    _x, _y, _w, _h = OBJ[_n]
    lift.append(f'<rect class="lift" data-obj="{_n}" x="{_x-3}" y="{_y+_h-5}" width="{_w+6}" height="12" rx="6"/>')
lift.append('</g>')
out.insert(FURN_AT, "\n".join(lift))

add('</svg>')

svg = "\n".join(out)
path = pathlib.Path("/root/infosec-kb-live/layouts/partials/scene-home.html")
path.write_text("{{- /* Generated by tools/build_home_scene.py — edit the script, not this file. */ -}}\n" + svg)
print(f"wrote {path} ({len(svg)} bytes)")

# ---------------------------------------------------------------- coordinates
def pct(v, total): return round(v / total * 100, 1)

print("\n# hotspots (issues)")
ISSUES = [("router-never-configured","router"), ("smart-tv-watching-back","tv"),
          ("camera-default-password","camera"), ("nas-exposed-to-internet","nas"),
          ("work-laptop-on-home-network","laptop"), ("voice-assistant-in-bedroom","speaker"),
          ("paper-trail-in-the-bin","bills")]
for slug, key in ISSUES:
    x, y, w, h = OBJ[key]
    print(f'  - slug: "{slug}"\n    target: "{key}"\n    x: {pct(x + w/2, W)}\n    y: {pct(y + h/2, H)}')

print("\n# rooms")
ROOMS = [("Living room", 60, 170, 236, 470, ["tv","assistant","router","ac"]),
         ("Kitchen", 308, 180, 220, 460, ["fridge","bills"]),
         ("Hall", 536, 380, 220, 260, ["camera","lock","hub"]),
         ("Kids' room", 764, 300, 184, 340, ["console","speaker","tablet","sensor"]),
         ("Study", 956, 320, 184, 320, ["nas","laptop","printer"])]
LABEL = {"tv":"Smart TV","assistant":"Voice assistant","router":"Router","ac":"Air conditioning",
         "fridge":"Smart fridge","bills":"Bills in the bin","camera":"Door camera","lock":"Smart lock",
         "hub":"Hub","console":"Games console","speaker":"Voice assistant","tablet":"Tablet",
         "sensor":"Sensor","nas":"Network drive","laptop":"Work laptop","printer":"Printer"}
URL = {"tv":"devices/smart-tv/","assistant":"devices/voice-assistants/","router":"devices/wifi-router/",
       "ac":"devices/air-conditioning/","fridge":"devices/smart-appliances/",
       "bills":"home/issues/paper-trail-in-the-bin/","camera":"devices/cameras/",
       "lock":"devices/smart-locks/","hub":"devices/mesh-radios/","console":"devices/game-consoles/",
       "speaker":"devices/voice-assistants/","tablet":"devices/phones/","sensor":"devices/environment-sensors/",
       "nas":"devices/network-drive/","laptop":"devices/laptop/","printer":"devices/printers/"}
for name, x, y, w, h, items in ROOMS:
    print(f'  - name: "{name}"\n    box: [{x}, {y}, {w}, {h}]')
    print(f'    items:')
    for k in items:
        ox, oy, ow, oh = OBJ[k]
        print(f'      - label: "{LABEL[k]}"\n        url: "{URL[k]}"\n        x: {pct(ox+ow/2, W)}\n        y: {pct(oy+oh/2, H)}')

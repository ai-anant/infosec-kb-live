#!/usr/bin/env python3
"""Builds the office floor plan SVG and emits hotspot/room coordinates that match it."""
import pathlib

W, H = 1200, 700
INK, PAPER = "#14161a", "#f7f5ef"
FLOOR_A, FLOOR_B = "#f1eee5", "#eae5d8"
FLOOR_C, FLOOR_D = "#eceee7", "#f2efe7"
WALL, WALL_D = "#e9e4d8", "#cfc7b6"
WOOD, WOOD_D = "#c8a684", "#a5835f"
METAL, GLASS = "#b8b3a6", "#cfd9d6"
GREEN, RUST, DARK = "#2f6f4e", "#b4451f", "#2b2f36"
FABRIC = "#93a49a"

out = []
def add(s): out.append(s)

def rect(x, y, w, h, fill, stroke=INK, sw=1.4, rx=0, opacity=None, dash=None):
    o = f' opacity="{opacity}"' if opacity else ""
    r = f' rx="{rx}"' if rx else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{r}{o}{d}/>')

def line(x1, y1, x2, y2, stroke=INK, sw=1.4, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>'

def label(x, y, t, size=9, anchor="start", fill="#8f8878", spacing=1.8):
    return (f'<text x="{x}" y="{y}" font-family="ui-monospace, monospace" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{t}</text>')

def desk(x, y, w=140, h=44, monitor="top"):
    s = [rect(x, y, w, h, WOOD, sw=1.5, rx=2)]
    if monitor == "top":
        s.append(rect(x + w/2 - 26, y + 4, 52, 8, DARK, sw=1))
    else:
        s.append(rect(x + w/2 - 26, y + h - 12, 52, 8, DARK, sw=1))
    return "".join(s)

def chair(cx, cy, r=13):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{FABRIC}" stroke="{INK}" stroke-width="1.3"/>'
            f'<path d="M{cx-r*0.7} {cy-r*0.7} a {r*0.7} {r*0.7} 0 0 1 {r*1.4} 0" fill="none" '
            f'stroke="{INK}" stroke-width="1.3"/>')

def plant(x, y, s=1.0):
    p = f'<g transform="translate({x},{y}) scale({s})">'
    p += f'<circle r="13" fill="{GREEN}" opacity=".22"/>'
    for dx, dy, r in [(-6, -4, 7), (5, -6, 8), (0, 4, 7), (-2, -10, 5), (9, 2, 6)]:
        p += f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="{GREEN}" opacity=".8" stroke="{INK}" stroke-width=".8"/>'
    return p + "</g>"

def door(x, y, w, orient="h", swing=1):
    """A gap in a wall, a door leaf, and the swing arc."""
    s = []
    if orient == "h":
        s.append(rect(x, y - 7, w, 14, PAPER, stroke="none"))
        s.append(line(x, y, x, y + swing * w, INK, 2))
        s.append(f'<path d="M{x + w} {y} A {w} {w} 0 0 {1 if swing > 0 else 0} {x} {y + swing * w}" '
                 f'fill="none" stroke="{INK}" stroke-width=".9" stroke-dasharray="3 3"/>')
    else:
        s.append(rect(x - 7, y, 14, w, PAPER, stroke="none"))
        s.append(line(x, y, x + swing * w, y, INK, 2))
        s.append(f'<path d="M{x} {y + w} A {w} {w} 0 0 {0 if swing > 0 else 1} {x + swing * w} {y}" '
                 f'fill="none" stroke="{INK}" stroke-width=".9" stroke-dasharray="3 3"/>')
    return "".join(s)

OBJ = {}
def obj(name, x, y, w, h): OBJ[name] = (x, y, w, h)

add(f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="scene-office-title scene-office-desc" xmlns="http://www.w3.org/2000/svg">')
add('<title id="scene-office-title">A floor plan of an ordinary office</title>')
add('<desc id="scene-office-desc">An architectural plan of one office floor: an open plan desk area, a small server '
    'room with a rack and a network appliance shelf, a meeting room, a print room, and a reception with a badge '
    'reader and a guest Wi-Fi sign.</desc>')
add('''<defs>
  <pattern id="poch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="8" height="8" fill="#2b2f36"/><line x1="0" y1="0" x2="0" y2="8" stroke="#3d434c" stroke-width="2"/>
  </pattern>
  <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
    <path d="M20 0 H0 V20" fill="none" stroke="#e2dccd" stroke-width=".8"/>
  </pattern>
  <filter id="drop" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="1.5" stdDeviation="2.2" flood-color="#14161a" flood-opacity=".12"/>
  </filter>
  <filter id="liftblur" x="-30%" y="-60%" width="160%" height="220%">
    <feGaussianBlur stdDeviation="3.2"/>
  </filter>
</defs>''')

add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
add(f'<rect x="70" y="90" width="1060" height="520" fill="url(#grid)" opacity=".5"/>')

# floor fills per room
add(rect(77, 97, 616, 506, FLOOR_A, stroke="none"))
add(rect(707, 97, 416, 196, FLOOR_B, stroke="none"))
add(rect(707, 307, 416, 116, FLOOR_C, stroke="none"))
add(rect(707, 437, 416, 166, FLOOR_D, stroke="none"))
add(rect(77, 447, 196, 156, "#e7e4dc", stroke="none"))

# walls
add(rect(70, 90, 1060, 520, "none", sw=14))
add(line(700, 90, 700, 610, INK, 12))
add(line(700, 300, 1130, 300, INK, 10))
add(line(700, 430, 1130, 430, INK, 10))
add(line(70, 440, 280, 440, INK, 10))
add(line(280, 440, 280, 610, INK, 10))

# wall poché accents

# windows on the top wall
for x in (300, 470, 900, 1040):
    add(rect(x, 86, 100, 8, GLASS, sw=1.2))
    add(line(x + 50, 86, x + 50, 94, INK, 1))

# doors
add(door(770, 300, 54, "h", 1))
add(door(770, 430, 54, "h", 1))
add(door(280, 520, 54, "v", 1))
add(door(700, 180, 54, "v", 1))
add(rect(900, 604, 66, 12, PAPER, stroke="none"))
add(f'<path d="M900 610 A 66 66 0 0 0 966 544" fill="none" stroke="{INK}" stroke-width=".9" stroke-dasharray="3 3"/>')
add(line(900, 610, 900, 544, INK, 2))

# room labels
add(label(96, 118, "OPEN PLAN"))
add(label(96, 466, "SERVER"))
add(label(722, 118, "MEETING"))
add(label(722, 326, "PRINT"))
add(label(722, 456, "RECEPTION"))

FURN_AT = len(out)   # shadows go in here, behind the furniture
# ---------------------------------------------------------------- open plan
for pod_x in (120, 320, 520):
    add(desk(pod_x, 150, 150, 46, "top"))
    add(desk(pod_x, 208, 150, 46, "bottom"))
    add(chair(pod_x + 75, 138))
    add(chair(pod_x + 75, 266))
    add(f'<rect x="{pod_x+18}" y="{172}" width="114" height="60" rx="4" fill="none" stroke="{INK}" '
        f'stroke-width="1" stroke-dasharray="2 4" opacity=".45"/>')
for pod_x in (120, 320):
    add(desk(pod_x, 330, 150, 46, "top"))
    add(desk(pod_x, 388, 150, 46, "bottom"))
    add(chair(pod_x + 75, 318))
    add(chair(pod_x + 75, 446))

# cables, in plan: a light squiggle between desks
add(f'<path d="M270 250 c 14 8, 26 -8, 40 2 s 10 18, 22 14" fill="none" stroke="{METAL}" '
    f'stroke-width="1.4" stroke-dasharray="4 3"/>')
add(plant(650, 470, 1.1))
add(plant(96, 500, .9))
obj("laptops", 160, 150, 70, 46)

# ---------------------------------------------------------------- meeting
add(f'<ellipse cx="920" cy="196" rx="118" ry="52" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>')
for cx, cy in [(830, 150), (920, 140), (1010, 150), (830, 242), (920, 252), (1010, 242)]:
    add(chair(cx, cy, 12))
add(rect(860, 104, 120, 9, DARK, sw=1.2))
add(f'<text x="920" y="111" font-family="ui-monospace, monospace" font-size="6" fill="{PAPER}" '
    f'text-anchor="middle" letter-spacing="1">DISPLAY</text>')
obj("roomsystem", 860, 104, 120, 9)
add(rect(1074, 118, 34, 96, "#f2f0e9", sw=1.4))
add(f'<path d="M1082 134 h18 M1082 146 h14 M1082 158 h18" stroke="{METAL}" stroke-width="1.4"/>')
obj("whiteboard", 1074, 118, 34, 96)

# ---------------------------------------------------------------- print
add(rect(790, 330, 92, 72, "#e6e1d5", sw=1.5, rx=2))
add(rect(802, 322, 68, 10, PAPER, sw=1.2))
add(line(802, 366, 870, 366, INK, 1.2))
add(f'<rect x="812" y="374" width="48" height="14" rx="2" fill="{DARK}" stroke="{INK}" stroke-width="1"/>')
obj("mfp", 790, 322, 92, 80)
add(rect(930, 348, 52, 54, "#dcd7ca", sw=1.4, rx=2))
add(f'<path d="M942 362 h28 M942 372 h28" stroke="{METAL}" stroke-width="1.4"/>')
add(rect(1014, 366, 64, 42, "#c8a684", sw=1.4))
add(line(1046, 366, 1046, 408, INK, 1.2))

# ---------------------------------------------------------------- reception
add(rect(830, 520, 200, 52, WOOD, sw=1.5, rx=3))
add(rect(1000, 470, 34, 102, WOOD, sw=1.5, rx=3))
add(chair(930, 590, 12))
add(rect(760, 552, 92, 34, FABRIC, sw=1.3, rx=4))
add(f'<path d="M776 552 v34 M800 552 v34" stroke="{INK}" stroke-width="1"/>')
add(plant(1120, 570, 1.0))
# badge reader on the wall beside the entrance
add(rect(742, 470, 16, 30, "#f2f0e9", sw=1.3, rx=2))
add(f'<rect x="747" y="478" width="6" height="10" rx="1" fill="{GREEN}"/>')
obj("badge", 742, 470, 16, 30)
# guest wi-fi sign
add(rect(1058, 462, 52, 44, "#f4f2ec", sw=1.4, rx=2))
add(f'<path d="M1070 486 a 22 22 0 0 1 28 0" fill="none" stroke="{INK}" stroke-width="1.4"/>')
add(f'<path d="M1076 478 a 34 34 0 0 1 16 0" fill="none" stroke="{INK}" stroke-width="1.4"/>')
add(f'<circle cx="1084" cy="492" r="2.4" fill="{INK}"/>')
obj("wifi", 1058, 462, 52, 44)

# ---------------------------------------------------------------- server room
add(rect(96, 468, 62, 104, "#e6e1d5", sw=1.6, rx=2))
for i in range(5):
    add(line(104, 486 + i * 18, 150, 486 + i * 18, INK, 1))
    add(f'<circle cx="146" cy="{482 + i*18}" r="1.6" fill="{GREEN}"/>')
obj("servers", 96, 468, 62, 104)

for (bx, by, tag) in [(170, 468, "FW"), (222, 468, "IPS"), (170, 514, "GW"), (222, 514, "VPN")]:
    add(rect(bx, by, 44, 32, "#dcd7ca", sw=1.4, rx=2))
    add(f'<text x="{bx+22}" y="{by+21}" font-family="ui-monospace, monospace" font-size="8" '
        f'fill="{INK}" text-anchor="middle" letter-spacing="1">{tag}</text>')
    add(f'<circle cx="{bx+36}" cy="{by+8}" r="1.6" fill="{GREEN}"/>')
obj("fw", 170, 468, 44, 32); obj("ips", 222, 468, 44, 32)
obj("gw", 170, 514, 44, 32);  obj("vpn", 222, 514, 44, 32)

# ---------------------------------------------------------------- furniture bits
add(rect(600, 96, 80, 10, "#e6e1d5", sw=1))            # noticeboard
add(f'<path d="M610 101 h30 M610 104 h20" stroke="{METAL}" stroke-width="1"/>')

# north arrow + note
add(f'<g transform="translate(1112,660)"><path d="M0 18 L-7 0 L0 5 L7 0 Z" fill="{INK}"/>'
    f'<text x="0" y="32" font-family="ui-monospace, monospace" font-size="8" fill="#8f8878" '
    f'text-anchor="middle" letter-spacing="1.5">N</text></g>')
add(label(70, 668, "NOT TO SCALE · ONE FLOOR · TWO ROOMS WITH A LOCK", size=8, spacing=1.4))

# ---------------------------------------------------------------- click targets
LINKS = {
 "servers":    ("Management panels reachable from the internet", "office/issues/exposed-admin-panels/", "devices/servers/"),
 "vpn":        ("VPN access without a second factor", "office/issues/vpn-without-mfa/", "devices/remote-access/"),
 "fw":         ("The firewall", None, "devices/firewall/"),
 "ips":        ("The intrusion prevention system", None, "devices/ids-ips/"),
 "gw":         ("The web gateway", None, "devices/web-gateway/"),
 "badge":      ("Badges that can be copied in seconds", "office/issues/badge-cloning/", "devices/smart-locks/"),
 "mfp":        ("The printer that knows your domain password", "office/issues/mfp-default-admin/", "devices/printers/"),
 "wifi":       ("The guest Wi-Fi password on the whiteboard", "office/issues/guest-wifi-password/", "devices/wifi-router/"),
 "laptops":    ("Screens that stay unlocked", "office/issues/unlocked-screens/", "devices/laptop/"),
 "roomsystem": ("The meeting room system", None, "devices/meeting-rooms/"),
 "whiteboard": ("The whiteboard", "office/issues/unlocked-screens/", None),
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
path = pathlib.Path("/root/infosec-kb-live/layouts/partials/scene-office.html")
path.write_text("{{- /* Generated by tools/build_office_scene.py — edit the script, not this file. */ -}}\n" + svg)
print(f"wrote {path} ({len(svg)} bytes)")

def pct(v, total): return round(v / total * 100, 1)
def centre(k):
    x, y, w, h = OBJ[k]; return pct(x + w/2, W), pct(y + h/2, H)

print("\n# hotspots")
for slug, key in [("vpn-without-mfa","vpn"), ("exposed-admin-panels","servers"),
                  ("badge-cloning","badge"), ("mfp-default-admin","mfp"),
                  ("guest-wifi-password","wifi"), ("unlocked-screens","laptops")]:
    x, y = centre(key)
    print(f'  - slug: "{slug}"\n    target: "{key}"\n    x: {x}\n    y: {y}')

print("\n# rooms")
ROOMS = [("The desks", 90, 110, 590, 330, ["laptops"]),
         ("Server room", 76, 440, 200, 160, ["servers","fw","ips","gw","vpn"]),
         ("Meeting room", 714, 100, 410, 194, ["roomsystem","whiteboard"]),
         ("Print and reception", 714, 310, 410, 296, ["mfp","badge","wifi"])]
LAB = {"laptops":"Laptops","servers":"Servers","fw":"Firewall","ips":"IDS / IPS","gw":"Web gateway",
       "vpn":"VPN","roomsystem":"Room system","whiteboard":"Whiteboard","mfp":"Printer",
       "badge":"Badge reader","wifi":"Guest Wi-Fi sign"}
URL = {"laptops":"devices/laptop","servers":"devices/servers","fw":"devices/firewall",
       "ips":"devices/ids-ips","gw":"devices/web-gateway","vpn":"devices/remote-access",
       "roomsystem":"devices/meeting-rooms","whiteboard":"office/issues/unlocked-screens",
       "mfp":"devices/printers","badge":"devices/smart-locks","wifi":"office/issues/guest-wifi-password"}
for name, x, y, w, h, items in ROOMS:
    print(f'  - name: "{name}"\n    box: [{x}, {y}, {w}, {h}]\n    items:')
    for k in items:
        px, py = centre(k)
        print(f'      - label: "{LAB[k]}"\n        url: "{URL[k]}"\n        x: {px}\n        y: {py}')

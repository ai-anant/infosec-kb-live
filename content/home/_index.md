---
title: "The home"
env: "home"
kind: "environment"
lede: "A router from the ISP, a camera by the door, a child's tablet, a laptop that belongs to work. Seven things in an ordinary house that are worth understanding, drawn where they actually sit."
scene: "scene-home.html"
scene_caption: "A cutaway of an ordinary house. Numbered dots are the things worth knowing about."
hotspots:
  - slug: "router-never-configured"
    x: 18.8
    y: 77.9
  - slug: "smart-tv-watching-back"
    x: 12.6
    y: 46.4
  - slug: "camera-default-password"
    x: 51.7
    y: 58.4
  - slug: "nas-exposed-to-internet"
    x: 91.1
    y: 44.0
  - slug: "work-laptop-on-home-network"
    x: 85.6
    y: 62.4
  - slug: "voice-assistant-in-bedroom"
    x: 71.4
    y: 59.6
  - slug: "paper-trail-in-the-bin"
    x: 29.2
    y: 90.0

# Second tier: zoom a room and show the devices in it.
# box is [x, y, w, h] in the 1200x700 drawing; items are percentages of the whole canvas.
rooms:
  - name: "Living room"
    box: [80, 240, 200, 365]
    note: "the screen everyone shares"
    items:
      - label: "Smart TV"
        url: "devices/smart-tv/"
        x: 12.6
        y: 46.4
      - label: "Voice assistant"
        url: "devices/voice-assistants/"
        x: 20.1
        y: 60.7
      - label: "Router"
        url: "devices/wifi-router/"
        x: 19.7
        y: 79.0
      - label: "Air conditioning"
        url: "devices/air-conditioning/"
        x: 20.1
        y: 37.0
  - name: "Kitchen"
    box: [295, 285, 215, 370]
    note: "appliances that outlive their software"
    items:
      - label: "Smart fridge"
        url: "devices/smart-appliances/"
        x: 29.5
        y: 47.1
      - label: "Bills in the bin"
        url: "home/issues/paper-trail-in-the-bin/"
        x: 27.5
        y: 85.7
  - name: "Hall"
    box: [535, 380, 230, 280]
    note: "the way in"
    items:
      - label: "Door camera"
        url: "devices/cameras/"
        x: 51.8
        y: 58.4
      - label: "Smart lock"
        url: "devices/smart-locks/"
        x: 55.6
        y: 73.6
      - label: "Hub"
        url: "devices/mesh-radios/"
        x: 58.8
        y: 55.9
  - name: "Kids' room"
    box: [775, 285, 190, 320]
    note: "the devices with the least oversight"
    items:
      - label: "Games console"
        url: "devices/game-consoles/"
        x: 70.1
        y: 46.6
      - label: "Voice assistant"
        url: "devices/voice-assistants/"
        x: 71.4
        y: 60.9
      - label: "Tablet"
        url: "devices/phones/"
        x: 75.3
        y: 58.9
      - label: "Sensor"
        url: "devices/environment-sensors/"
        x: 77.1
        y: 45.7
  - name: "Study"
    box: [965, 290, 175, 300]
    note: "work, storage, paper"
    items:
      - label: "Network drive"
        url: "devices/network-drive/"
        x: 91.9
        y: 48.3
      - label: "Work laptop"
        url: "devices/laptop/"
        x: 85.6
        y: 62.6
      - label: "Printer"
        url: "devices/printers/"
        x: 85.3
        y: 80.6

stats:
  - n: "07"
    k: "issues in this section"
  - n: "03"
    k: "high severity"
  - n: "05"
    k: "free to fix"
  - n: "40 min"
    k: "to close the top three"
threat_gist: |
  Nothing here is targeted at you personally. Almost everything that happens to a home network
  is automated: software sweeping whole ranges of the internet for a camera still on the password
  from the box, a router with a known bug, a network drive with no password at all. Nobody chose
  your house. A scanner found it.

  The second half is not technical at all. A message about a parcel, a bill, a bank — sent to
  one email address that happens to be the master key for everything else you own.
top_issues:
  - "router-never-configured"
  - "camera-default-password"
  - "nas-exposed-to-internet"
red_blue:
  - attack: "A camera or router that answers the internet on the password from the box."
    defence: "No inbound exposure, changed credentials, and smart devices on their own network."
  - attack: "One password reused across email, banking and shopping, exposed years ago in a breach nobody recalls."
    defence: "A password manager for everything, and a second factor on the account that can reset the rest."
  - attack: "A work laptop sharing a flat network with the camera, the console and the child's tablet."
    defence: "A guest or IoT segment the work device cannot reach in either direction."
  - attack: "A message about a parcel, a bill or a bank that ends on a page asking for card details."
    defence: "Check the domain, not the display name; never enter card details from a link."
---

Most homes are not badly run. They accumulated. A router arrived with the connection, a camera
came as a gift, a tablet was handed down, work sent a laptop. Each decision was reasonable in
isolation and nobody was ever asked to think about the whole picture, because there was no
picture until now.

This page is the picture. Seven items, drawn where they sit, each with a page of its own: what the
thing is, why it matters in a house, how it actually gets used against people, and what to do.

Zoom into a room for the second tier: the devices inside it, including the ones that never got a
number because they are not a problem on their own. Start with the router if you start anywhere.
It is the front door for everything else on this page, and it is almost always the thing nobody
has opened.

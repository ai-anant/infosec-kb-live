---
title: "The home"
env: "home"
kind: "environment"
lede: "A router from the ISP, a camera by the door, a child's tablet, a laptop that belongs to work. Seven things in an ordinary house that are worth understanding, drawn where they actually sit."
scene: "scene-home.html"
scene_caption: "A cutaway of an ordinary house. Numbered dots are the things worth knowing about."
hotspots:
  - slug: "router-never-configured"
    target: "router"
    x: 20.9
    y: 59.1
  - slug: "smart-tv-watching-back"
    target: "tv"
    x: 16.3
    y: 52.6
  - slug: "camera-default-password"
    target: "camera"
    x: 49.6
    y: 60.6
  - slug: "nas-exposed-to-internet"
    target: "nas"
    x: 92.8
    y: 52.3
  - slug: "work-laptop-on-home-network"
    target: "laptop"
    x: 86.6
    y: 65.6
  - slug: "voice-assistant-in-bedroom"
    target: "speaker"
    x: 73.4
    y: 66.6
  - slug: "paper-trail-in-the-bin"
    target: "bills"
    x: 41.7
    y: 83.9

# Second tier: zoom a room and show the devices in it.
# Generated alongside the drawing, so the labels land on the object.
rooms:
  - name: "Living room"
    box: [60, 170, 236, 470]
    items:
      - label: "Smart TV"
        url: "devices/smart-tv/"
        x: 16.3
        y: 52.6
      - label: "Voice assistant"
        url: "devices/voice-assistants/"
        x: 22.9
        y: 65.9
      - label: "Router"
        url: "devices/wifi-router/"
        x: 20.9
        y: 59.1
      - label: "Air conditioning"
        url: "devices/air-conditioning/"
        x: 19.0
        y: 29.9
  - name: "Kitchen"
    box: [308, 180, 220, 460]
    items:
      - label: "Smart fridge"
        url: "devices/smart-appliances/"
        x: 29.8
        y: 57.3
      - label: "Bills in the bin"
        url: "home/issues/paper-trail-in-the-bin/"
        x: 41.7
        y: 83.9
  - name: "Hall"
    box: [536, 380, 220, 260]
    items:
      - label: "Door camera"
        url: "devices/cameras/"
        x: 49.6
        y: 60.6
      - label: "Smart lock"
        url: "devices/smart-locks/"
        x: 56.5
        y: 72.4
      - label: "Hub"
        url: "devices/mesh-radios/"
        x: 60.2
        y: 63.9
  - name: "Kids' room"
    box: [764, 300, 184, 340]
    items:
      - label: "Games console"
        url: "devices/game-consoles/"
        x: 70.5
        y: 54.6
      - label: "Voice assistant"
        url: "devices/voice-assistants/"
        x: 73.4
        y: 66.6
      - label: "Tablet"
        url: "devices/phones/"
        x: 75.3
        y: 78.6
      - label: "Sensor"
        url: "devices/environment-sensors/"
        x: 77.9
        y: 48.4
  - name: "Study"
    box: [956, 320, 184, 320]
    items:
      - label: "Network drive"
        url: "devices/network-drive/"
        x: 92.8
        y: 52.3
      - label: "Work laptop"
        url: "devices/laptop/"
        x: 86.6
        y: 65.6
      - label: "Printer"
        url: "devices/printers/"
        x: 83.8
        y: 81.4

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

---
title: "The office"
env: "office"
kind: "environment"
lede: "Desks, a server room, a printer that remembers everything, a badge reader, and a guest network whose password is written on the wall. Six things in an ordinary floor that are worth understanding."
scene: "scene-office.html"
scene_caption: "A plan view of an ordinary office floor. Numbered dots are the things worth knowing about."
hotspots:
  - slug: "vpn-without-mfa"
    target: "vpn"
    x: 20.3
    y: 75.7
  - slug: "exposed-admin-panels"
    target: "servers"
    x: 10.6
    y: 74.3
  - slug: "badge-cloning"
    target: "badge"
    x: 62.5
    y: 69.3
  - slug: "mfp-default-admin"
    target: "mfp"
    x: 69.7
    y: 51.7
  - slug: "guest-wifi-password"
    target: "wifi"
    x: 90.3
    y: 69.1
  - slug: "unlocked-screens"
    target: "laptops"
    x: 16.2
    y: 24.7

zoom_reset: "Whole floor"
scene_more:
  label: "Level three: open the cupboard →"
  url: "office/the-edge/"
# Second tier: zoom a room and show the devices in it.
# Generated alongside the drawing, so the dots always land on the object.
# Second tier: zoom a room and show the devices in it.
# Generated alongside the drawing, so the dots always land on the object.
# Second tier: zoom a room and show the devices in it.
# Generated alongside the drawing, so the labels land on the object.
rooms:
  - name: "The desks"
    box: [90, 110, 590, 330]
    items:
      - label: "Laptops"
        url: "devices/laptop"
        x: 16.2
        y: 24.7
  - name: "Server room"
    box: [76, 440, 200, 160]
    items:
      - label: "Servers"
        url: "devices/servers"
        x: 10.6
        y: 74.3
      - label: "Firewall"
        url: "devices/firewall"
        x: 16.0
        y: 69.1
      - label: "IDS / IPS"
        url: "devices/ids-ips"
        x: 20.3
        y: 69.1
      - label: "Web gateway"
        url: "devices/web-gateway"
        x: 16.0
        y: 75.7
      - label: "VPN"
        url: "devices/remote-access"
        x: 20.3
        y: 75.7
  - name: "Meeting room"
    box: [714, 100, 410, 194]
    items:
      - label: "Room system"
        url: "devices/meeting-rooms"
        x: 76.7
        y: 15.5
      - label: "Whiteboard"
        url: "office/issues/unlocked-screens"
        x: 90.9
        y: 23.7
  - name: "Print and reception"
    box: [714, 310, 410, 296]
    items:
      - label: "Printer"
        url: "devices/printers"
        x: 69.7
        y: 51.7
      - label: "Badge reader"
        url: "devices/smart-locks"
        x: 62.5
        y: 69.3
      - label: "Guest Wi-Fi sign"
        url: "office/issues/guest-wifi-password"
        x: 90.3
        y: 69.1

stats:
  - n: "06"
    k: "issues in this section"
  - n: "03"
    k: "high severity"
  - n: "03"
    k: "fixable this week"
  - n: "1 day"
    k: "to close the top three"
threat_gist: |
  An office is attacked for one of two reasons: it is easy, or it is worth money. The first
  category is automated — scanning the internet for a VPN appliance without a second factor or an
  admin panel left on the public internet. Those get found in hours and sold on.

  The second is human. A finance team, an invoice, a supplier whose email was compromised, a
  Friday afternoon. No malicious software involved at all, and the money is gone before anyone
  reads the bank details closely.
top_issues:
  - "vpn-without-mfa"
  - "exposed-admin-panels"
  - "badge-cloning"
red_blue:
  - attack: "A remote access service protected by a password, found by scanning and sprayed with a breach list."
    defence: "MFA on every remote path, enforced, with no exception list."
  - attack: "A management interface answering the internet with the vendor's default credentials."
    defence: "Management on its own VLAN behind the VPN, credentials changed and vaulted."
  - attack: "A finance process that accepts a change of bank details by email."
    defence: "A call-back to a number already held \u2014 never the one in the message."
  - attack: "A badge that was never deactivated, still opening a door eighteen months after the person left."
    defence: "Same-day deactivation and a quarterly reconciliation against the staff list."
---

Offices are usually attacked from the outside over the internet, or from the inside by someone who
walked in through the front door. Rarely by anything exotic. The devices on this floor plan are
all ordinary: a firewall, a rack, a multifunction printer, a badge reader, a guest network.

What makes them interesting is that each one is a piece of infrastructure that was installed by a
specialist and then inherited by everyone else. The installer knew what they were doing. The
person who owns it now has never seen the admin page.

Start with the server room. Two of the three high-severity issues on this floor are in that small
room, and both are visible from the public internet.

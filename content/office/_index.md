---
title: "The office"
env: "office"
kind: "environment"
lede: "Desks, a server room, a printer that remembers everything, a badge reader, and a guest network whose password is written on the wall. Six things in an ordinary floor that are worth understanding."
scene: "scene-office.html"
scene_caption: "A plan view of an ordinary office floor. Numbered dots are the things worth knowing about."
hotspots:
  - slug: "vpn-without-mfa"
    x: 15.6
    y: 87.7
  - slug: "exposed-admin-panels"
    x: 8.8
    y: 88.6
  - slug: "badge-cloning"
    x: 62.1
    y: 72.3
  - slug: "mfp-default-admin"
    x: 70.5
    y: 53.9
  - slug: "guest-wifi-password"
    x: 91.8
    y: 75.6
  - slug: "unlocked-screens"
    x: 12.5
    y: 23.7
# Second tier: zoom a room and show the devices in it.
zoom_reset: "Whole floor"
scene_more:
  label: "Level three: open the cupboard →"
  url: "office/the-edge/"
rooms:
  - name: "The desks"
    box: [90, 120, 440, 290]
    note: "where the phishing lands"
    items:
      - label: "Laptops"
        url: "devices/laptop"
        x: 15.4
        y: 24.0
  - name: "Server room"
    box: [55, 475, 185, 185]
    note: "the smallest room, the biggest risk"
    items:
      - label: "Servers"
        url: "devices/servers"
        x: 8.8
        y: 81.4
      - label: "Firewall"
        url: "devices/firewall"
        x: 15.6
        y: 74.4
      - label: "IDS / IPS"
        url: "devices/ids-ips"
        x: 15.6
        y: 78.8
      - label: "Web gateway"
        url: "devices/web-gateway"
        x: 15.6
        y: 83.2
      - label: "VPN"
        url: "devices/remote-access"
        x: 15.6
        y: 87.7
  - name: "Meeting room"
    box: [725, 65, 420, 230]
    note: "the room where the recording happens"
    items:
      - label: "Room system"
        url: "devices/meeting-rooms"
        x: 78.8
        y: 12.1
      - label: "Whiteboard"
        url: "office/issues/unlocked-screens"
        x: 91.6
        y: 18.3
  - name: "Print and reception"
    box: [725, 305, 420, 355]
    note: "documents, badges and a shared password"
    items:
      - label: "Printer"
        url: "devices/printers"
        x: 70.5
        y: 53.9
      - label: "Badge reader"
        url: "devices/smart-locks"
        x: 62.1
        y: 72.3
      - label: "Guest Wi-Fi sign"
        url: "office/issues/guest-wifi-password"
        x: 91.8
        y: 75.6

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

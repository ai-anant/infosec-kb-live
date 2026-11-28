---
title: "The office"
env: "office"
kind: "environment"
lede: "Desks, a server room, a printer that remembers everything, a badge reader, and a guest network whose password is written on the wall. Six things in an ordinary floor that are worth understanding."
scene: "scene-office.html"
scene_caption: "A plan view of an ordinary office floor. Numbered dots are the things worth knowing about."
hotspots:
  - slug: "vpn-without-mfa"
    x: 7.9
    y: 75.7
  - slug: "exposed-admin-panels"
    x: 16.7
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
---

Offices are usually attacked from the outside over the internet, or from the inside by someone who
walked in through the front door. Rarely by anything exotic. The devices on this floor plan are
all ordinary: a firewall, a rack, a multifunction printer, a badge reader, a guest network.

What makes them interesting is that each one is a piece of infrastructure that was installed by a
specialist and then inherited by everyone else. The installer knew what they were doing. The
person who owns it now has never seen the admin page.

Start with the server room. Two of the three high-severity issues on this floor are in that small
room, and both are visible from the public internet.

## Beyond the building

The floor plan is only half of the office. The other half has no floor: an identity provider that
every service trusts, a mail tenant that carries the money, files nobody can find, chat that has
become the record of every decision, and a helpdesk whose job is to let people back in.

That layer is drawn below. It is worth understanding for one reason: everything in the ring fails
together, and attacks rarely start with a device any more. They start with a token.

{{< systems-map >}}

Each system has a page of its own under [systems]({{< relref "/services" >}}) — how it works, what is inside it, and
what goes wrong in a small office versus a large one. Start with identity.

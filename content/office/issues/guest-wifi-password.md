---
title: "The guest Wi-Fi password on the whiteboard"
slug: "guest-wifi-password"
env: "office"
room: "Reception"
device: "Guest wireless network"
severity: "medium"
weight: 50
effort: "low"
summary: "A shared guest password, written on the wall and unchanged for two years, is a permanent credential to your network held by everyone who has ever visited."
tags: ["wireless", "guest-network", "network-separation"]
references:
  - title: "NCSC: bring your own device"
    url: "https://www.ncsc.gov.uk/collection/device-security-guidance"
    kind: "guidance"
  - title: "CISA: enterprise wireless security"
    url: "https://www.ncsc.gov.uk/collection/device-security-guidance/bring-your-own-device"
    kind: "guidance"
red_blue:
  - attack: "Join the guest network with the shared password and reach internal file shares because isolation was never configured."
    defence: "Verify isolation by testing from a guest device, not by reading the access point configuration."
  - attack: "Keep using the password for years after the contract ended, because nobody ever changed it."
    defence: "Per-visitor credentials with an expiry, or a key rotated on a schedule."
  - attack: "Stand up a rogue access point with the same SSID and capture what staff send to it."
    defence: "Certificate-based enterprise Wi-Fi so a client verifies the network before joining."
---

## What this is

A guest network exists so visitors can get internet without joining the corporate network. The
usual implementation is a pre-shared key, displayed at reception, changed rarely, and often not
isolated from the internal network at all — because the firewall rule that separated them
eventually broke and got removed.

## Why it matters here

The password is not a secret. It is on a whiteboard, in a photo of the whiteboard, in an email
from 2023, and in the memory of every contractor who has worked here. If the guest network can
reach internal services, that is a permanent foothold handed out with good intentions.

It is also the most likely path for a compromised visitor laptop to reach the corporate estate,
and visitor laptops are, statistically, the least maintained machines in the building.

## How it actually gets abused

- **Rogue access points.** Anyone with the PSK can stand up a fake access point with the same
  SSID, and devices will join it automatically — a classic path to credential capture.
- **Flat guest network.** Guest clients able to reach internal addresses find file shares, printer
  web interfaces and management panels that assume "internal means trusted".
- **Continued access after the visit.** A shared password with no expiry is a key that never gets
  returned. Former contractors keep it for years.
- **Reconnaissance.** Guest network access gives an attacker the internal IP ranges, the DNS
  server, and the naming conventions — everything needed to plan the next step.
- **Password reuse across sites.** Staff who use the same Wi-Fi password at home create a link
  between the office and a compromised home router.

## What you should do

1. Verify isolation, don't assume it. From the guest network, try to reach an internal file share
   and the printer's admin page. Both should fail.
2. Move to a **captive portal with per-visitor credentials** — a name, a time limit, and an
   expiry. It costs little and removes the permanent key.
3. If a PSK is unavoidable, rotate it monthly or per-event, and stop printing it on the wall.
4. Enable **client isolation** so guests cannot talk to each other.
5. Rate-limit and log the guest network, and alert on unusual outbound volume.
6. Separate guest traffic from voice and IoT segments as well as from corporate.
7. For staff laptops, use certificate-based enterprise Wi-Fi instead of a shared key.

## How to check

Connect a phone to the guest network and open a browser. Then try to reach the router's admin page,
the printer, and a known file server. Anything that loads is a finding.

Ask reception how often the password changes. If nobody can answer, that is the answer.

## If it's already happened

Change the PSK and the SSID, which forces every client to re-associate. Check the DHCP lease log
for device names and MAC vendor prefixes you do not recognise, and check for unknown access points
broadcasting in the building.

Then verify that isolation is actually enforced before anyone reconnects.

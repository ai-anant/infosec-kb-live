---
title: "Wi-Fi (802.11)"
layout: "tech"
layer: "radio"
category: "wireless"
weight: 10
summary: "A radio protocol with an unprotected front door: association happens in the clear, and everything that matters is decided in a four-message handshake afterwards."
used_in:
  - label: "The router and the Wi-Fi it runs"
    url: "devices/wifi-router"
  - label: "The home checklist"
    url: "home/tips"
  - label: "Guest network on the office plan"
    url: "office/issues/guest-wifi-password"
red_blue:
  - attack: "Capture the four-way handshake and crack the pre-shared key offline, at leisure, on a graphics card."
    defence: "A long random passphrase (20+ characters), or 802.1X with per-device certificates so there is no shared secret to crack."
  - attack: "Send deauthentication frames to knock a client off and force it to reconnect, capturing the handshake or pushing it onto a rogue access point."
    defence: "802.11w protected management frames, WPA3, and monitoring for deauth floods — plus not trusting a network that suddenly reappears with a stronger signal."
  - attack: "Stand up an access point with the same SSID and a captive portal, and collect passwords from people who join it automatically."
    defence: "Certificate-based enterprise Wi-Fi (clients verify the server), WPA3, and a corporate SSID that cannot be joined with a password alone."
  - attack: "Capture the PMKID from a single association frame and crack it without ever waiting for a client to connect."
    defence: "WPA3-SAE, which makes each guess require an interaction with the access point rather than an offline computation."
  - attack: "Use the WPS PIN, which is eight digits with a checksum, and brute-force it in hours."
    defence: "WPS off. It exists for convenience and it undermines everything else."
  - attack: "Join a network that uses a shared key, then ARP-spoof the gateway and read the traffic of every other device."
    defence: "Client isolation, per-device credentials, and encrypted application traffic so a network position is worth less."
---

## How it works

Wi-Fi is a radio protocol with a rigid sequence, and the security lives in the middle of it.

**Discovery.** An access point announces itself with beacon frames: its name (SSID), its address
(BSSID), the channels and the security it supports. A client also probes for networks it remembers.
All of this is unprotected — anyone nearby sees it.

**Association.** The client and access point agree on parameters and open a session. At this stage
nothing is encrypted and nothing is authenticated; on an open network, that is the whole story.

**Authentication.** This is where it gets interesting, and the layer people confuse with
"association".

- **WPA2-Personal (PSK)**: both sides derive a key from the shared passphrase, then run a
  four-message handshake to prove they hold it and to negotiate a unique session key. The proof is a
  value that can be captured and tested offline — which is why password length matters more than
  anything else on a home network.
- **WPA3-Personal (SAE)**: replaces that with a password-authenticated key exchange, so each guess
  requires a round trip with the access point. Offline cracking stops working; online guessing
  becomes rate-limited.
- **WPA2/WPA3-Enterprise (802.1X)**: a per-device authentication against a RADIUS server, usually
  with a certificate. There is no shared secret on the network at all — which is the single biggest
  structural improvement available.

**Protection.** Traffic is encrypted with the negotiated session key. The management frames that
govern association are a separate matter: without 802.11w they are forgeable, which is the root of
the deauthentication attack.

## The layers you can attack

1. **The radio.** Jamming, and deauthentication floods, which need no key and no association.
2. **The beacon.** A rogue access point with a familiar SSID, a stronger signal and a captive portal.
3. **The handshake.** Captured material plus an offline cracker defeats a weak passphrase; PMKID
   capture removes the need to wait for a client.
4. **The PIN.** WPS reduces the whole security model to eight digits.
5. **The network position.** Once associated, ARP spoofing, mDNS snooping and broadcast traffic give
   an attacker a map of the building.
6. **The infrastructure.** Access point and controller management interfaces, which are frequently on
   the same VLAN as the clients they serve.

## What to check

- Which SSIDs broadcast, and does any of them use WPA2 with a shared key when it should be 802.1X?
- Is WPS enabled anywhere? Is 802.11w (protected management frames) on?
- Does the guest network actually isolate clients, or does it just have a different password?
- Are access point and controller management interfaces reachable from a client network?
- When did the passphrase last change, and how many people know it?

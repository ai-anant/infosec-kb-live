---
title: "Bluetooth and BLE"
layout: "tech"
layer: "radio"
category: "wireless"
weight: 20
summary: "A short-range radio that pairs devices by proximity and convenience. The 'just works' option is a real pairing mode, and it is the one most devices use."
used_in:
  - label: "Wearables and health devices"
    url: "devices/wearables"
  - label: "Smart locks and door controllers"
    url: "devices/smart-locks"
  - label: "Matter commissioning"
    url: "technologies/zigbee-thread-matter"
red_blue:
  - attack: "Pair to a device that is in 'just works' mode, which asks for no confirmation at all, and take it over."
    defence: "Numeric-comparison or passkey pairing for anything sensitive; never leave a device in pairing mode in public."
  - attack: "Track a person through the stable identifiers in advertising packets, even when the phone rotates its address."
    defence: "LE privacy with resolvable private addresses, vendor fixes for payload leakage, and disabling discoverable mode when not pairing."
  - attack: "Downgrade the key negotiation during pairing to a weaker key length, then brute-force the session."
    defence: "Patched stacks (KNOB-class fixes), and devices that refuse downgrade — patch Bluetooth firmware like any other software."
  - attack: "Impersonate a previously paired device and reconnect without the user noticing, because bonding is mutual and rarely re-verified."
    defence: "Re-pair after firmware updates, remove old bonds, and keep an inventory of what is allowed to connect."
  - attack: "Present as a keyboard and type commands on the host, from a device the operating system trusts as an input peripheral."
    defence: "Require confirmation for new HID devices, block USB/Bluetooth HID on managed endpoints where possible."
  - attack: "Exploit a vulnerable RFCOMM or L2CAP stack implementation that is reachable without pairing."
    defence: "Turn Bluetooth off when not in use; that single habit removes the entire attack surface."
---

## How it works

Two protocols share the name. **Bluetooth Classic** is for continuous streams — headsets, car kits,
audio — with a heavier stack and higher power. **Bluetooth Low Energy (BLE)** is for small, infrequent
messages — sensors, locks, trackers, wearables — and it is what almost every new device uses.

**Advertising.** A BLE device broadcasts small packets periodically so others can find it. This
happens before any pairing and is visible to anything in range, which makes it the primary
surveillance surface.

**Pairing.** Two devices establish a link and exchange keys. There are four pairing modes, and the
difference between them is the whole security story:

- **Just Works** — no confirmation, no code, no protection against a device in the middle.
- **Passkey** — a six-digit code is typed on one side.
- **Numeric comparison** — both sides display a number and a human confirms they match.
- **Out of band** — the key material travels over another channel, such as NFC.

**Bonding** stores those keys so the pair reconnect without ceremony. From then on, the connection
is trusted because it existed before.

**GATT** is how data is structured once connected: services, characteristics, read and write
permissions. A poorly designed device exposes more than it intends through characteristics that were
never meant to be readable.

## The layers you can attack

1. **Advertising.** Passive identification and tracking, with no interaction at all.
2. **Pairing.** Just Works offers no authentication; that is a design decision, not a bug.
3. **The bond.** Trust persists indefinitely and is rarely re-verified, so an impersonated device
   that holds the bond keys is indistinguishable.
4. **The stack.** Pre-authentication parsing bugs in the host Bluetooth stack have been exploited at
   scale over the years; they need no pairing and no user action.
5. **The profile.** A device that presents as a keyboard can type; a device that presents as a
   network adapter can route.
6. **The firmware.** Peripherals receive updates rarely, if ever, and the earbuds in someone's pocket
   are a computer that has not been patched since purchase.

## What to check

- Which wearables and peripherals are bonded to a device, and does anyone remember pairing them?
- Do sensitive devices (locks, door controllers) use numeric comparison, or Just Works?
- Is Bluetooth left on and discoverable when it is not needed?
- Are peripheral firmwares updatable at all, and when were they last updated?
- Do managed endpoints accept new HID devices without confirmation?

---
title: "Zigbee, Z-Wave, Thread and Matter"
layout: "tech"
layer: "radio"
category: "mesh"
weight: 30
summary: "The mesh protocols behind smart home and building devices: no IP, no password prompt, just a network key held by a coordinator that decides who belongs."
used_in:
  - label: "The radios in the walls"
    url: "devices/mesh-radios"
  - label: "Home automation: hubs, plugs, bulbs"
    url: "devices/home-automation"
  - label: "Thermostats and building controls"
    url: "devices/thermostats"
red_blue:
  - attack: "Join a mesh that was commissioned with the vendor's default network key, which is published in the specification and in every tool."
    defence: "Generate a random network key at commissioning, and refuse devices that arrive pre-joined."
  - attack: "Use Touchlink (Zigbee) to reset a bulb or plug and re-pair it to an attacker's controller, without knowing the key."
    defence: "Disable Touchlink where the firmware allows; keep devices out of physical reach; alert on unexpected re-pairing."
  - attack: "Replay a captured command, such as 'unlock' or 'valve open', because the frame is the authorisation."
    defence: "Prefer devices with sequence counters and freshness checks; Matter devices with proper commissioning reject replays."
  - attack: "Add a second administrator to a Matter device you have physical access to, and keep control after the original owner removes you."
    defence: "Review each device's administrator list; remove ecosystems you no longer use; re-commission from scratch after any physical incident."
  - attack: "Jam the 2.4 GHz mesh so sensors stop reporting, and let the automation interpret silence as 'nobody home'."
    defence: "Heartbeat monitoring on every sensor, and a defined safe state when a device stops reporting."
  - attack: "Downgrade or refuse a firmware update to keep a device on a version with a known flaw."
    defence: "Devices that fail closed on version checks, and a replacement cycle that does not depend on the vendor's enthusiasm."
---

## How it works

Four names, two layers, and one job: let a battery-powered sensor talk for a year on a coin cell.

**Zigbee** runs on 802.15.4 in the 2.4 GHz band. Devices form a mesh: mains-powered nodes route for
battery ones, so the more plugs and bulbs you own, the stronger the network. **Thread** is also
802.15.4, but it speaks IPv6 and uses a **border router** to connect the mesh to the rest of the
network. **Z-Wave** instead sits in the sub-GHz band, which travels better through walls and avoids
the crowding of 2.4 GHz, at the cost of a proprietary chipset.

**Commissioning** is where security is decided. A coordinator — hub, border router, or a speaker
playing one — holds a **network key**. A device that knows the key can join and talk. Zigbee's
specification includes a default key that is public, and devices that ship pre-configured with it are
joinable by anyone with a radio.

**Thread** does it better: an operational dataset (the key, channel and network name) is handed out
during commissioning over a secure channel, usually Bluetooth.

**Matter** is one layer above. It defines how devices are described and controlled across ecosystems,
and it brings real security architecture: commissioning over BLE, device attestation certificates,
and **fabrics** — where each ecosystem is an administrator with its own credentials, and one device
can belong to several.

## The layers you can attack

1. **The key.** A default network key is a published password. Everything above it collapses.
2. **The join.** Commissioning windows and Touchlink make a nearby attacker a member of the mesh.
3. **The frame.** Many device commands carry no freshness check, so a captured "on" or "unlock"
   can be replayed.
4. **The administrator.** Matter's multi-admin is a feature; every ecosystem added is another party
   with control and its own account hygiene.
5. **The coordinator.** It stores the rules, the keys and the device list, and it is usually a
   consumer box with a cloud login.
6. **The availability.** Jamming or draining a battery removes a sensor from the world, and most
   automations treat silence as consent.

## What to check

- Was the network key changed at commissioning, or is it the vendor default?
- Which devices are joined, and can anyone produce a list without opening the app?
- For Matter devices: how many administrators/fabrics are there, and can each be justified?
- What happens to the automation when a device stops reporting — alarm, or assume normal?
- Is the coordinator reachable from the internet, and what account protects it?

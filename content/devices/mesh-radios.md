---
title: "The radios in the walls: Zigbee, Z-Wave, Thread and Matter"
layout: "device"
category: "automation"
envs: ["home", "office"]
weight: 92
summary: "Most smart devices never speak Wi-Fi. They speak a low-power mesh through a hub, and that hub is the trust centre for everything joined to it."
issues: ["home/issues/router-never-configured"]
tags: ["zigbee", "z-wave", "thread", "matter", "802.15.4"]
tech: ["technologies/zigbee-thread-matter"]
red_blue:
  - attack: "Join a mesh commissioned with the vendor's published default network key."
    defence: "Random key at commissioning; devices that arrive pre-joined are refused."
  - attack: "Add yourself as an administrator of a Matter device you can physically reach."
    defence: "Regular review of the administrator list per device."
  - attack: "Jam the mesh and let the automation read silence as occupancy."
    defence: "Heartbeat monitoring, and a defined safe state when a device disappears."
---

## How it works

Four names, two layers.

**Zigbee** and **Thread** both run on 802.15.4 — a low-power radio in the crowded 2.4 GHz band.
Every mains-powered device extends the mesh, routing for the battery ones. **Z-Wave** sits in the
sub-GHz band instead, which travels further through walls and collides less, at the cost of a
proprietary chipset.

Above the radio, **Matter** is an application layer that can run over Thread or Wi-Fi, designed to
make devices interoperable between ecosystems. It brings real improvements: commissioning by
certificate, and **multi-admin**, where one device can be controlled by several controllers at once.

Each system has a **coordinator** — a hub, a border router, or a speaker doubling as one. The
coordinator holds the network key, decides who may join, and often stores the automations. That
makes it a small certificate authority for your house.

## What's inside

- The coordinator, with a network key and a list of joined devices
- **Thread** credentials: an operational dataset containing the network key and channel, handed out
  at commissioning
- **Matter** fabrics, each with its own administrator — every ecosystem you add is a new admin
- Firmware per device, updated over the air if the vendor supports it, and often not
- Batteries, which fail silently and take the automation with them
- A vendor cloud account for the hub, in most consumer products

{{< env home >}}
### What goes wrong at home

- Devices joined using a **default network key**. Zigbee ships a well-known key that some products
  never change, so a nearby attacker with a cheap radio can join the mesh and issue commands.
- A hub with a cloud account protected by the password reused from everything else, giving remote
  control of lights, locks and heating.
- Devices that never receive firmware updates — a bulb from 2019 is still running 2019 code.
- Re-pairing as a takeover path: factory-reset a device and it will join the first coordinator that
  offers, so physical access to a sensor is temporary control of it.
- Matter multi-admin: every ecosystem added for convenience (a TV, a speaker, a phone) is another
  party that can operate the device, with its own account and its own security posture.
- Battery-powered sensors that stop reporting, and an automation that interprets silence as "nobody
  is home".

### What people usually miss

**The mesh is the network.** Security advice about Wi-Fi passwords does not apply here at all — these
devices may never touch your router, and their protection is the network key held by a hub.
{{< /env >}}

{{< env office >}}
### What goes wrong in an office

- The same technology, renamed: lighting control, room sensors, blind motors and access interlocks,
  all on a Zigbee or BACnet mesh behind a **building management** gateway.
- The gateway is on the corporate network because the installer needed a route, and it is the door
  from an ordinary desk into physical control of the building.
- The vendor has standing remote access for maintenance — legitimate, unmonitored, and the most
  common route into building systems.
- Battery sensors in comms rooms that were installed to detect overheating and have never been
  checked since.
- No inventory: nobody can list the mesh devices, so nobody can say what an attacker who joined the
  mesh would reach.

### The office-specific failure

**Interoperability as an attack path.** Matter and multi-admin are genuinely good ideas that mean one
device can have several administrators. In an office, that is several organisations.
{{< /env >}}

## What to check

- What is the coordinator, who administers it, and what account does it use?
- Was the network key changed from the default at commissioning?
- How many administrators or fabrics does each Matter device have?
- Which devices have never received a firmware update, and are they still supported?
- What happens to automations when a sensor battery dies?

## What to do

- Change the network key at commissioning, and never accept a device that arrives pre-joined.
- Protect the hub account with a unique password and a second factor; it is the key to the house.
- Review Matter administrators and remove ecosystems you no longer use.
- Replace, don't repair, devices that have stopped receiving firmware.
- Prefer local control: a hub that works without the vendor's cloud is both more private and more
  reliable.

---
title: "Home automation: hubs, plugs, bulbs and sensors"
layout: "device"
category: "automation"
envs: ["home", "office"]
weight: 90
summary: "The layer that ties the other devices together — and the one where a small mistake in a rule can unlock a door or turn the heating off in February."
tags: ["zigbee", "z-wave", "matter", "thread", "automation"]
tech: ["technologies/zigbee-thread-matter"]
red_blue:
  - attack: "Join the mesh using the default Zigbee network key from the specification."
    defence: "Random network key at commissioning; a hub that refuses pre-joined devices."
  - attack: "Use the hub's cloud account to operate locks and heating."
    defence: "Account 2FA, remote access off where not needed, local control preferred."
  - attack: "Trigger the rule that unlocks the front door by feeding the automation a false input."
    defence: "Automations reviewed like code: what fires, what it unlocks, what happens when the sensor lies."
---

## How it works

Most smart home devices do not speak Wi-Fi. They speak **Zigbee**, **Z-Wave** or **Thread** — low
power mesh protocols where each mains-powered device extends the network for the others. That
means a hub or a bridge: a box that holds the radio and translates between the mesh and your
network.

The hub is the trust centre. It holds the network key, decides who may join, and stores the rules.
A Zigbee network has a network key, and devices that ship with a default key are joinable by anyone
who knows it. **Matter** and **Thread** were created to fix the worst of this, with proper
commissioning and certificates — but Matter also introduced **multi-admin**, where a device can be
controlled by several ecosystems at once, and every controller added is another party with access.

Automation rules are programs. "If the front door opens after sunset, turn on the hall light" is
logic running somewhere, and that somewhere is usually either the hub (good, local) or a cloud
service (works when the internet is up, and stops when it is not — or worse, runs when the vendor
is compromised).

## What's inside

- A hub or bridge, often with a web interface and a smartphone app
- A mesh network key, sometimes the vendor default
- Automation rules that encode the household's habits
- Sensors: door contacts, motion, temperature, water leak, smoke
- Actuators: plugs, bulbs, relays, radiator valves, blinds
- Integrations into voice assistants, which means a third party can actuate everything

{{< env home >}}
### What goes wrong at home

- The hub on the internet with a default password, or reached through a vendor cloud account with a
  reused password.
- Zigbee and Z-Wave devices joined with the default network key, so a nearby attacker with a cheap
  radio can join the mesh and issue commands.
- Automations that leak occupancy: lights that turn on at 7pm and off at 11pm, every day, for years.
  Anyone watching from the street knows when the house is empty.
- A door sensor wired into a "turn the heating off when nobody is home" rule that also disables the
  alarm, because the rules compound in ways nobody modelled.
- Smart plugs on high-draw appliances and space heaters — a fire risk that has nothing to do with
  security and kills more people.
- A hub that is the only controller, so when it fails the house stops working and the manual
  override has been forgotten.

### What people usually miss

**The rules are the risk, not the bulbs.** A compromised bulb can be annoying. A compromised hub
with a rule that unlocks the front door is a burglary with an audit trail.

**Every voice assistant you connect is a permanent grant.** Once connected, someone who takes over
that assistant account can operate the locks.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The same technology, renamed: **building management** — HVAC, lighting, blinds, access interlocks.
  Installed by a contractor, integrated with a vendor cloud, patched never.
- The BMS is often on the corporate network because the contractor needed a route, and it becomes a
  path from an ordinary desk into physical control of the building.
- Meeting room automations (occupancy sensors, displays, blinds) that respond to presence and are
  wired into calendaring.
- Sensors that are, in effect, employee monitoring: desk occupancy, room usage, when people leave.
- A vendor with standing remote access to the BMS, which is a legitimate arrangement and also the
  most common way building systems are compromised.

### The office-specific failure

**Physical and digital converge at the relay.** The same hub that turns off the lights can open a
door, and the person with the app is not necessarily the person with the keys.
{{< /env >}}

## What to check

- Is the hub reachable from outside, and does it still use a default password?
- Which devices joined using a default network key, and can the key be changed?
- What do the automations actually do when they fire, and what happens when they fail?
- Who else has app access to the hub, and can you see the list?

## What to do

- Keep the hub local-only where possible, and remove remote access you do not use.
- Change the network key, and prefer devices that support Matter/Thread commissioning.
- Review automations as you would review code: what fires, what it unlocks, what happens when the
  sensor is wrong.
- Keep the automation network separate from laptops and phones.
- In an office: put building systems on their own segment with vendor access scoped, logged and
  reviewed — and make sure the fire and door-release logic is not dependent on a cloud service.

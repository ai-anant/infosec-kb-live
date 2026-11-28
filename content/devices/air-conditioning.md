---
title: "Air conditioning and heat pumps"
layout: "device"
category: "climate"
envs: ["home", "office"]
weight: 115
summary: "A compressor, a refrigerant circuit, and increasingly a Wi-Fi module with a vendor cloud account attached to the machine that costs the most to run."
issues: ["home/issues/voice-assistant-in-bedroom"]
tags: ["hvac", "ir", "heat-pump", "bms", "vendor-cloud"]
red_blue:
  - attack: "Take the vendor cloud account and run the system from outside the building."
    defence: "2FA on the account, registered to a role address rather than a person."
  - attack: "Use the IR bridge's open local API as an unauthenticated remote control."
    defence: "IoT network, inbound blocked, local API disabled if unused."
  - attack: "Let the server room sit on the same comfort schedule as the open plan."
    defence: "A separate cooling unit and an independent temperature alarm with a text message."
---

## How it works

A split system is simple: an outdoor compressor, an indoor unit, a refrigerant loop, and a remote
control that sends infrared pulses. The control interface is the interesting part, because that is
where connectivity gets bolted on, in three ways:

- **An infrared blaster** — a small device that learns the remote's codes and re-sends them. Cheap,
  and it turns the AC into something a cloud service can control.
- **A Wi-Fi module** — either built in or an optional card, giving the unit a local API and a vendor
  cloud account.
- **A building controller** — for offices, a gateway that speaks Modbus, BACnet or a vendor protocol
  to the building management system, controlling whole floors of units at once.

The unit itself has safety interlocks, pressure limits and a compressor that will not restart
immediately. Those are written by people who understand refrigeration. The network module next to
them is written by people who understand supply chains.

## What's inside

- The Wi-Fi module or IR bridge, with its own firmware and its own app
- A vendor cloud account, holding schedules and often a location
- A local API on some models — the useful feature and the exposed one
- For offices: a BMS gateway, with a protocol that predates authentication
- A schedule, which is a reliable record of when the building is occupied
- Vendor remote diagnostics, often enabled by default

{{< env home >}}
### What goes wrong at home

- The vendor cloud account protected by a reused password, giving someone the ability to run the
  system — and, through the same app, sometimes other devices in the household.
- IR blasters with an open local API on the network, which is a remote control for the house that
  never asks for a password.
- A schedule that says exactly when someone is at work, every weekday, all year.
- Units set to a mode they cannot safely run in — heating with a blocked drain, cooling in a sealed
  room — by someone who is not in the house.
- Firmware that stopped being updated while the machine keeps running for another fifteen years.

### What people usually miss

**This is the appliance that damages the building.** A failed heating automation in a cold snap
bursts pipes; a failed cooling automation in a hot room kills a server. Availability is the security
property here, not confidentiality.
{{< /env >}}

{{< env office >}}
### What goes wrong in an office

- The BMS gateway sits on the corporate network because the installer needed to commission it, and
  was never moved.
- Vendor remote access for maintenance that is permanent, shared between engineers, and unlogged.
- Refrigerant and power telemetry exported to a sustainability dashboard, held in a consultancy's
  cloud, with no retention agreement.
- A "turn off the AC when the floor is empty" rule driven by badge or desk sensors, so the building's
  comfort depends on the access control system being right.
- The comms room air conditioning on the same controller as the rest of the floor, so a scheduling
  mistake takes out the network before anyone notices the heat.

### The office-specific failure

**The server room on the comfort schedule.** The small room with the racks gets cooled by the same
timer as the open plan, and nobody notices until the temperature alarm fires — if there is one.
{{< /env >}}

## What to check

- Which account controls the system, and is it a person's or a role?
- Is there a local API or an IR bridge on the network, and does it require authentication?
- Does the vendor still support the model, and when did its firmware last change?
- Is there an independent temperature alarm in the room that matters?
- What happens to the system if the internet is down for a day?

## What to do

- Put the account behind a unique password and a second factor, and register it to a role address.
- Segment the AC module or IR bridge onto the IoT network, and block inbound access.
- Set safe limits: minimum and maximum temperatures that cannot be overridden by a schedule.
- In an office, separate the server room's cooling and put an independent alarm on it — a cheap
  sensor with a text message is enough.
- Keep the manual override documented, and be honest that a system dependent on a cloud account is a
  system that fails when the account does.

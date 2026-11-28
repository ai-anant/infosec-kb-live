---
title: "Thermostats, heating and building controls"
layout: "device"
category: "climate"
envs: ["home", "office"]
weight: 140
summary: "A device that infers when the building is empty and can, in the wrong hands, be used to cause real physical damage — or to know your routine better than your family does."
issues: []
tags: ["hvac", "bms", "modbus", "occupancy", "safety"]
red_blue:
  - attack: "Take the cloud account and change the schedule during a cold snap."
    defence: "2FA, freeze protection at a minimum temperature, and alerts on setpoint changes."
  - attack: "Read the occupancy pattern from the schedule and the sensors."
    defence: "Retention decisions made on purpose, with the data deleted on a schedule."
  - attack: "Push a setpoint that a compressor cannot safely reach."
    defence: "Safe operating limits enforced at the controller, not just the app."
---

## How it works

A smart thermostat is a small computer with a temperature sensor, a relay, and a schedule. Its value
is that it learns: it watches when people are home, when the heating runs, and how long the house
takes to warm up.

Behind it sits a control protocol. In homes it is usually a vendor cloud plus a local radio. In
offices it is a **building management system** — often Modbus, BACnet or KNX, protocols designed in
the 1980s and 1990s with no concept of authentication. A BMS controls heating, ventilation, air
conditioning, sometimes lighting, sometimes door interlocks and lift access.

That last part is the point. Building controls are not "just HVAC" once the same system also decides
whether a door releases.

## What's inside

- A cloud account with the household or building's schedule in it
- Occupancy inference, from motion, phone location, or manual schedule
- A relay controlling a boiler, a valve, or a compressor
- For offices: a BMS head-end with a web interface, on the corporate network
- Protocol gateways translating Modbus/BACnet to something the internet can reach
- Vendor remote access for maintenance, usually permanent

{{< env home >}}
### What goes wrong at home

- The schedule is an occupancy log. Anyone with the account knows when the house is awake, away, and
  on holiday.
- A cloud account protected by a reused password, giving control of the heating and, on integrated
  systems, of other devices in the same app.
- A thermostat switched to "holiday mode" during a cold snap by mistake or by someone else, with
  burst pipes as the outcome.
- Motion sensors used for "eco mode" that are really room-occupancy sensors, with the retention
  nobody thought about.
- Smart radiator valves on a schedule that leaves a room cold for a week because a sensor battery
  died and the automation assumed the room was empty.

### What people usually miss

**A thermostat is a safety-relevant device.** The failure that matters is not data theft, it is a
frozen pipe, a failed boiler, or a room that no longer heats. Availability is the security property.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The BMS is often reachable from the corporate network, put there by the installer so they could
  commission it remotely, and never moved.
- Protocol gateways expose Modbus or BACnet with no authentication to anything that can reach the
  port. The protocol has no concept of a user, let alone a password.
- The vendor has standing remote access for maintenance. That is normal and appropriate, and it is
  also the most common way building systems are compromised.
- Integration creep: the fire alarm, the door releases, the lifts and the HVAC end up on one system
  because integrating was cheaper than not.
- Occupancy data from sensors and badge readers becomes workplace analytics, which is employee
  monitoring with a compliance footprint.

### The office-specific failure

**The building that can be turned off remotely.** A BMS with a vendor cloud account and no MFA is a
way to overheat a server room, drop a door interlock, or simply make the building unusable on a
Monday morning.
{{< /env >}}

## What to check

- Is the building controls system reachable from a normal desk, and does it use a default password?
- Does the vendor's remote access have MFA, a named engineer, and a log?
- Are occupancy sensors feeding anything beyond climate control, and is that data retained?
- What happens to the heating if the internet is down for a day?

## What to do

- Put building systems on their own segment, reachable only from a management network.
- Change default credentials, and require the vendor to authenticate individually.
- Keep the fire and door-release logic independent of any cloud service.
- Document a manual override and test it — the failure that matters is the one in February.
- In a home: protect the account with MFA, and set freeze protection so the schedule cannot override
  a minimum temperature.

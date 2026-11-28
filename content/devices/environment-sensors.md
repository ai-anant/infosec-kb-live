---
title: "Temperature, leak and motion sensors"
layout: "device"
category: "automation"
envs: ["home", "office"]
weight: 105
summary: "Small, cheap, battery-powered, and the input to decisions a building makes on its own. When they are wrong, the building does the wrong thing confidently."
issues: ["home/issues/voice-assistant-in-bedroom"]
tags: ["sensors", "occupancy", "battery", "automation", "leak"]
red_blue:
  - attack: "Wait for a sensor battery to die, and for the automation to treat silence as normal."
    defence: "Heartbeat alerting on every sensor, with batteries replaced on a schedule."
  - attack: "Feed the mesh a false reading with a cheap radio, because the frame is the authorisation."
    defence: "Authenticated sensors where available; critical rooms on wired monitoring as well."
  - attack: "Harvest occupancy data that was never meant to be retained."
    defence: "A written retention decision for every sensor that reports presence."
---

## How it works

A sensor is a radio, a battery and a transducer. It sleeps almost all the time, wakes on an interval
or an event, transmits a short message to the hub, and sleeps again — which is why a coin cell lasts
a year and why the device cannot be "patched" in any meaningful sense.

Four kinds cover most of what is installed: **temperature and humidity**, **water leak**, **motion**,
and **door/window contact**. All of them are inputs to rules, and those rules operate locks, heating,
alarms and lighting.

The durability problem is that a sensor is trusted absolutely. Nothing checks whether the reading is
plausible, whether the battery is dying, or whether the message actually came from that device.

## What's inside

- A radio module, often the same one across a vendor's whole range
- A battery, with a low-battery event that may or may not be surfaced anywhere useful
- Firmware that is rarely updated after manufacture
- A pairing state: how the device identifies itself to the hub
- On better models, a tamper switch — which is exactly the thing an attacker defeats first

{{< env home >}}
### What goes wrong at home

- A leak sensor that has been under the washing machine for four years with a flat battery, and an
  automation that treats "no message" as "no leak".
- Motion sensors labelled "security" that are really occupancy inputs to heating and lighting, and
  therefore a log of when the house is empty — stored in a vendor cloud.
- Cheap sensors that report a fixed identifier with no cryptographic binding, so a spoofed reading is
  indistinguishable from a real one.
- A door sensor used both for the alarm and for "turn the heating off when nobody is home", so one
  failing device changes two things at once.
- Temperature sensors in a room that is heated by the sun at 4pm, so the heating runs all evening.

### What people usually miss

**Failure is silent.** A sensor that dies does not alert; it simply stops being part of the world.
Every automation should have a defined behaviour for absence, and most have none.
{{< /env >}}

{{< env office >}}
### What goes wrong in an office

- Desk and room occupancy sensors that were bought for "space utilisation" and became employee
  monitoring, with a retention period nobody wrote down.
- Temperature sensors in the comms room or server room — genuinely valuable, frequently missing, and
  the first thing you want when a cooling unit fails on a Sunday.
- Leak sensors under a raised floor that were installed during the build and never tested.
- Sensors that feed the building management system, so a spoofed reading can drive heating, ventilation
  or a door interlock.
- Battery replacement as a maintenance task that lives with nobody, so coverage quietly decays.

### The office-specific failure

**The occupancy dataset.** Room sensors plus badge data produce a picture of who was where, for how
long, and with whom. That is a workplace analytics product, an employment-law question, and almost
never something the organisation decided on purpose.
{{< /env >}}

## What to check

- Which sensors exist, where, and when was each battery last changed?
- What does the automation do when a sensor stops reporting?
- Are occupancy readings stored, and for how long, and who can query them?
- Is there a sensor in the room that actually matters — the one with the water and the electricity?

## What to do

- Add a "heartbeat" check: alert when a sensor has been silent longer than expected.
- Replace batteries on a schedule rather than on failure, and record it.
- Give each sensor one job. An input that drives both security and comfort is an input that fails
  twice.
- Diarise a test: put a wet cloth on each leak sensor once a year.
- Decide explicitly what occupancy data is retained, and write it down where an employee could find it.

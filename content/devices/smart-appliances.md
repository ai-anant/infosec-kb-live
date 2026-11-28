---
title: "Smart appliances and meters"
layout: "device"
category: "appliance"
envs: ["home", "office"]
weight: 190
summary: "The fridge with a camera, the oven with an app, the meter that reports your usage every fifteen minutes. The least maintained computers in the building, with the longest service life."
issues: []
tags: ["iot", "metering", "energy-data", "firmware", "supply-chain"]
red_blue:
  - attack: "Watch the kitchen through a fridge camera on a weakly protected account."
    defence: "2FA on the appliance account, and remote viewing only if genuinely used."
  - attack: "Pivot from a connected appliance sitting on the main network."
    defence: "IoT network, and no internet access for appliances that do not need it."
  - attack: "Leave an appliance running firmware that stopped being updated in 2029."
    defence: "Record the support end date next to the warranty, and plan the replacement."
---

## How it works

A connected appliance adds a radio module and a cloud account to a machine designed to last fifteen
years. The engineering effort goes into the compressor, not the network stack: the module is
supplied by a third party, the app is built by an agency, and the firmware is updated for as long as
the product line is current — which is not the same as the life of the appliance.

A **smart meter** is different in an important way: it is installed by a utility, on a regulated
network, and it reports consumption at intervals. It is not yours to configure, and its data reveals
occupancy, sleep patterns, whether anyone is home, and how many people live there.

## What's inside

- A Wi-Fi or Zigbee module, often the same one used across a whole product range
- A vendor cloud account, frequently with weak account recovery
- An app with remote control, and sometimes remote diagnostics
- Firmware from the appliance maker, updated rarely and dropped early
- For meters: a utility-controlled network, and a data-sharing arrangement you agreed to once
- A camera and microphone, on the models that added them because they could

{{< env home >}}
### What goes wrong at home

- The fridge camera, in a kitchen, on a cloud account with a password that has been reused.
- The oven or washing machine with remote start, reachable from an account, on a device that also
  has a physical safety interlock written by the same team.
- An appliance on the Wi-Fi network with the laptops, because that is where the setup app put it.
- A firmware update that never comes, on a device with a fifteen-year expected life.
- The meter's half-hourly data shared with a comparison site or a third-party app, which builds an
  occupancy model of the house.
- A supply-chain compromise in a shared component, affecting every model that used it.

### What people usually miss

**The appliance outlives the software by a decade.** A washing machine bought in 2026 will still be
running in 2041, with firmware last updated in 2029, attached to your network.
{{< /env >}}

{{< env office >}}
### What is different in an office

- Kitchen appliances — the connected coffee machine, the smart fridge in the breakout area — on the
  corporate network because the installer joined it to the staff Wi-Fi.
- Vending and catering equipment with cellular modems and vendor portals, reporting stock and sales,
  managed by a supplier.
- Sub-metering for sustainability reporting: energy and occupancy data, aggregated and often exported
  to a consultancy.
- Facilities devices (hand dryers, water coolers, air quality sensors) with vendor cloud accounts and
  no owner in IT.
- Every one of these is a network host with an update history nobody tracks, in a building where the
  asset register is maintained by finance and contains only things that were purchased with a
  purchase order.

### The office-specific failure

**The appliance nobody's job.** It is not IT, it is not facilities, it is not procurement. It is
plugged in, it works, and it will be there in eight years.
{{< /env >}}

## What to check

- Which appliances have a network connection, and does anyone know the list?
- Are their accounts protected by unique passwords, and who holds them?
- Is there a documented support end date, and has it passed?
- What does the metering data feed, and who receives it?

## What to do

- Put appliances on the IoT network, and only connect the ones whose remote features you actually use.
- If the appliance does not need the internet, do not give it the internet.
- Register the account to a role address rather than a person's, so it survives staff changes.
- Record the model, the firmware version and the support end date next to the warranty.
- In an office: add network-connected appliances to the asset register, with an owner. The register
  is what makes the rest of this possible.

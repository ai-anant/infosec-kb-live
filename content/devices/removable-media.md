---
title: "The cable in the drawer"
layout: "device"
category: "media"
envs: ["home", "office"]
weight: 200
summary: "USB sticks, charging cables, hotel ports and the drive someone found in a car park. The oldest attack in the book, and still the one people fall for because it is physical."
issues: []
tags: ["usb", "badusb", "juice-jacking", "drop-attack"]
tech: ["technologies/usb"]
red_blue:
  - attack: "Drop labelled sticks in the car park and wait for curiosity."
    defence: "A written, blameless 'hand it in, do not plug it in' rule, and mass storage blocked."
  - attack: "Plug in a device that presents as a keyboard and types commands."
    defence: "New HID devices require authorisation; ports in public areas are power-only."
  - attack: "Quick-format a drive and sell it with the data still recoverable."
    defence: "Overwrite before disposal; encryption on anything that leaves the building."
---

## How it works

A USB device is not passive. When you plug it in, it announces what it is — storage, keyboard,
network adapter, or all three — and the host believes it. A cable can contain a chip that presents
itself as a keyboard and types commands in milliseconds. A charging port can contain a computer that
copies what it is given, or installs something.

That is the whole mechanism: **the device tells the host what it is, and the host complies**.

The other half is social. A stick labelled "Payroll 2026" in an office car park will be plugged in
by somebody, and that has been true since the first study on the subject and every one since.

## What's inside

- A flash chip with whatever files were on it, deleted but recoverable
- Firmware, on the better class of malicious stick, presenting as a keyboard
- A cable with an embedded radio, on the expensive end of the market
- A charging port in a hotel, train or airport with a computer behind it
- A phone that trusts a cable by default when asked "allow access to data?"

{{< env home >}}
### What goes wrong at home

- A stick found in a car park, plugged in out of curiosity, which is exactly the design.
- A "free" branded USB drive from a conference or a trade stand, with more than files on it.
- The drawer of unknown cables, used interchangeably with charging-only ones.
- A child's tablet plugged into a public charging port at an airport, with data access allowed.
- An old external drive sold or given away with family photographs still recoverable on it.
- A phone set to "trust this computer" once, years ago, on a machine that has since been shared.

### What people usually miss

**Formatting does not erase.** A quick format leaves the files recoverable with free tools. A drive
that leaves the house with data on it is a data breach, even if it looks empty.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The drop attack: sticks left in car parks, reception, toilets and lifts, labelled to look internal.
  It works because the success rate is high and the cost is pennies.
- USB ports in meeting room tables, connected to room computers, for the visiting speaker's laptop —
  in both directions.
- Charging-only ports that are not: a wall socket with a data connection behind it.
- Removable media used to move data between an air-gapped system and the network, which is a
  documented route for malware in industrial environments.
- The leaver who copies the customer list to a stick on their last day, because nobody thought about
  it until the competitor started calling.
- Lost drives with unencrypted customer data, which is a reportable incident in most jurisdictions
  and a slow, expensive one.

### The office-specific failure

**The port that exists for convenience.** Every USB port is a decision someone made once. The ones
in meeting rooms, reception and the print room are the ones nobody revisits.
{{< /env >}}

## What to check

- Do you have a policy on found media, and does anyone know it? ("Hand it to IT, do not plug it in.")
- Are USB mass storage devices blocked by policy on managed endpoints?
- Are company drives encrypted, and is the encryption key escrowed?
- Do meeting room ports need to be data ports at all?

## What to do

- Never plug in a device you did not buy. Hand found media to whoever owns security.
- Use charging-only cables and a power brick rather than public ports; where you must, decline the
  data-access prompt.
- Encrypt removable drives, and wipe them properly before disposal — overwrite, not format.
- In an office: block mass storage on managed machines unless there is a documented exception, and
  make the exception list short and reviewed.
- Physically disable or remove USB data ports in public-facing areas where nothing needs them.

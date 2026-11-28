---
title: "USB and removable media"
layout: "tech"
layer: "physical"
category: "interfaces"
weight: 80
summary: "A port that asks the device what it is and believes the answer. A cable can be a keyboard; a charger can be a computer."
used_in:
  - label: "The cable in the drawer"
    url: "devices/removable-media"
  - label: "Meeting room kit"
    url: "devices/meeting-rooms"
  - label: "Laptops and the desk"
    url: "devices/laptop"
red_blue:
  - attack: "Present as a keyboard and type commands in milliseconds — the host trusts input devices by design."
    defence: "Block new HID devices on managed endpoints, require authorisation for input peripherals, and use endpoint policy rather than hope."
  - attack: "Present as mass storage and rely on someone double-clicking the file that promises a payslip."
    defence: "Mass storage blocked by policy on managed machines; autorun disabled; a written 'hand found media to IT' rule."
  - attack: "Leave labelled sticks in a car park, reception or the toilets, where curiosity does the rest."
    defence: "The policy is the control: hand it in, do not plug it in — and make reporting easy and blameless."
  - attack: "Use a malicious cable or a compromised charging port to capture keystrokes or install something while charging."
    defence: "Charge from your own power brick with a data-blocking cable; decline 'trust this computer' and 'allow data access'."
  - attack: "Exploit DMA over Thunderbolt to read memory, bypassing the operating system entirely."
    defence: "IOMMU/DMA protection enabled, and 'allow new Thunderbolt devices' set to require approval."
  - attack: "Ship a firmware implant in an external drive or dock that survives reformatting."
    defence: "Do not buy second-hand storage for sensitive use; treat unknown peripherals as untrusted hardware, not just untrusted files."
---

## How it works

USB is a host-driven bus with **enumeration** at its centre. When a device is plugged in, the host asks
it to describe itself: device class, vendor, endpoints, power requirements. The host then loads a
driver for whatever the device claims to be.

That is the entire security model, and it is a trust-on-first-sight model. There is no requirement
that the device is what it says, no cryptographic binding between a physical device and its claimed
class, and no notification to the user that a device just claimed to be a keyboard.

Two consequences follow directly:

- **A device can be a different device than it appears.** Input injection, storage drops, and network
  adapters all begin with a lie in a descriptor.
- **A cable is a device.** Thumb-sized chips inside a connector can present as a keyboard, a storage
  device, or a network interface.

Power delivery is separate again: USB-PD negotiates voltage over the same wires that carry data, which
is why a public charging port is an interface, not a socket.

## The layers you can attack

1. **The descriptor.** The device declares what it is; the host believes it.
2. **The class.** HID means keyboard, which means the ability to type anything anywhere.
3. **The firmware.** Devices behind a port have firmware, and firmware survives reformatting.
4. **The cable.** The cheapest place to put a computer nobody will inspect.
5. **The port's other job.** Charging, which means data lines in places that were designed for power.
6. **The bus.** DMA over Thunderbolt can read memory without the operating system noticing.

## What to check

- Is mass storage blocked on managed endpoints, and is that enforced or merely written down?
- Do machines accept new HID devices without confirmation?
- Are the USB ports in meeting rooms data ports, and do they need to be?
- Is DMA protection enabled on laptops that have Thunderbolt?
- Does anyone know what to do with a found stick, and is there a place to hand it in?

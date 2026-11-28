---
title: "The cupboard, opened"
layout: "rack"
env: "office"
category: "network"
summary: "A rack elevation of the small room beside the loos, where every security control the organisation thinks it has is actually a box with a single power supply."
units:
  - label: "Patch panel"
    note: "Where the wall sockets terminate. The physical map of the office; if you can read it, you know which desk is which port."
    y: 14.6
  - label: "Core switch"
    note: "Carries every VLAN into one place — office, voice, cameras, and usually the management network too, because separating them was a project."
    y: 21.7
  - label: "Firewall"
    url: "devices/firewall"
    note: "The edge policy. One nit rule near the top, and everything below it is decoration."
    y: 28.9
  - label: "Intrusion prevention"
    url: "devices/ids-ips"
    note: "Inline, licensed once, signature dated. It will catch last year's exploit and drop nothing that matters."
    y: 36.0
  - label: "Web gateway"
    url: "devices/web-gateway"
    note: "Proxy and TLS inspection. Its root certificate is installed on every laptop, which makes it the most valuable box in the room."
    y: 43.1
  - label: "VPN concentrator"
    url: "devices/remote-access"
    note: "A login page on the public internet, sitting two feet from the finance server it protects."
    y: 50.3
  - label: "Hypervisor host"
    url: "devices/servers"
    note: "The management controller inside it answers on the same VLAN as the switch, so the cupboards' control plane is one hop from a desk."
    y: 57.4
  - label: "File storage"
    url: "devices/network-drive"
    note: "Also the backup destination. Which means the thing that is supposed to save you is in the same room as the thing that might burn."
    y: 64.6
  - label: "KVM and console shelf"
    url: "devices/servers"
    note: "A keyboard, a screen and a cable, for when the network is down. The cable is usually still plugged into something that should not be reachable from a desk."
    y: 71.7
  - label: "UPS"
    note: "One feed, one battery, and a runtime measured in minutes. It exists to allow an orderly shutdown, not to keep the business running."
    y: 78.9
red_blue:
  - attack: "Walk into the room and plug into a console cable that was left connected."
    defence: "Unplug it, document when it is meant to be connected, and lock the door properly."
  - attack: "Reach a management interface from an ordinary desk on the same VLAN."
    defence: "Management VLAN, reachable only from a designated admin host."
  - attack: "Wait for the single power feed to fail during an incident."
    defence: "Know the runtime, test the shutdown, and understand the UPS buys minutes rather than hours."
---

## Why this room is the whole argument

Every page on this site describes a control that lives somewhere. In a small organisation most of
them live here: a locked room, a rack, and ten appliances bought over eight years by three different
people.

That is not a criticism of how it was built. It is the normal condition of infrastructure — installed
by a specialist, inherited by whoever was in the building the day the invoice arrived. The problem is
that the room is treated as a *utility cupboard* rather than as the most consequential square metre
in the organisation.

The elevation above is drawn the way an engineer would read it, because that is the useful view: not
"is the firewall configured correctly" but "what does an attacker get if they are standing in front
of this rack, or reach one management interface from the office network".

## What goes wrong in a cupboard

A room like this fails in ways a network diagram never shows.

- **Management ports on the office network.** The switch, the firewall, the host controller and the
  UPS all have web or serial management, and all of them were given an address on whatever VLAN was
  convenient at install. From a compromised desk, the control plane is one hop away.
- **One power feed.** The UPS protects against a brief outage and nothing else. A single cable to a
  single distribution board is a single point of failure that no amount of configuration fixes.
- **A console cable left connected.** Someone used the KVM in March and never unplugged it. It is
  now a physical route into a machine that is otherwise not reachable from the desk.
- **No cooling or no monitoring of it.** The room has a fan, or a small air conditioner on the same
  schedule as the rest of the floor, and nobody knows the temperature until something reboots.
- **The door.** Handled from the outside, keyed once, key in a drawer, opened by cleaners, contractors
  and everyone who has ever needed to reboot something.
- **Documentation in a spreadsheet named `network-final-FINAL.xlsx`**, describing a device that was
  replaced two years ago.
- **The backup appliance in the same rack as what it protects**, on the same feed, in the same room.

## What this level is for

Level one is the floor plan: what is in the building. Level two is the room: what is in that part of
it. This is level three: what is in the box, and what a person standing in front of it can reach.

Use it for the conversation that a floor plan cannot support — the one about whether the cupboard
counts as a security boundary, and what it costs to make it one.

## Five things worth doing before anything else

1. Put the management network on its own VLAN, reachable only through the VPN or a designated admin
   host. This is the single change that most reduces what a compromised laptop can reach.
2. Label and unplug the console cable, and document when the KVM is supposed to be connected.
3. Write the rack list down — what each unit is, what it protects, who owns it, and when support ends.
   Ten rows, one page.
4. Put a cheap temperature sensor in the room and send its alarm somewhere a person reads.
5. Decide who has the door key, and make that list shorter than it is.

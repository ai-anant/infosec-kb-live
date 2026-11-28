---
title: "Children's devices, toys and baby monitors"
layout: "device"
category: "child"
envs: ["home"]
weight: 170
summary: "The devices with the weakest security, the least oversight, and the user with the least ability to notice when something is wrong."
issues: ["home/issues/voice-assistant-in-bedroom"]
tags: ["toys", "baby-monitor", "coppa", "cloud", "privacy"]
red_blue:
  - attack: "Watch a cloud baby monitor that still uses the credentials from the box."
    defence: "Direct-radio monitor, or a hardened cloud one on its own network."
  - attack: "Take the parent's account and open the feed with a shared password."
    defence: "App-level sharing rather than password sharing, so access can be revoked."
  - attack: "Keep using a toy whose support ended two years ago."
    defence: "Buy for the support lifetime, and replace rather than hope."
---

## How it works

A connected toy is a cheap computer with a radio and a voice or camera feature. A baby monitor is a
camera with a radio. Both are built to a price, shipped with firmware that is never updated, and
controlled by a phone app whose account model was designed in a week.

Baby monitors come in two very different flavours, and the difference is the whole story:

- **Direct radio** (DECT, or analog 2.4 GHz) — the monitor talks straight to its parent unit. Range
  is limited and there is no cloud. Vulnerabilities are local and physical.
- **Wi-Fi and cloud** — the camera joins your network and streams through a vendor service so you
  can watch from anywhere. This is the type that ends up in a search engine.

Toys with voice features send audio to a cloud service for processing, which means a child's voice
is stored in a vendor system, sometimes with transcripts reviewed by people.

## What's inside

- A camera or microphone, pointed at a bed or carried around a house
- A cloud account, often a parent's, often with a shared password
- Firmware from a toy company, updated rarely and supported briefly
- An app with permissions to the microphone, camera and location of the parent's phone
- Bluetooth pairing with no meaningful authentication, on some toys
- A support lifetime measured in months, not years

{{< env home >}}
### What goes wrong at home

- A Wi-Fi baby monitor reachable from the internet with the default password — the single most
  documented consumer camera failure, and it is a camera in a child's bedroom.
- A toy that records and transmits audio, in a house where nobody remembers it is switched on.
- The parent's account shared between caregivers, with the password sent over a messaging app.
- A camera with two-way audio, so the person watching can also speak into the room.
- A toy whose cloud service shut down, leaving a device that no longer works and no longer gets
  updates, still paired to an account.
- A child's tablet with no restrictions, and an app store account that is actually the parent's.

### What people usually miss

**The support lifetime is the security lifetime.** A toy with a two-year support window is a
two-year device, and it will still be in the house in year five. Buy for the lifetime you would
accept in a laptop.
{{< /env >}}

## What to check

- Is the monitor cloud-connected? If so, is its password unique, and is it reachable from outside?
- Which account controls it, who else has access, and can you see the list?
- Does the toy record audio, and where does it go?
- Has the manufacturer published a support end date, and is it still in the future?

## What to do

- Prefer a direct-radio baby monitor over a cloud one for a bedroom. It removes the entire remote
  attack surface.
- If it is cloud-connected: unique password, second factor on the account, firmware current, and a
  separate network from everything else.
- Turn toys off when not in use, and check them for microphones and cameras you had forgotten.
- Never share the account password; use the app's own sharing feature so access can be revoked.
- Set up the child's own account where the platform offers it, so parental controls actually apply.

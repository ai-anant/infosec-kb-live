---
title: "Wearables and health devices"
layout: "device"
category: "wearable"
envs: ["home", "office"]
weight: 160
summary: "A sensor strapped to the body that streams heart rate, sleep, location and movement to a cloud account — and, increasingly, to an employer or an insurer."
issues: []
tags: ["ble", "health-data", "location", "companion-app"]
tech: ["technologies/bluetooth"]
red_blue:
  - attack: "Take the health account that was protected by a reused password."
    defence: "2FA on the account, and a password that exists nowhere else."
  - attack: "Read years of biometric and location data through a third-party app grant."
    defence: "Periodic revocation of app access to the health platform."
  - attack: "Charge a device with a debug interface from a work laptop."
    defence: "Charge-only cable, no data connection to the workstation."
---

## How it works

A wearable pairs with a phone over **Bluetooth Low Energy**, collects sensor data, and syncs it to a
companion app, which forwards it to a cloud service. The watch is rarely the security boundary; the
phone and the account are.

The data is unusually intimate: heart rate, sleep stages, menstrual cycle, blood oxygen, location
history, and the timing of every exercise session. That profile is more revealing than a browsing
history and it is stored, in most products, indefinitely.

Notifications are mirrored to the wrist, which means the wrist becomes a display for message
previews, one-time codes and email subjects, visible without unlocking anything.

## What's inside

- A BLE link, usually requiring a pairing confirmation the user taps without reading
- A companion app with health, location and notification permissions
- A cloud account holding years of biometric history
- A find-my feature that reports location to the account
- For medical devices: a manufacturer portal, sometimes with remote configuration
- Firmware updated through the phone, often without notice

{{< env home >}}
### What goes wrong at home

- The account protected by a reused password, holding years of health data and location history.
- Third-party apps granted access to the health platform — sleep apps, fitness challenges, a
  "compatibility" app — each keeping a copy.
- A child's wearable with location tracking, where the parent account is also the child's school
  account, and the school holds it.
- A second-hand device sold with the previous owner's data on it, because the seller did a factory
  reset of the watch but not the account.
- Notification previews showing message contents on a wrist, in a meeting, on a train.

### What people usually miss

**Health data is identity data.** Cycle tracking, sleep patterns and heart conditions are answers to
security questions and material for insurance decisions. The account holding them deserves the same
protection as email.
{{< /env >}}

{{< env office >}}
### What is different in an office

- Wellness programmes that issue or subsidise wearables, where the data flows to an insurer or an
  analytics provider, and consent is a checkbox in an induction pack.
- Fitness challenges across teams, which produce leaderboards of health data with names attached.
- The watch on the wrist of someone with privileged access: it mirrors their notifications,
  including MFA codes, into a room full of people.
- Devices with a USB debugging interface, plugged into a work laptop to charge.
- Company-provided medical or safety wearables (lone-worker alarms, fatigue monitors) with their own
  portal and their own vendor access.

### The office-specific failure

**The employer in the data path.** Once the organisation receives wellness data, it becomes
employment data, with the legal exposure that follows — and no amount of anonymisation survives a
team of eight.
{{< /env >}}

## What to check

- Which account is the watch synced to, and does it have a second factor?
- Which apps have been granted access to the health platform?
- Are message previews mirrored to the device?
- For a company scheme: who receives the data, in what form, and can you decline without penalty?

## What to do

- Protect the vendor account like an email account: unique password, second factor.
- Revoke third-party access to health data every few months.
- Turn off notification previews on the wrist, or restrict them to calls only.
- Wipe the account, not just the device, before selling or discarding.
- In an office: read what the wellness programme actually shares before joining, and keep MFA codes
  off the wrist if the watch is visible in meetings.

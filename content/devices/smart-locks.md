---
title: "Smart locks, doorbells and door controllers"
layout: "device"
category: "access"
envs: ["home", "office"]
weight: 100
summary: "A device whose failure mode is a door. Everything about how it is designed — the radio, the battery, the mechanical override — becomes a physical security question."
issues: ["office/issues/badge-cloning", "home/issues/camera-default-password"]
tags: ["ble", "relay", "fail-safe", "guest-codes", "physical"]
tech: ["technologies/bluetooth"]
red_blue:
  - attack: "Use a guest code that was issued to a cleaner three years ago and never revoked."
    defence: "Per-person credentials, with a review of who holds one each quarter."
  - attack: "Bypass the electronics entirely with a bump key in the mechanical override."
    defence: "A decent cylinder and a reinforced strike \u2014 the lock is not the weak point, the door is."
  - attack: "Wait for the battery to fail and the lock to fail open."
    defence: "Know the fail direction, monitor battery level, and keep a documented manual override."
---

## How it works

A smart lock is a motor or a solenoid attached to a deadbolt, commanded by a radio. There are four
ways in and each is a separate attack surface:

- **Bluetooth Low Energy**, for the phone app — pairing, key exchange, and a range of a few metres
  through a wall.
- **A keypad**, for codes, which are shared, reused and forgotten.
- **A bridge or hub**, for remote control, which puts the lock on the network and behind a cloud
  account.
- **The key**, because almost every smart lock keeps a mechanical cylinder for when the battery
  dies. That cylinder is usually the weakest part of the whole product.

Door controllers in an office work the same way with different radios: 125 kHz proximity, 13.56 MHz
with cryptographic authentication, or mobile credentials over BLE.

The fail direction matters. **Fail-safe** unlocks when power is lost; **fail-secure** stays locked.
For a fire door the first is legally required. For a server room the second is what you want. Very
few installations state which they are.

## What's inside

- A radio, a motor, firmware, and an app with an account
- A mechanical override cylinder, often of low quality
- An audit log of codes used and when — if the vendor exposes it
- A bridge or hub, which if compromised controls every door on it
- Batteries, and a low-battery warning that may be the only sign the lock is about to stop being a
  lock
- For offices: a controller, a door reader, and a server that grants access

{{< env home >}}
### What goes wrong at home

- Guest codes issued to a cleaner, a dog walker and a relative, and never revoked.
- The app account protected by the password reused across the internet, so the front door is one
  breach away from being open.
- A bridge on the network with a default password, giving remote unlock to anyone who finds it.
- The lock that reports "unlocked" and stays that way because the bolt jammed, and nobody notices
  because the app said it worked.
- The mechanical override defeated with a bump key or a cordless drill in under a minute — the
  smart part is irrelevant.
- Tenants in a rental property with an app still holding access from the previous occupant.

### What people usually miss

**Access is an account, not a key.** When someone moves out, the code must be deleted and the
account removed — a key that is returned is not the same as an account that is closed.
{{< /env >}}

{{< env office >}}
### What is different in an office

- Scale changes the problem: hundreds of badges, dozens of doors, and an access control server
  holding the permissions matrix that nobody has audited since the last restructure.
- 125 kHz proximity badges carry a static number with no secret — a handheld reader copies one from
  a metre away, and the copy opens the door.
- The controller is a server on the corporate network, usually on the same flat network as
  workstations, with an admin console protected by a password from the installer.
- Integrations: the door release is wired to the fire alarm, the CCTV, and increasingly a cloud
  service that the vendor can reach.
- Tailgating defeats all of it, costs nothing, and is the most common physical entry in practice.

### The office-specific failure

**The badge audit that never happens.** Permission lists grow with each reorganisation and never
shrink. The reliable finding in any office is a badge that still opens a door for someone who left
eighteen months ago.
{{< /env >}}

## What to check

- Who currently has access, and when was each grant last reviewed?
- Are the codes or badges for people who have left still active?
- Is the lock's app account protected by a second factor?
- Which way does the door fail, and does the person who owns the building know?
- Can the mechanical override be picked or bumped quickly?

## What to do

- Review the access list quarterly and remove leavers the day they leave.
- Give each user their own credential; never share codes between people.
- Protect the app and the controller with a second factor and a unique password.
- For offices: badge plus PIN on sensitive doors, and doors that log entries with times.
- Physically: check the cylinder, the strike plate and the frame. Most locks are defeated there
  rather than in the app.

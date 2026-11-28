---
title: "Robot vacuums and domestic robots"
layout: "device"
category: "robot"
envs: ["home", "office"]
weight: 180
summary: "A camera and a map of your floor plan on wheels, connected to a cloud account, that moves through every room in the building."
issues: []
tags: ["lidar", "mapping", "cloud", "camera", "iot"]
red_blue:
  - attack: "Download the floor plan from a cloud account protected by a reused password."
    defence: "Local-only mapping where supported; otherwise 2FA and a unique password."
  - attack: "Drive the camera-equipped model through the house at night."
    defence: "Remote viewing off, camera physically blocked, no-go zones configured."
  - attack: "Let a contractor's device stay connected to the corporate network after the contract ends."
    defence: "Guest network, documented, removed on contract end."
---

## How it works

A robot vacuum navigates with **LiDAR**, a camera, or both. To do that it builds a map: walls, door
openings, furniture, and — by implication — the layout of the building and the size of each room.
Most modern models upload that map to a vendor cloud so you can see it in an app and set no-go
zones.

Some models carry a camera for obstacle recognition, and a smaller number support a remote viewing
feature, ostensibly to check on pets. That is a camera on a mobile platform that can be driven to
any room in the house.

## What's inside

- A floor plan, stored locally and usually in a vendor cloud
- A camera or LiDAR, and on some models a microphone
- A phone app with account credentials and remote control
- A Wi-Fi connection, and firmware updated through the app
- A schedule, which is also an occupancy signal
- A virtual assistant integration, so a third party can start it

{{< env home >}}
### What goes wrong at home

- The map in the cloud is a floor plan of the house, with room names, uploaded under an account
  protected by a reused password.
- A camera-equipped model with remote viewing enabled, which is a mobile camera in bedrooms and
  bathrooms.
- The robot given access to the whole house including the bathroom, because restricting it was
  fiddly.
- Firmware that stops being updated when the model is superseded, while the device keeps working.
- The schedule revealing when the house is empty — a robot that runs at 9am every weekday.
- A voice assistant integration nobody remembers granting, which lets a compromised assistant start
  the robot and, on some models, use its camera.

### What people usually miss

**The map is the asset.** Not the vacuum. A floor plan with room labels and dimensions is a
reconnaissance document, and it is sitting in a cloud account next to your email address.
{{< /env >}}

{{< env office >}}
### What goes wrong in an office

- The same device, in an open-plan office, mapping the layout of the floor including the server
  room door and the meeting room walls.
- On the corporate Wi-Fi, because guest onboarding was inconvenient, with no patch discipline.
- Managed by a facilities contractor's app, on the contractor's account, so the organisation has no
  visibility and no ability to remove access.
- A camera model driving around after hours in a building with confidential whiteboards.
- The vacuum's map used as the basis for space-planning decisions, which is employee monitoring by
  another name.

### The office-specific failure

**The contractor's account.** The device is owned by a cleaning company, configured on their phone,
and connected to your network. When the contract ends, the device and its map stay connected.
{{< /env >}}

## What to check

- Which account controls the device, and who else can see the map?
- Does the model have a camera, and is remote viewing or "pet check" enabled?
- Is it on the main network or an isolated one, and does it need internet access at all?
- Who maintains the firmware, and is the model still supported?

## What to do

- Turn off cloud mapping if the device supports local-only mode; otherwise lock the account down
  with a unique password and second factor.
- Disable remote camera viewing, and physically block the camera if the model has one and you do not
  need it.
- Put it on the IoT network with outbound access only.
- Keep it out of bathrooms and bedrooms, using the app's no-go zones — that is a privacy decision
  made once, not a daily one.
- In an office: the device belongs to whoever owns the contract, but the network belongs to you.
  Guest network, documented, removed when the contract ends.

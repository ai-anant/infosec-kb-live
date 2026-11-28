---
title: "Cameras, doorbells and the recorder"
layout: "device"
category: "camera"
envs: ["home", "office"]
weight: 70
summary: "A lens pointed at something valuable, a network stack written by a hardware company, and a design decision about whether the video goes to a cloud or opens a port in your wall."
issues: ["home/issues/camera-default-password"]
tags: ["rtsp", "onvif", "nvr", "cloud", "p2p"]
tech: ["technologies/tls"]
red_blue:
  - attack: "Find the camera in a scan and log in with the password from the manual."
    defence: "No inbound exposure; cloud relay or VPN only; credentials changed."
  - attack: "Factory-reset the doorbell from the pavement and pair it to another account."
    defence: "Mounted out of reach, tamper alerts on, and an account with 2FA."
  - attack: "Read six weeks of footage from the recorder on an admin page with a default password."
    defence: "Recorder on its own segment, unique credentials, and access to footage logged."
---

## How it works

A network camera is a small computer with a lens. It captures frames, encodes them (usually H.264
or H.265), and publishes the stream over **RTSP**, a protocol designed for exactly this. Discovery
and configuration usually happen over **ONVIF**, which is why so many cameras work with so many
recorders.

There are two ways to watch from outside the building, and the difference matters more than any
feature list:

- **Cloud relay** — the camera makes an outbound connection to the vendor, and your phone talks to
  the vendor. No inbound port, so the camera is not directly reachable, though the vendor is now in
  the path of your video.
- **Port forward or P2P identifier** — the camera is reachable directly, either by forwarding a
  port on your router or through a vendor "P2P" service that maps a serial number to your device.
  This is the design that ends up in a search engine.

Recording goes to an **NVR** or to an SD card, or nowhere. Most domestic setups record to a card and
call it a day.

## What's inside

- A web interface for configuration, with a factory account
- RTSP, ONVIF, often a mobile app, sometimes telnet or SSH left enabled
- A cloud account, or a P2P identifier, or a forwarded port
- Firmware from a vendor with a long history of unauthenticated remote code execution
- Motion detection, two-way audio, night vision, and sometimes pan-and-tilt motors
- On an NVR: a disk holding weeks of footage, and an admin password

{{< env home >}}
### What goes wrong at home

- The camera reachable from the internet by design, still on the password printed in the manual.
- Footage of a hallway, a living room, a child's bedroom, on a vendor's servers under an account
  secured by a password reused from somewhere else.
- Shared access granted by handing over the account password, so revoking one person means changing
  the password for everyone.
- The camera positioned to see into a neighbour's window, or a neighbour's camera seeing into yours
  — a social problem with a technical cause.
- A doorbell camera with a reset button at arm's reach from the pavement.
- The NVR in a cupboard with default credentials, holding six weeks of everything.

### What people usually miss

**A reset button is a takeover button.** Factory reset wipes the pairing and returns the device to
default credentials, ready for whoever pressed it. Physical access to a cheap camera outside the
house is not hard to get.

**Two-way audio works in both directions.** The same channel that lets you talk to a delivery driver
lets someone talk to whoever is in the room.
{{< /env >}}

{{< env office >}}
### What is different in an office

- It is not one camera, it is forty, on a recorder, on the corporate network, with the recorder's
  admin page reachable from a staff laptop.
- The recorder holds weeks of footage of everyone who works there — arrival times, conversations in
  corridors, who was in a meeting room with whom. That is employee monitoring data, with legal
  obligations attached, and it is usually protected by `admin/admin`.
- Cameras are often installed by a contractor who is given the network credentials to set them up,
  and who leaves with them.
- The camera VLAN is frequently the same VLAN as everything else, because "it's just video".
- Cloud-connected cameras phone home to a vendor in another jurisdiction, which may be a compliance
  problem before it is a security one.

### The office-specific failure

**The recorder as an insider tool.** Footage is a way to watch specific people, and access to the
recorder is rarely logged or reviewed. The threat here is not a foreign botnet; it is a manager, a
contractor, or a leaver with the admin password.
{{< /env >}}

## What to check

- From mobile data, can you reach the camera or recorder by public IP? If a login page appears, it
  is exposed.
- Are the credentials factory defaults, and is the admin password unique?
- Who has access to the app or recorder, and is that list current?
- Is recording continuous or event-based, and how long is footage kept?

## What to do

- Prefer cloud-relay cameras over port-forwarded ones, and never forward a camera port.
- Change the password, enable two-factor on the account, and revoke old shares.
- Isolate cameras on their own network segment, so a compromised camera cannot reach the laptop.
- Point cameras away from windows and neighbours, and be honest with the household about what is
  recorded.
- In an office: document what is recorded, why, who can view it, and how long it is kept — and put
  the recorder somewhere with its own credentials and its own login audit.

---
title: "Meeting room kit: screens, dongles and conference systems"
layout: "device"
category: "conferencing"
envs: ["office"]
weight: 130
summary: "The room where the most sensitive conversations happen, fitted out with devices that were installed by an AV contractor and have never been on an asset register."
issues: ["office/issues/unlocked-screens", "office/issues/badge-cloning"]
tags: ["teams-rooms", "zoom-rooms", "cast", "hdmi", "av"]
tech: ["technologies/tls"]
red_blue:
  - attack: "Cast to the boardroom screen from the guest network during an all-hands."
    defence: "PIN or approval for wireless presentation; the room on a separate network."
  - attack: "Use the room's calendared service account to join meetings it should not see."
    defence: "A role account owned by IT, with its own credentials and a documented owner."
  - attack: "Watch through the room camera that nobody covers."
    defence: "Physical shutters, and cameras not powered when the room is empty."
---

## How it works

A modern meeting room is a small computer with a screen. Under the branding it is usually Windows
or Android running a conferencing client, with a touch panel on the table, a camera and microphone
array on the wall, and a controller that is a network device in its own right.

Three mechanisms recur:

- **Room systems** (Teams Rooms, Zoom Rooms) run under a service account that owns the calendar for
  the room. Anyone who can add a meeting to that calendar can make the room join it, and anyone with
  the admin credentials can watch through its camera.
- **Wireless presentation** — Miracast, AirPlay, Chromecast or a vendor dongle — accepts a
  connection from anyone who can reach the room's address, often with a four-digit code displayed on
  the screen that is only useful if someone in the room reads it out.
- **HDMI and USB**, the physical path. A dongle left in the table, a cable for the guest speaker's
  laptop, a USB port that is also a data port.

The microphone array is worth naming separately: it is designed to pick up every voice in the room,
and it is connected to a cloud service that transcribes.

## What's inside

- A Windows or Android computer with a browser, an account and a calendar
- A camera with privacy shutter, if you are lucky
- A microphone array with beamforming and noise suppression
- A touch panel with an admin interface and often a default password
- Wireless presentation receivers accepting connections from the local network
- A USB port in the table, which is connected to the room computer
- A service account with calendar access to everything the room is invited to

{{< env office >}}
### What goes wrong in an office

- The room system signed into a departing employee's account, so the room's access to the calendar
  dies when they do — or lives on until someone notices.
- The touch panel on the wall with an admin menu and a default password, reachable by anyone who
  walks past.
- Wireless presentation open to the guest network, which has been used to display convincing fake
  login pages during town halls.
- A room computer that is really a Windows desktop, logged in as a service account, left unlocked
  with a full browser session between meetings.
- USB ports in the table connected to a machine that trusts whatever is plugged in.
- The camera that is never physically covered, in a room that is booked all day.

### The office-specific failure

**Transcription by default.** The conferencing platform transcribes, summarises and stores meeting
content in a vendor cloud. The room is where the most candid conversations happen, and the default
setting is "record and remember".
{{< /env >}}

## What to check

- Which account does the room system use, and who can administer it?
- Does the touch panel have a password, and is it the default?
- Can a phone on the guest network cast to the screen?
- Is the camera covered when the room is not in use, and is there a hardware shutter?
- Are meetings recorded or transcribed by default, and who can retrieve them?

## What to do

- Give rooms their own service account, owned by IT, with a documented owner — never a person's.
- Change touch panel and room system admin passwords, and put them behind MFA where the platform
  allows it.
- Require a PIN or an approval step for wireless presentation.
- Cover cameras physically, and make "no recording by default" a configured default rather than a
  request.
- Disable USB data ports in the table where power-only is enough.
- Include the AV kit in the asset register and the patch cycle. It is a computer.

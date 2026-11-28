---
title: "The camera by the door is still on the box password"
slug: "camera-default-password"
env: "home"
room: "Front door"
device: "Doorbell camera / IP camera"
severity: "high"
weight: 20
effort: "low"
summary: "Most home cameras are reachable from the internet on purpose — that is how you watch them from your phone. Factory credentials on a device that is reachable by design is the single most exploited combination in consumer security."
tags: ["iot", "default-creds", "camera", "cloud"]
references:
  - title: "CISA: Secure Your IoT Devices"
    url: "https://www.ncsc.gov.uk/guidance/smart-devices-in-the-home"
    kind: "guidance"
  - title: "Mirai source code analysis — how camera botnets are built"
    url: "https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis"
    kind: "paper"
red_blue:
  - attack: "Scan for exposed cameras, log in with the credentials from the manual, and watch the hallway."
    defence: "Credentials changed, camera on the IoT network, no inbound port forward."
  - attack: "Factory-reset the doorbell from the pavement and re-pair it to your account."
    defence: "Mounted out of arm's reach, tamper alerts on, account protected by 2FA."
  - attack: "Read the feed through a shared vendor account that was handed around by password."
    defence: "Per-person app access so one revocation does not require a password change for everyone."
---

## What this is

A camera that lets you check the front door from your phone has to be reachable from outside your
house. There are two ways manufacturers do that: a cloud service that the camera connects out to,
or an open port on the camera that you connect in to. Older and cheaper devices often do the
second, with a web interface protected by `admin` and whatever the default password is — usually
printed in the manual and identical across the product line.

A doorbell camera also lives outside the house, at ground level, where its reset button is
reachable by anyone who walks up to it.

## Why it matters here

The camera watches a door. That means it sees arrivals, departures, who lives there, when the
house is empty, and what the inside of the hallway looks like when someone comes in. Video from a
compromised camera is not a privacy abstraction; it is a live feed of your house.

And unlike most devices, it does the work of being findable for the attacker. Scanning the whole
IPv4 internet for cameras takes hours on a modest connection.

## How it actually gets abused

- The Mirai family and its descendants — dozens of variants still active — exist almost entirely
  to find cameras and routers with default credentials and add them to a botnet. The camera is
  conscripted as attack traffic; the video feed is a bonus.
- "Camera directory" sites index exposed feeds by country and city. Search for one and you will
  find working feeds from thousands of homes.
- A compromised camera is a foothold on the home network, not a closed appliance. The same
  web interface that shows video often has a firmware update page and command execution.
- Physical access matters too: a factory reset on a doorbell camera wipes its pairing and puts it
  back on default credentials, ready for whoever reset it.

## What you should do

1. Open the camera's app and check whether the device password was ever changed from the default.
   Most apps set one for you; the ones that do not are the ones to worry about.
2. Change it, and make it unique — not the Wi-Fi password, not the one you use elsewhere.
3. Turn on **two-factor authentication** on the camera account if the vendor offers it. This is
   the control that stops credential stuffing from working at all.
4. Check whether the camera exposes a port. If the app works only through a cloud service, that
   is the safer design; if the manual mentions a local port or DDNS address, that is the risky one.
5. Keep the firmware current. Camera firmware updates mostly fix exactly this class of problem.
6. If the camera is on your main Wi-Fi, move it. A separate guest network for cameras and other
   smart devices limits what a compromised camera can reach.
7. Share access through the app's own sharing feature, never by giving someone the account
   password.

## How to check

From outside your home network — mobile data, not house Wi-Fi — try to reach the camera by your
public IP address and its port. If a login page appears, the camera is directly exposed to the
internet. It should not be.

Also check who has access: most camera apps list every account that can view the feed. Look for
accounts you did not add.

## If it's already happened

Change the camera password from another device, then remove and re-add the camera in the app so
a new pairing key is generated. Revoke all shared access. Check the router's connected-device list
for anything new, and change the Wi-Fi password.

If the camera faces into the house, treat anything it could have seen as seen: alarm codes, keys,
schedules. That is a physical-security question as much as a digital one.

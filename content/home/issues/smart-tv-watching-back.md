---
title: "The television that watches back"
slug: "smart-tv-watching-back"
env: "home"
room: "Living room"
device: "Smart TV and streaming stick"
severity: "medium"
weight: 15
effort: "low"
summary: "A computer with a microphone in the remote, an app store nobody audits, a payment method on file, and a business model built on knowing what the household watches."
tags: ["smart-tv", "acr", "casting", "privacy"]
references:
  - title: "NCSC: smart devices in the home"
    url: "https://www.ncsc.gov.uk/guidance/smart-devices-in-the-home"
    kind: "guidance"
  - title: "CISA: home network security"
    url: "https://www.cisa.gov/news-events/news/home-network-security"
    kind: "guidance"
red_blue:
  - attack: "Fingerprint the screen across every input and report viewing behaviour to an analytics partner."
    defence: "Automatic content recognition switched off \u2014 and re-checked after each firmware update."
  - attack: "Push content to an open casting receiver from anything on the same network."
    defence: "Casting disabled or PIN-protected; TV on the guest network rather than the main one."
  - attack: "Install an off-store app that has access to the TV's account and payment method."
    defence: "Store-only installation, no payment method on the TV account."
---

## What this is

The television in the corner stopped being a screen several years ago. It runs Android, Tizen or
webOS — a full operating system with an app store, a browser in most cases, and a network
connection that stays up when the set is "off". The remote control contains a microphone that
streams to a cloud service the moment a button is held.

The other half of it is commercial rather than technical. Most sets ship with **automatic content
recognition**: the TV fingerprints what is on screen, down to the frame, and reports what was
watched and for how long. It works across inputs, so it does not only see the streaming apps — it
sees the games console, the aerial, and anything else plugged into the back.

## Why it matters here

It is the biggest screen in the house, in the room where the household gathers, signed into the
accounts everyone shares. It is also the device people trust most and think about least: nobody
applies a security update to a television.

Three things make it a home problem specifically. It is **on the family network** with everything
else. It **holds the household's payment method**, because that is how subscriptions work. And it
**casts**, which means it accepts connections from anything on the same Wi-Fi — including a
compromised phone or a guest's laptop.

## How it actually gets abused

- **Viewing data as a product.** The fingerprinting described above was the subject of a 2017 US
  Federal Trade Commission action against a television manufacturer, which settled over collecting
  viewing histories without adequate consent. The practice is now disclosed, buried, and on by
  default.
- **Preinstalled apps with broad permissions.** Sets ship with software that cannot be removed, has
  not been updated since manufacture, and asks for account, location and microphone access.
- **Open casting.** Chromecast, AirPlay and Miracast receivers accept connections from the local
  network. Anyone who joins the Wi-Fi — a guest, a contractor, a compromised smart plug — can push
  content to the screen. It has been used to display convincing fake login pages during meetings.
- **Sideloading on Android TV.** A browser plus an APK file equals an app from outside the store,
  installed on the device that holds a payment method.
- **The microphone remote.** It sits on a coffee table and listens for a wake word. Misheard wake
  words transmit, and the recording is stored against an account.
- **No more updates.** Televisions typically receive firmware for two or three years. A set bought in
  2021 is now an unpatched network host in the living room, and nobody replaces a television for
  security.

## What you should do

1. Open the privacy settings and turn off **automatic content recognition** — labelled "viewing
   data", "live TV plus", "ACR" or a named analytics partner depending on the brand. Check it again
   after any firmware update, because updates re-enable it.
2. Review the accounts signed into the TV. Use a household or purpose-made account, not someone's
   personal one, and remove stored payment methods where the platform allows it.
3. Turn off voice features on the remote if you do not use them, and take the batteries out when it
   is not needed.
4. Disable casting if the set offers it, or require a PIN. If you need it, know that anyone on the
   network can use it.
5. Do not install apps from outside the store, and uninstall anything preinstalled that you cannot
   explain.
6. Put the TV on the guest or IoT network rather than the one the work laptop uses. Most routers
   make this a five-minute job.
7. When the set stops receiving firmware updates, treat it as a dumb screen: disconnect it from the
   network and use a streaming stick you can replace.

## How to check

Look for a privacy or "smart TV experience" menu and read every toggle. The ones to look for are
viewing-data collection, personalised advertising, voice recognition and "improve our services".

Then check the casting receiver: from a phone that is on the network but not signed into the TV's
account, see whether the screen appears as a cast target. If it does, that is the finding.

Finally, check the last firmware update date in the settings. If it is older than the model's support
window, no amount of configuration fixes it.

## If it's already happened

Reset the account password and sign out all devices from the account's security page — a TV signed
into a compromised account is a TV that can be used to watch, listen and, on some platforms, buy.

Remove stored payment methods, and review purchases for anything the household did not buy. Then
disconnect the set from the network, factory reset it, and reconnect it to the IoT network only.

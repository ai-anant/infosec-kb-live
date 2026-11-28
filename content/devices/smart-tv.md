---
title: "The smart TV and what is plugged into it"
layout: "device"
category: "display"
envs: ["home", "office"]
weight: 80
summary: "A computer running an app store, with a microphone in the remote and a business model built on knowing what you watch in order to sell that knowledge."
issues: ["home/issues/smart-tv-watching-back"]
tags: ["smart-tv", "acr", "chromecast", "airplay", "hdmi-cec"]
red_blue:
  - attack: "Fingerprint the screen and sell the viewing history."
    defence: "Automatic content recognition off, re-checked after firmware updates."
  - attack: "Push a fake login page to the meeting room screen through an open cast receiver."
    defence: "Casting disabled or PIN-protected, and the display on the guest network."
  - attack: "Install an off-store app with access to the account and payment method."
    defence: "Store-only installation; no payment method on the TV account."
---

## How it works

A smart TV is an Android, Tizen or webOS computer with a panel attached. It has a store, apps, a
network connection and a remote control that often contains a microphone. The remote's microphone
streams to the TV, which sends it to a cloud service for voice search — so the microphone is in the
room whether or not the TV is showing anything.

The commercial mechanism worth understanding is **automatic content recognition** (ACR). The TV
samples what is on screen, fingerprints it, and reports what you watched, when, and for how long.
It is on by default on most sets, buried in privacy menus, and it works on HDMI input too — not
just the streaming apps.

Two casting protocols matter technically. **Chromecast** and **AirPlay/Dial** let a device on the
same network push content to the screen. Convenient, and by default not authenticated: anyone who
joins the Wi-Fi can cast to the lobby display.

**HDMI-CEC** lets devices on the same HDMI chain control each other — the stick can turn the TV on,
switch inputs, and in some configurations send commands up the chain.

## What's inside

- A network stack, an app store, and preinstalled apps you cannot remove
- A microphone in the remote, and on some models in the panel
- ACR fingerprinting, on by default, reporting viewing behaviour
- Casting receivers accepting connections from the local network
- USB ports that can install an app or firmware from a stick
- A "hotel mode" or "store mode" that can expose debugging interfaces
- On Android TV: sideloading, and a browser that can be installed

{{< env home >}}
### What goes wrong at home

- ACR left on, so the household's viewing habits are a product, on every input including the games
  console and the local news.
- The microphone remote sitting on a coffee table, listening for a wake word that is not always the
  one you expect.
- A preinstalled app with broad permissions that cannot be uninstalled, on a device that has not
  been updated since purchase.
- Casting open to the network, so a visitor — or a compromised smart device — can put something on
  the screen.
- Apps installed for a child that ask for a profile, an email address and a birth date.
- The TV as the household's streaming account holder, with the payment method attached and no
  individual profiles, so recommendations and purchases are shared by everyone.

### What people usually miss

**The TV is often the oldest unpatched computer in the house.** Televisions get two or three years
of firmware and then nothing, and unlike a laptop nobody thinks to replace it for security.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The boardroom display is signed into somebody's personal streaming account, and stays that way
  through every confidential presentation that follows.
- Casting is open, so anyone on the guest network can push a screen. This has been used for
  everything from pranks to displaying a convincing fake login page during an all-hands.
- Digital signage in reception is a networked computer with a browser, often managed by marketing
  with an admin password that marketing has forgotten.
- Some conference room systems are full Windows machines with a browser, email and a logged-in
  session, mounted on a wall in a room visitors are left alone in.
- The microphone-in-remote problem, in the room where strategy is discussed.

### The office-specific failure

**The display is on the guest network and the corporate network at once.** A TV that joins the
corporate Wi-Fi for casting also becomes a client that the corporate network trusts, with the
update history of a television.
{{< /env >}}

## What to check

- Is ACR (sometimes called "viewing data", "live TV plus" or "Samba TV") enabled?
- Which accounts are signed in, and are any of them personal?
- Can a device on the guest network cast to the screen?
- How long since the last firmware update, and is one still being produced?

## What to do

- Turn ACR off in the privacy settings, and check it again after a firmware update.
- Use the mute switch on the remote, or remove the batteries when it is not needed.
- Keep the TV on the guest or IoT network, never the one the work laptop uses.
- Disable casting, or require a PIN, where the vendor allows it.
- In an office: sign the display into a purpose-made account, not a person's, and put signage on its
  own network with its own update routine.

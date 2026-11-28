---
title: "Games consoles"
layout: "device"
category: "console"
envs: ["home", "office"]
weight: 150
summary: "A always-on computer in the living room with a payment method, a chat system, and a browser nobody remembers is there."
issues: []
tags: ["console", "accounts", "payments", "voice-chat", "firmware"]
red_blue:
  - attack: "Use the account every household member shares, with a payment method attached."
    defence: "Individual accounts, purchase PIN, and no stored card."
  - attack: "Reach internal services from a console that was put on the corporate network for updates."
    defence: "Guest or IoT network, firmware kept current."
  - attack: "Talk a child into something over open voice chat."
    defence: "Friends-only chat, and a conversation about strangers that predates the incident."
---

## How it works

A console is a fixed-function computer with a store, an account, a party chat system and —
importantly — a full browser in most cases. It stays on in a low-power state with a network
connection, so it can download updates and games while nobody is using it.

The account is the security boundary. It holds the payment method, the purchase history, the friends
list and, on modern consoles, the subscription. Sharing an account between households is common and
turns a personal login into a shared credential with no way to revoke one person.

Voice chat is worth naming. A console in a living room with an open microphone and a party of
strangers is a listening and speaking surface, and children use these devices constantly.

## What's inside

- A store account with a stored card and a purchase history
- Party and voice chat, open by default in many games
- A browser, sometimes hidden in a menu
- A friends list that reveals real names and sometimes location
- Network services that accept inbound connections for multiplayer
- Parental controls, which exist and are rarely configured

{{< env home >}}
### What goes wrong at home

- One account shared across siblings, cousins and a friend's console, so a dispute becomes a
  password change that locks everyone out.
- A payment method stored on the account, and a child who knows the PIN.
- In-game purchases and "free" currency offers that are phishing pages with a game skin.
- Voice chat with strangers, which is a grooming and harassment surface for children, not a
  hypothetical one.
- A console on the same network as everything else, with UPnP opening ports on its behalf.
- The account's email is a shared family address, so password reset goes to a parent who does not
  notice.

### What people usually miss

**Consoles are computers with browsers.** A child following a link in a chat message is browsing the
web on a device the household thinks of as a toy.
{{< /env >}}

{{< env office >}}
### What goes wrong in an office

The console in the break room or the "wellbeing area" is the same device with different stakes.

- Signed into somebody's personal account, with their payment method, in a room with contractors and
  visitors.
- On the corporate network because it needed internet — and therefore able to reach internal
  services, with the patch discipline of a games console.
- Voice chat open, in a room where people take calls and discuss work.
- Streaming apps on it signed into a shared account that the whole office uses, so viewing history
  and recommendations are a shared identity.
- Firmware updates that are never applied because nobody thinks of it as IT equipment.

### The office-specific failure

**The entertainment device as a network host.** It is on the corporate VLAN, it accepts inbound
connections, and it has not had a security update in a year because updates require a controller to
be found.
{{< /env >}}

## What to check

- Which account is signed in, and is there a stored payment method?
- Are parental controls or content restrictions set, and is voice chat restricted?
- Is the device on the guest/IoT network or the main one?
- Is it on the asset register, and is it patched?

## What to do

- Give each person their own account; use the family or sub-account features rather than sharing.
- Remove stored payment methods, or require a PIN for purchases.
- Restrict voice chat to friends for children, and talk about strangers in chat the way you would
  about strangers anywhere.
- Put consoles on the guest/IoT network and turn UPnP off on the router.
- In an office: guest network, no personal accounts, and add it to the list of things that get
  firmware updates.

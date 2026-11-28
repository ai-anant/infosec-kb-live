---
title: "The router nobody has ever logged into"
slug: "router-never-configured"
env: "home"
room: "Living room"
device: "ISP router / gateway"
severity: "high"
weight: 10
effort: "low"
summary: "The box the ISP sent is a small computer with a web interface, an admin password, and remote management switched on. Most people never open it once."
tags: ["network", "default-creds", "firmware", "upnp"]
references:
  - title: "CISA: Secure Your Home Network"
    url: "https://www.cisa.gov/news-events/news/home-network-security"
    kind: "guidance"
  - title: "Understanding the Mirai Botnet (USENIX Security '17)"
    url: "https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis"
    kind: "paper"
  - title: "Shadowserver: router and IoT exposure reports"
    url: "https://www.shadowserver.org/what-we-do/network-reporting/"
    kind: "data"
red_blue:
  - attack: "Log in with the admin password printed on the router's own sticker."
    defence: "Unique admin password, stored in a manager \u2014 not on a note beside the router."
  - attack: "Change the DNS server the router hands out, so bank names resolve to an attacker's copy of the login page."
    defence: "Fixed, monitored resolvers; check the DHCP DNS setting after any router change."
  - attack: "Ask UPnP to open a port, exposing an internal service without a human deciding."
    defence: "UPnP off unless a specific device needs it, and the forward list reviewed."
  - attack: "Exploit an abandoned firmware on a router the vendor stopped supporting years ago."
    defence: "Replace at end of support \u2014 roughly five years \u2014 and enable automatic updates."
---

## What this is

The router is the machine your internet connection arrives at. It does three things: it holds
the connection, it runs the Wi-Fi, and it has an administrative web page where all of that can be
changed. That page is protected by a password. On the model most people own, the password is
printed on a sticker on the back, the same password is used on thousands of identical units, and
remote management — a feature so the ISP can fix things without visiting — is enabled by default.

None of this is malice. It is a device built to be installed by a courier and never touched again.

## Why it matters here

Everything in the house sits behind it. Cameras, laptops, phones, the child's tablet, the work
laptop on a Friday evening. If someone controls the router they do not need to break into any of
those devices — they can point them somewhere else. Changing the router's DNS setting is enough
to send a household to a convincing copy of their bank's website while the address bar reads
correctly.

It is also the single most reachable thing in the house. Your other devices sit behind it and are
not directly addressable from outside. The router is.

## How it actually gets abused

- **Mirai (2016)** assembled a botnet largely from consumer routers and cameras still using
  factory credentials, then used it to knock major sites offline. The code was published; the
  approach never stopped working.
- **VPNFilter (2018)** is estimated to have infected over half a million routers in 54 countries,
  surviving reboots and able to intercept traffic passing through them.
- **UPnP**, on by default on most consumer routers, lets any device on the network ask the router
  to open a port to the internet. Malicious software uses it to make itself reachable.
- **DNS hijacking** at the router is the quiet one: no malware on any device, no strange app, just
  a changed setting that outlives every cleanup attempt on the computers behind it.

## What you should do

1. Find the router. Turn it over, read the label: the admin address (often `192.168.0.1` or
   `192.168.1.1`), the admin username, and the factory password.
2. Log in, and change the admin password to something long and unique. Put it in a password
   manager, not on a note next to the router.
3. Turn **WPS** off. It exists so people can join Wi-Fi with a PIN, and the PIN is attackable.
4. Turn **remote management** and any "cloud access" to the router off, unless your ISP genuinely
   needs it — and ask them if they do.
5. Turn **UPnP** off unless a console or a specific app needs it. If something breaks, turn back
   only that one feature.
6. Check for **firmware updates** and switch on automatic updates if the router offers them.
7. If the router is more than about five years old, or the manufacturer has stopped shipping
   updates for it, replace it — or put it in modem-only mode and buy a router that gets updates.

## How to check

Log in and open the list of connected devices. Count them. A modern household is usually between
eight and twenty. Anything you cannot account for is worth chasing down before assuming a
neighbour.

Then check the router's own settings for three things: is remote management on, is UPnP on, and
what DNS servers is it handing out. If the DNS servers are not your ISP's and not ones you chose,
that is a finding, not a preference.

## If it's already happened

Factory-reset the router using the physical reset button, then do the settings above before
reconnecting anything. Change the Wi-Fi password, which disconnects every device and every
unknown one with it.

Then assume credentials were exposed: change the password on your primary email first, then
banking, then anything that shares a password with those. Check the router's DNS settings again
after a week — if they have changed back, the problem is a device inside the house, not the router.

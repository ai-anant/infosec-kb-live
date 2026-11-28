---
title: "The router and the Wi-Fi it runs"
layout: "device"
category: "network"
envs: ["home", "office"]
weight: 10
summary: "One box that routes, hands out addresses, runs the wireless, and holds the admin password nobody has changed. The most reachable thing in any building."
issues: ["home/issues/router-never-configured", "home/issues/work-laptop-on-home-network", "office/issues/guest-wifi-password"]
tags: ["nat", "dhcp", "wpa", "wps", "upnp"]
tech: ["technologies/wifi"]
red_blue:
  - attack: "Log in with the admin password printed on the case, which is identical across the product line."
    defence: "Unique admin password in a manager; a guest network that is genuinely isolated."
  - attack: "Join with the shared pre-shared key and ARP-spoof the gateway for everyone else."
    defence: "Rotation of the passphrase, or 802.1X so each device authenticates separately."
  - attack: "Reach the router from the internet through the ISP's remote management channel."
    defence: "Remote management and TR-069 off unless the provider can justify it in writing."
---

## How it works

A router is a small computer with two jobs. It **routes** — it holds the one public address your
provider gives you and shares it among everything inside the building using NAT, which is why your
laptop has an address like `192.168.1.42` that means nothing on the internet. And it **bridges**
— it runs a radio and speaks 802.11 to every phone, laptop, camera and printer in range.

Three small services make it work, and each is worth knowing by name:

- **DHCP** hands out addresses, and by extension tells every device which DNS server to believe.
- **DNS** is the phone book. Whoever controls it decides what happens when you type a bank's
  address, which is why it is the quietest thing an attacker can change.
- **UPnP** lets a device inside ask the router to open a hole to the outside, without a human.

Wireless authentication is a handshake: the device proves it knows the password without sending it,
then both sides derive a per-session key. With one shared password (WPA2-PSK, still what most
homes and many offices use), every device on the network derives from the same secret — so one
leaked password is every device.

## What's inside

- A web admin interface, usually on port 80 or 443, with a factory password
- Firmware that is rarely updated and often abandoned within five years
- A port-forwarding table, a UPnP service, sometimes a VPN server and a USB share
- For ISP-supplied units, a management channel (TR-069) that lets the provider reach in
- For office units, a controller or cloud account that holds every site at once

{{< env home >}}
### What goes wrong at home

- One password, set years ago, shared with visitors, contractors and the neighbours.
- WPS left on. The eight-digit PIN is attackable in hours with a phone and a script.
- UPnP opening holes for a console or a game, and staying open long after.
- ISP remote management enabled, so someone outside the house has a standing credential.
- Firmware from 2019, because the update button has never been pressed.
- The router sitting where its factory label can be photographed through a window.

### What people usually miss

**"I changed the Wi-Fi password" is not "I changed the admin password."** They are two different
logins, and only the first one is memorable.

**A guest network that is not isolated is just a second password.** Most consumer routers offer
"client isolation" as a separate checkbox, and it is often off.

**Resetting the devices does not fix a router compromise.** If DNS was changed at the router, every
machine behind it still points at the attacker's resolver after a factory reset.
{{< /env >}}

{{< env office >}}
### What is different in an office

- Corporate Wi-Fi should use 802.1X — each device authenticates with its own certificate against
  a RADIUS server, so there is no shared secret to leak. Where that exists, the shared-password
  SSIDs are the ones that get attacked: guest, IoT, printer, "legacy".
- Access points are managed by a controller or a cloud dashboard, which means one account owns
  every site the organisation has. That account is a tier-zero asset and is almost never treated
  as one.
- Staff fix weak Wi-Fi by plugging in a cheap router from home. That rogue access point broadcasts
  the corporate SSID, sits outside every policy, and is discovered months later.
- Management interfaces (switches, APs, the controller) are frequently on the same flat network as
  the staff laptops, reachable with a default password.

### The office-specific failure

**The SSID nobody switched off.** An old WPA2-PSK network, still broadcasting, still valid, using
a password that appeared in a training deck in 2021. It bypasses the 802.1X deployment entirely,
and it is invisible in any report that lists "wireless security: 802.1X — compliant".
{{< /env >}}

## What to check

- Log into the admin page. If the factory password still works, that is the finding.
- Look at the port-forward list. Every entry should be something you can explain out loud.
- Confirm WPS and UPnP are off.
- Count the devices in the client list and account for each one.
- For offices: list every SSID that is broadcasting, and check which ones use a shared key.

## What to do

- Change the admin password, and store it somewhere that is not a sticker.
- Turn off WPS, UPnP and remote management unless something specific needs them.
- Put smart devices on an isolated network with client isolation on.
- Keep firmware current, and replace the unit when the vendor stops shipping updates.
- In an office, treat the wireless controller account as an admin account: MFA, no shared logins,
  and an inventory of every site it can reach.

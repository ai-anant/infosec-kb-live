---
title: "The desk phone"
layout: "device"
category: "telephony"
envs: ["office", "home"]
weight: 120
summary: "A VoIP handset is a Linux device on the corporate network with a web interface, a default password, and a microphone that is never quite off."
issues: ["office/issues/mfp-default-admin"]
tags: ["sip", "voip", "poe", "vlan", "eavesdropping"]
red_blue:
  - attack: "Open the handset's web interface with the factory password and take the extension."
    defence: "Credentials changed centrally through provisioning."
  - attack: "Capture SIP traffic on a flat network and replay the registration."
    defence: "Voice on its own VLAN, SIP over TLS, media encrypted where it matters."
  - attack: "Be provisioned as a colleague's phone because the provisioning server trusts anyone."
    defence: "Authenticated provisioning, firmware signed by the vendor."
---

## How it works

A modern office handset is a small computer running a **SIP** client. It registers with a PBX —
on-premise or hosted — over UDP or TLS port 5060/5061, and the media, the actual voice, flows over
RTP on a wide range of UDP ports.

Because it is a network device, it has an IP address, a web server for configuration, and usually a
provisioning server it trusts to hand it settings on boot. That provisioning step is where the
extension number, password and server address come from, and it is often unauthenticated — any
device on the network can claim to be a phone and be provisioned.

Power arrives over the network cable (PoE), which is why phones survive a power cut in buildings with
a UPS, and why they sit on network ports in every room, including meeting rooms and corridors.

## What's inside

- A web admin interface, almost always with a factory password
- A SIP account with credentials, in a configuration file
- A speakerphone that can be enabled remotely, on some models
- A directory of colleagues' extensions
- A provisioning server trust relationship
- A second Ethernet port for the desk PC, which is a common plug-through design

{{< env office >}}
### What goes wrong in an office

- Handsets on the same flat network as workstations, with default `admin/admin` web logins — one of
  the most consistently found issues in internal penetration tests.
- SIP traffic unencrypted, so calls and credentials are readable by anyone who can capture traffic
  on the voice VLAN, which is frequently the data VLAN.
- The pass-through port: laptop plugs into phone, phone plugs into wall. That makes the phone the
  network access point for the desk, and its configuration part of the user's path to the network.
- Provisioning that trusts anything, so a device on the network can be given a colleague's extension
  and receive their calls.
- Voicemail portals reachable from outside with a PIN, which is a four-digit password protecting
  recorded conversations.
- Toll fraud: a compromised PBX or extension makes international calls at the organisation's
  expense, often discovered on the bill.

### The office-specific failure

**The conference phone in the room where the board meets.** A speakerphone with a web interface and
a default password, permanently on, in a room where the most sensitive conversations happen.
{{< /env >}}

{{< env home >}}
### What goes wrong at home

- A VoIP adapter or softphone supplied by a service provider, with the admin page on the home network
  and the factory password intact.
- The home office phone sharing a network with cameras and consoles.
- Voicemail PINs that are the last four digits of the number.
- A home-office PBX (an old Asterisk or FreePBX box) exposed to the internet so calls can come in —
  a classic route to international toll fraud.

### The home-specific failure

**The hobby PBX.** A home lab SIP server with a public address and one weak extension password is
found by scanners within hours and used to call premium numbers overnight.
{{< /env >}}

## What to check

- Do the phones answer on a web interface, and does the default password work?
- Is SIP signalling encrypted, and is media encrypted where it matters?
- Can you reach the voicemail portal from outside, and what is the PIN policy?
- Is the provisioning server authenticated, or does it trust anything that asks?

## What to do

- Change every handset's admin password; do it centrally through provisioning if the estate is large.
- Put voice on its own VLAN, separate from data and from management.
- Use TLS for SIP and require strong voicemail PINs, with lockout.
- Disable the PC pass-through port if it is not needed.
- In a home office: do not expose a PBX to the internet; use the provider's hosted service.

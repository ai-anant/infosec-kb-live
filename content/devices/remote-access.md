---
title: "Remote access: VPN and ZTNA"
layout: "device"
category: "network"
envs: ["office"]
weight: 25
summary: "The one door into the network that faces the internet. Everything about it is a trade between making it usable for staff and keeping it shut for everyone else."
issues: ["office/issues/vpn-without-mfa"]
tags: ["ipsec", "ssl-vpn", "ztna", "split-tunnel", "posture"]
tech: ["technologies/tls"]
red_blue:
  - attack: "Log in to the VPN portal with a password alone."
    defence: "MFA enforced on every path, with no exception list."
  - attack: "Send push prompts until someone approves."
    defence: "Number matching, or hardware keys for administrators."
  - attack: "Use the old VPN that is still licensed, still accepting connections, and excluded from the MFA policy."
    defence: "Retired means decommissioned, not merely superseded."
---

## How it works

Two families. **IPsec VPN** builds an encrypted tunnel between a device and a gateway using IKE for
key exchange, with authentication by pre-shared key, certificate, or user credentials. **SSL/TLS
VPN** runs a portal in a browser or a small client that establishes a TLS tunnel — easier through
firewalls, easier to deploy, and indistinguishable from a website, which is exactly what makes it
phishing-friendly.

Either way, the result is a tunnel, and then the policy question: what can the tunnel reach? **Full
tunnel** sends all traffic through the office, so inspection and filtering apply and the user's
home network is bypassed. **Split tunnel** sends only corporate traffic through, which is faster and
means the user's other traffic is unprotected by your controls.

**ZTNA** replaces the tunnel with per-application access. A connector sits next to the application,
the user authenticates to an identity-aware proxy, and policy decides per app, per device, per
identity. No broad network position, so a compromised laptop is not inside the network — it has
access to one application, until the policy says otherwise.

## What's inside

- The concentrator or gateway itself, and its management interface
- Authentication configuration: local accounts, directory integration, MFA, certificates
- Group policies deciding who reaches which network
- The web portal, which is a login page on the public internet
- Client software, with its own version, its own vulnerabilities, and its own update mechanism
- Session tokens, which are what actually get stolen

{{< env "Small office" >}}
### What goes wrong in a small office

- Password-only authentication, because MFA on the VPN requires a project and the VPN is "internal".
- A pre-shared key for site-to-site links that has been the same since installation.
- Full tunnel, so all the user's home traffic now flows through the office — and the office's
  filtering and logging now apply to their personal browsing, which nobody intended.
- Local accounts on the appliance from the installer, still active, never rotated.
- Firmware from 2020 on a device with a public address and a portal in front of it.

### The small-office specific failure

**The tunnel is broad.** Once authenticated, the user is on the internal network with whatever the
firewall allows, and the firewall usually allows a great deal between internal addresses.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **Push MFA fatigue.** The attacker has the password and sends approvals until someone taps yes.
  Number matching reduces this; phishing-resistant factors remove it.
- **The portal is a phishing target.** A replica of the VPN login page captures credentials and the
  second factor in real time, and the resulting session is valid.
- **Split tunnel by exception**, so most users are inside your controls and the ones who needed it
  are not — usually the executives and the engineering team.
- **Posture checks that do not block.** Device compliance is evaluated and then ignored, because
  blocking non-compliant devices caused complaints.
- **ZTNA done as VPN with extra steps**: one connector with a /16 route behind it, which reproduces
  the flat network the project was meant to remove.

### The larger-organisation specific failure

**Two remote access systems.** The old VPN, still licensed, still accepting connections, still
excluded from the MFA policy because "we are migrating". Attackers read change logs too.
{{< /env >}}

## What to check

- Is MFA enforced on every remote access path, with no exception list?
- What can an authenticated session actually reach? Ask for the routes, not the policy document.
- Are there local accounts on the appliance, and when were their passwords last changed?
- Is the portal patched, and is it the only thing on that public address?
- Does the client force updates, or do old clients still connect?

## What to do

- Enforce MFA, prefer phishing-resistant factors, and enable number matching if push is all you have.
- Narrow what a session can reach, and log where sessions go.
- Move toward per-application access rather than network-level access — that is the whole point of
  ZTNA.
- Patch the appliance like it is the front door, because it is.
- Retire the old system completely. "Still running but not used" is a description of an incident.

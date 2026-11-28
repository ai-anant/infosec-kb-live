---
title: "Management panels reachable from the internet"
slug: "exposed-admin-panels"
env: "office"
room: "Server room"
device: "iLO / iDRAC, hypervisor, build server, NAS"
severity: "high"
weight: 20
effort: "medium"
summary: "The out-of-band management interfaces that run the servers are frequently given a public address 'temporarily' and then left there for years, protected by a password from the installer."
tags: ["exposure", "default-creds", "infrastructure", "shodan"]
references:
  - title: "CISA: Known Exploited Vulnerabilities catalog"
    url: "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"
    kind: "data"
  - title: "Shadowserver: exposed service reporting"
    url: "https://www.shadowserver.org/what-we-do/network-reporting/"
    kind: "data"
red_blue:
  - attack: "Find management interfaces by scanning the internet for the product name."
    defence: "No public exposure: management planes on a management VLAN behind the VPN."
  - attack: "Log in with vendor default credentials that the installer never changed."
    defence: "Credentials changed and vaulted, MFA on the interface where it exists."
  - attack: "Exploit an unauthenticated bug in an out-of-band controller to take the hardware."
    defence: "BMC and hypervisor firmware patched on their own schedule, separately from the OS."
---

## What this is

Servers have a second computer inside them — a management controller — that stays powered even
when the machine is off. It exists so an administrator can reboot, reinstall and watch the console
remotely. It is the most powerful interface on the machine: whoever holds it controls the hardware.

The same is true of hypervisors, build servers, backup appliances, and the web consoles of network
gear. All of them are management planes. All of them are frequently reachable from the internet
because someone needed access once, opened a port, and moved on.

## Why it matters here

A management interface is not a normal application. Authentication is often optional by
configuration, default credentials are common and shared across a product line, and the interface
sits underneath the operating system — so patching the OS does not patch it.

There is no exploitation required to find these. They are indexed. You can search for them by
product name and get a list of organisations.

## How it actually gets abused

- **Internet-wide scanning.** Services like Shodan and Censys catalog exposed management
  interfaces, and free search terms return thousands of results. No targeting is needed.
- **Default credentials.** Many appliances ship with a known default and do not force a change.
  A single login gives console access.
- **Pre-auth vulnerabilities.** Management interfaces have a long history of unauthenticated
  remote code execution, because they are rarely exposed to scrutiny.
- **Ransomware affiliates** use exposed management planes as the initial access vector precisely
  because it requires no user interaction and no malware.
- **Build servers** are worse: access to CI typically means the ability to ship code to production
  and to read every secret the pipeline holds.

## What you should do

1. Inventory. List every management interface the organisation owns, then check which ones answer
   from the internet. Most teams are surprised by the second half of that list.
2. Remove public exposure. Management planes belong on a management VLAN, reachable through the
   VPN or a bastion host, never directly.
3. If a vendor requires internet access for support, scope it — source address allow-listing,
   time-limited, logged.
4. Change default credentials on every appliance, and store them in a secrets manager rather than
   a spreadsheet.
5. Patch management firmware separately from the operating system. It has its own release cycle
   and its own advisories.
6. Enable the appliance's own logging and send it somewhere central, so a login from an unexpected
   address is visible.
7. Remove the "temporary" firewall rule. Every one of these was temporary.

## How to check

From outside the network, scan your own public IP ranges for the ports these devices use — 443,
8443, 623, 5900, 3389, 22 — and see what answers. Or search your organisation's name and ASN on a
service like Shodan and read the results as an attacker would.

Internally, run the same exercise. A management interface reachable from a normal desk is a
problem too, just a smaller one.

## If it's already happened

Treat the host as fully compromised: management access is hardware-level access. Rebuild from
known-good media rather than cleaning. Rotate every credential the machine held, including
certificates and service account passwords.

Check the appliance's audit log for logins from unfamiliar addresses, and check for firmware
changes — a modified management controller can survive a full OS reinstall.

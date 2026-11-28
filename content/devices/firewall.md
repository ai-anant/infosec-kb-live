---
title: "The firewall"
layout: "device"
category: "network"
envs: ["office"]
weight: 15
summary: "The box that decides what is allowed in and out, configured once by a specialist and then quietly eroded by every exception that was easier than saying no."
issues: ["office/issues/exposed-admin-panels", "office/issues/vpn-without-mfa"]
tags: ["nat", "acl", "utm", "rule-sprawl", "ha"]
tech: ["technologies/dns", "technologies/tls"]
red_blue:
  - attack: "Exploit a rule buried near the top that permits any-to-any, which makes the rest decorative."
    defence: "Intent-based rule review; unreachable rules deleted rather than trusted."
  - attack: "Reach the management interface from an ordinary desk or the internet."
    defence: "Dedicated management interface on an admin VLAN, behind MFA."
  - attack: "Rely on an IPS subscription that expired two years ago while the dashboard still shows green."
    defence: "Subscription expiry as a monitored alert, not a surprise during an incident."
---

## How it works

A firewall reads the header of every packet and decides against an ordered list of rules. Five
things are considered — source, destination, port, protocol and the interface it arrived on — and
the first rule that matches wins. Everything after that rule is irrelevant, which is the source of
most firewall problems: a rule placed at the top silently shadows the two hundred beneath it.

The base job is denial. Everything else is a bolt-on: NAT to share an address, VPN termination,
and on a **UTM** (unified threat management) appliance, antivirus scanning, intrusion prevention,
application control and content filtering, each with its own subscription and its own signature
updates.

Two features matter more than the marketing suggests. **Application control** sees through port
numbers — "this is not HTTPS on 443, it is BitTorrent tunnelled over 443". And **TLS inspection**
requires the firewall to terminate and re-encrypt connections, which means pushing a corporate
root certificate to every device and accepting that half the internet will break in interesting
ways.

## What's inside

- A rule base that grows for years and is read by nobody
- A management interface, often on the outside interface for "vendor access"
- Local administrator accounts, and sometimes RADIUS/SSO for the rest
- VPN profiles and their authentication settings
- Subscriptions: IPS signatures, URL categories, antivirus definitions — all with expiry dates
- A high-availability pair, which fails over in a way nobody has tested
- Logging, which is either off, or on and unread

{{< env "Small office" >}}
### What goes wrong when one person runs the network

- Rules added for a single demo in 2019 and never removed, including the occasional "allow any to
  any", which makes everything below it decorative.
- The admin password is the vendor default, and the interface answers on the WAN because the
  installer needed to finish the job from home.
- UTM subscriptions expired two years ago, so the intrusion prevention module is doing nothing while
  still appearing enabled in the dashboard.
- Logging to an internal address that no longer exists, so there are no logs at all.
- The firewall is doing NAT, VPN, content filtering and DHCP, so replacing it is a project nobody
  will start.

### The small-office specific failure

**The exception that became the architecture.** Each exception was justified at the time. The
aggregate is a perimeter that permits most things to most places, documented only by the rule
comments of someone who has left.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **Rule sprawl with shadowing.** Thousands of rules from dozens of change requests, a large fraction
  of them unreachable because something above them matches first. Nobody can tell you what is
  actually permitted without a tool.
- **The failover that was never tested.** The pair has been in sync for years, and the first real
  test is the outage.
- **Management plane exposure** — the console reachable from the office VLAN, with a local account
  that predates SSO.
- **Erosion by design**: direct internet breakout from branches, SaaS bypassing the inspection path,
  and a cloud estate that never passes through the box at all, so "the perimeter" describes a
  fraction of the traffic.
- **Vendor and MSP access** with standing credentials, on the device that sits in front of
  everything.

### The larger-organisation specific failure

**The firewall is a network device, not a security control.** It is owned by the network team,
changed through a change board that measures downtime rather than exposure, and reviewed once a year
by an auditor reading a rule count.
{{< /env >}}

## What to check

- How many rules are there, and how many are unreachable? Any "allow any" near the top?
- Is the management interface reachable from the internet? From an ordinary desk?
- When did the IPS and URL subscriptions last update, and when do they expire?
- Is logging on, going somewhere that still exists, and is anyone querying it?
- Has the HA failover been tested this year?

## What to do

- Review the rule base against intent, not against history. Consolidate, then delete what is
  unreachable.
- Take management off the data plane: dedicated management interface, on an admin VLAN, behind MFA.
- Keep subscriptions current, and make expiry a monitored event rather than a surprise.
- Send logs somewhere central and alert on policy changes and on new admin accounts.
- Test the failover during a maintenance window, with someone who knows how to roll back.

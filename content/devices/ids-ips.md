---
title: "IDS and IPS"
layout: "device"
category: "network"
envs: ["office"]
weight: 17
summary: "One watches and reports, the other sits in the path and blocks. Both rely on signatures for known attacks and on someone reading the alerts, and the second part is where they usually fail."
issues: ["office/issues/exposed-admin-panels"]
tags: ["snort", "suricata", "signatures", "tuning", "siem"]
red_blue:
  - attack: "Walk past signatures that stopped updating when the licence lapsed."
    defence: "Signature currency treated as an operational task with an owner."
  - attack: "Use the rules that were disabled for being noisy \u2014 usually the ones that fire on real attacks."
    defence: "Documented, dated tuning, with the noisy rules re-enabled after filtering the source."
  - attack: "Move freely east-west because only the perimeter is instrumented."
    defence: "Sensors between user segments and servers, where ransomware actually travels."
---

## How it works

An **intrusion detection system** copies traffic, compares it against a rule set, and raises an
alert when something matches. An **intrusion prevention system** does the same thing inline, and can
drop the packet. The detection engine is essentially the same; the difference is whether it has the
authority to break your connection.

Rules are signatures: a pattern that matches a known exploit, a suspicious protocol sequence, or a
known-bad domain. Signatures are written by vendors and by the open-source community (Snort,
Suricata) and pushed daily. This means the system is excellent at yesterday's attack and blind to
anything new — which is fine, because most attacks are not new.

The engineering problem is **tuning**. A default rule set on a real network produces thousands of
alerts a day, most of them benign. There are only two outcomes: someone tunes it, or someone turns
it off.

## What's inside

- A rule set with a version and an update schedule
- Tuning decisions: rules disabled, hosts excluded, subnets ignored
- Placement: north-south at the perimeter, east-west between segments, or neither
- Encrypted traffic, which it cannot see into without the same TLS inspection the firewall needs
- An alert pipeline: syslog, SIEM, ticketing — and a human at the end
- Performance limits: inline inspection at 10 Gbps with all rules on is not free

{{< env "Small office" >}}
### What goes wrong in a small office

- The IPS module came with the firewall, is enabled, and has never had a signature update because
  the subscription lapsed.
- Alerts are emailed to an address that one person reads occasionally, and the same three false
  positives have been arriving for two years.
- The sensor is at the perimeter only, so anything moving between the office VLAN and the server
  room is invisible.
- There is no block list, no tuning, and no process — the tool exists because a tender required it.

### The small-office specific failure

**Alert fatigue as the default state.** The most common configuration is "on, unread". That is worse
than off, because it produces a false sense of coverage and a spreadsheet cell that says "IPS:
deployed".
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **Tuning that removes the signal.** Rules disabled because they were noisy, and the noisy ones are
  often the ones that fire on real attacks in a busy environment.
- **East-west blindness.** The perimeter is instrumented and the inside is not, which is exactly
  backwards for ransomware, where the interesting traffic is workstation to server.
- **Encryption.** Without inspection, the IPS sees metadata and nothing else. Most of the traffic
  that matters is TLS.
- **Evasion by design.** Fragmentation, protocol smuggling, and simply using a permitted protocol
  for a prohibited purpose.
- **Alerts without triage.** A SIEM ingesting a million events a day with no detection engineering
  behind it is a compliance artefact, not a control.

### The larger-organisation specific failure

**The signature nobody wrote for you.** Signature-based detection catches known techniques; it does
not catch the attacker using valid credentials over an approved protocol, which is how most
intrusions actually progress.
{{< /env >}}

## What to check

- When did the rule set last update, and what is the subscription expiry date?
- How many alerts per day, and how many were investigated last month?
- Which segments are actually instrumented, and is east-west included?
- What is excluded, and why? Can the exclusions be justified individually?
- Who owns the alert pipeline, by name?

## What to do

- Keep signatures current, and treat expiry as an incident.
- Place sensors where the money is: between user segments and servers, not only at the edge.
- Tune deliberately and document each exclusion with an owner and a date.
- Route alerts to something that gets triaged, even if that is one person for thirty minutes a day.
- Accept the limits: pair it with identity and endpoint telemetry, because the attacks that matter
  rarely look like an exploit.

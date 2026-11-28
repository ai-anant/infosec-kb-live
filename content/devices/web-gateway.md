---
title: "The web gateway and DNS filtering"
layout: "device"
category: "network"
envs: ["office"]
weight: 19
summary: "The box that decides which websites exist. Either it inspects everything and breaks half the internet, or it inspects nothing and is a category list with a logo."
issues: ["office/issues/guest-wifi-password"]
tags: ["proxy", "tls-inspection", "dns", "doh", "pinning"]
tech: ["technologies/tls", "technologies/dns"]
red_blue:
  - attack: "Serve a convincing certificate for any site once the inspection root key is obtained."
    defence: "Root CA key offline or in hardware, with an explicit procedure for using it."
  - attack: "Use the sites on the bypass list, where nothing is inspected."
    defence: "A short bypass list, each entry dated and justified, reviewed quarterly."
  - attack: "Bypass filtering entirely by switching the browser to DNS-over-HTTPS."
    defence: "DoH blocked or managed at the network layer."
---

## How it works

A **secure web gateway** sits between users and the internet and makes a decision per request:
allow, block, or inspect. It does this by category (gambling, malware, newly registered domains), by
reputation, and by policy per group.

Traffic arrives one of two ways. **Explicit proxy** means the browser is configured to use it — via
a PAC file, a group policy, or a proxy auto-config address. **Transparent proxy** means the network
redirects web traffic without the browser knowing. Transparent is easier to deploy and harder to
troubleshoot.

To see inside HTTPS, the gateway must **terminate TLS**: present its own certificate, signed by a
corporate root authority that has been pushed to every device, and re-encrypt to the destination.
That root certificate is the most sensitive object in the whole design — anyone who holds its private
key can impersonate any website to every device in the organisation.

**DNS filtering** is the cheap version: decide at name resolution, block the lookup, no certificate
games. It is remarkably effective against commodity malware and completely blind to anything using a
direct IP, a domain front, or DNS over HTTPS.

## What's inside

- A category database and a policy per user group
- The corporate root CA and its private key
- Bypass lists: sites excluded from inspection for legal, technical or political reasons
- PAC files, which sometimes contain proxy credentials
- Logs of every URL every user requested, held for a retention period
- A cloud component, in most modern deployments, that also sees your traffic

{{< env "Small office" >}}
### What goes wrong in a small office

- Filtering is DNS-only, which is a good start and is presented internally as "web filtering".
- Exceptions added whenever a site broke — a bank, a payment provider, a partner portal — and never
  removed. The bypass list becomes the attacker's preferred destination list.
- No TLS inspection, because installing a root certificate on every laptop is a project, so encrypted
  malware downloads are invisible.
- The gateway is a cloud service with an admin account, protected by a password shared with the
  person who set it up.
- DNS-over-HTTPS enabled in browsers by default, quietly bypassing the only filter that existed.

## The small-office specific failure

**The exception list is the map.** Everything that had to be excluded because it broke is now the
set of destinations where nothing is inspected, and it is stored in a web console nobody audits.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **The root CA becomes a single point of total compromise.** If the key leaks, an attacker can
  serve convincing certificates for any site to any managed device, and no browser warning will
  appear.
- **Inspection gaps by policy**: banking, healthcare and legal sites excluded from decryption, which
  is correct for privacy and also exactly where a credential-phishing page will be hosted.
- **Pinned applications** that break under inspection, so they get excluded wholesale.
- **DoH and DoH3** bypass DNS filtering on any client that enables them, and browser defaults now
  encourage it.
- **Logs as a privacy problem.** Every URL, per user, retained — often without a retention policy
  anyone can state.

### The larger-organisation specific failure

**The gateway that inspects nothing.** After a few incidents of broken sites, the practical policy
becomes "allow everything, log it", and the control exists only in the diagram.
{{< /env >}}

## What to check

- Is inspection actually happening, or only name resolution?
- What is on the bypass list, and can each entry be justified by name and date?
- Where is the root CA private key, who can use it, and when does it expire?
- Are browsers allowed to use DNS over HTTPS, and does your filtering survive it?
- How long are URL logs kept, and who can read them?

## What to do

- Start with DNS filtering and category blocking — cheap, broad, and no certificates involved.
- Inspect TLS where it matters, and accept a short, documented bypass list rather than a long silent
  one.
- Protect the root CA like a domain controller: offline key, hardware storage, explicit procedure.
- Block or manage DoH at the network layer so the filter applies to every client.
- Publish a retention period for browsing logs, and stick to it.

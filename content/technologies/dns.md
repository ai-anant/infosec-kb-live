---
title: "DNS"
layout: "tech"
layer: "application"
category: "naming"
weight: 50
summary: "The system that turns a name into an address. Whoever answers that question decides where you actually go, and almost nobody looks at the answer."
used_in:
  - label: "The router nobody has logged into"
    url: "home/issues/router-never-configured"
  - label: "Web gateway and DNS filtering"
    url: "devices/web-gateway"
  - label: "Business email"
    url: "services/business-email"
red_blue:
  - attack: "Change the DNS server handed out by DHCP so every device in the building resolves bank names to your server."
    defence: "Fixed, monitored resolvers; detect changes to DHCP options; DNSSEC validation where the resolver supports it."
  - attack: "Poison a resolver's cache with a forged response so the wrong IP is served for hours."
    defence: "DNSSEC-signed zones, source-port and ID randomisation, and resolvers that validate rather than trust."
  - attack: "Register a lookalike domain (rnicrosoft.com, paypa1.com) that resolves and serves a convincing page."
    defence: "Registrar monitoring for your brand, DMARC, and user training that reads the domain rather than the display name."
  - attack: "Tunnel data out through DNS queries to an authoritative server you control — it works everywhere and looks like DNS."
    defence: "Egress filtering, query logging with volume anomaly alerts, and blocking of direct-to-authoritative traffic from endpoints."
  - attack: "Rebind DNS to make a public name resolve to an internal address, then drive a victim's browser at internal services."
    defence: "Block private address ranges in DNS answers at the resolver; segment internal services from browsers."
  - attack: "Enable DNS-over-HTTPS in a browser to bypass the corporate or household filter entirely."
    defence: "Block or manage DoH at the network layer, or deploy a resolver that speaks it deliberately and logs."
---

## How it works

DNS is a distributed question-and-answer system. A client asks a **recursive resolver** — usually
provided by the ISP, the office, or a public service — and the resolver does the walking: root
servers tell it which authority handles the top-level domain, the TLD authority names the zone's
nameservers, and the zone answers with the record you asked for.

Records you will meet: **A** and **AAAA** (addresses), **CNAME** (alias), **MX** (mail servers),
**TXT** (arbitrary text, which is where SPF and DKIM and domain-verification tokens live), **NS**
(who is authoritative), and **SRV** (service location).

Answers are cached for the record's **TTL**. That caching is what makes DNS cheap and what makes
poisoning profitable: a wrong answer can be served for hours.

**DNSSEC** adds signatures to records so a resolver can verify that an answer came from the zone and
was not altered. It proves authenticity, not privacy, and it only helps where both the zone is signed
and the resolver validates.

**Privacy** is a separate layer: **DoT** (port 853) and **DoH** (port 443) encrypt the question as
well as the answer — and, from a network owner's point of view, remove the ability to filter or log
it at all.

## The layers you can attack

1. **The resolver you use.** Point a network at a hostile resolver and every name resolves to
   whatever it likes. This is the single most valuable setting in a home router.
2. **The answer in transit.** UDP has no session; forged responses are cheap if the transaction ID
   and source port can be guessed.
3. **The name you click.** Lookalikes, homoglyphs, and expired domains that still hold trust.
4. **The query itself.** Data exfiltration over DNS works through firewalls that block everything
   else.
5. **The browser's own resolver.** DoH bypasses the network's filter by design, at a setting a
   privacy-minded user might switch on themselves.

## What to check

- Which DNS servers does DHCP hand out, and does anyone verify that this week?
- Is DNSSEC validation actually happening on the resolver, or only signed at the zone?
- Are queries logged centrally, and would a sudden volume spike be visible?
- Are private address ranges filtered from DNS answers?
- Is DoH available and unmanaged on the devices you are responsible for?

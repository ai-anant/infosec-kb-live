---
title: "TLS and certificates"
layout: "tech"
layer: "transport"
category: "encryption"
weight: 40
summary: "The padlock is not a judgement about the site. It is a statement that nobody can read the traffic — and that a certificate authority vouched for a name, not for good intentions."
used_in:
  - label: "The web gateway and TLS inspection"
    url: "devices/web-gateway"
  - label: "Business email"
    url: "services/business-email"
  - label: "Phishing"
    url: "glossary"
red_blue:
  - attack: "Install a root certificate on a device, then intercept and re-sign every connection with a certificate that device already trusts."
    defence: "Inventory installed roots, remove unknown ones, and treat the ability to install a root as a privileged action."
  - attack: "Obtain a domain-validated certificate for a lookalike domain, then present a perfect padlock on a phishing page."
    defence: "Teach the reader that the padlock means transport security, not legitimacy; use phishing-resistant authentication so a convincing page still cannot capture a usable factor."
  - attack: "Strip TLS with a downgrade or a proxy that rewrites links to plain HTTP."
    defence: "HSTS with preload; HSTS forbids the downgrade the moment a browser has seen the header once."
  - attack: "Exploit a server still offering TLS 1.0/1.1 and legacy ciphers, or a resumption path that skips authentication."
    defence: "TLS 1.2 minimum, 1.3 preferred; disable renegotiation and 0-RTT where replay matters."
  - attack: "Forge or misissue a certificate through a compromised or careless authority."
    defence: "Certificate Transparency monitoring for your own domains — you will see a misissued certificate before a user does."
  - attack: "Bypass certificate pinning in a mobile app by hooking the runtime and replacing the verification function."
    defence: "Pinning plus integrity checks and root/jailbreak detection; accept that client-side checks are a speed bump, not a wall."
---

## How it works

TLS is a handshake followed by a record layer, and the handshake's job is threefold: agree on
algorithms, prove the server's identity, and derive keys that authenticate the rest of the
conversation.

**TLS 1.2** takes two round trips. The client offers ciphers and a random value; the server returns
its certificate and key exchange material; both derive a master secret; a Finished message proves
each side computed the same thing.

**TLS 1.3** takes one. The key exchange is folded into the first flight (an ephemeral
Diffie-Hellman share), the certificate is encrypted, and forward secrecy is mandatory. Optional
**0-RTT** data — replayable by design, which is why enabling it needs a reason.

**Certificates.** A server presents a certificate naming its hostname, signed by an intermediate,
chained to a root the client already trusts. The client checks the chain, the name, the validity
dates, and revocation. That is all it checks. A certificate says "this key belongs to this name,
according to this authority" — nothing about the organisation behind it.

**Where it is visible.** The hostname travels in the clear in the TLS handshake (SNI) unless
Encrypted Client Hello is in use. Passive observers learn which sites you visit even when they cannot
read the contents.

## The layers you can attack

1. **Trust store.** The weakest link is not cryptography, it is the list of roots a device accepts.
   Corporate inspection appliances install one; so does malware.
2. **Naming.** A domain-validated certificate is free and instant. Phishing uses valid certificates.
3. **Protocol negotiation.** Downgrade to a version or a cipher the attacker can break.
4. **Downgrade to plaintext**, via a link rewrite or a proxy on the path.
5. **Pinning.** Mobile apps that pin are harder to intercept — and pinning is bypassable on a
   compromised device.
6. **Revocation.** Checking is slow and often soft-fail, so a revoked certificate may still be
   accepted.

## What to check

- Which root certificates are installed on managed devices, and can each be explained?
- Is your own domain monitored in Certificate Transparency?
- Does the site or app enforce TLS 1.2+, and does it send HSTS?
- Can a user tell the difference between "secure transport" and "the right site"? (They usually cannot.)
- For an inspection appliance: is the private key protected, and are there categories deliberately
  excluded?

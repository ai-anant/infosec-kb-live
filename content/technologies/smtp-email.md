---
title: "Email (SMTP, SPF, DKIM, DMARC)"
layout: "tech"
layer: "application"
category: "messaging"
weight: 60
summary: "A protocol designed when everyone on the network was trusted, retrofitted with three mechanisms that tell receivers what to do with a message claiming to be you."
used_in:
  - label: "Business email"
    url: "services/business-email"
  - label: "The invoice that changed its bank details"
    url: "office/threat-model"
  - label: "Helpdesk and the reset desk"
    url: "services/helpdesk"
red_blue:
  - attack: "Send mail with a forged From address, straight from a server you control — SMTP has no built-in notion of authentication."
    defence: "DMARC at p=reject, with SPF and DKIM aligned so receivers can enforce it."
  - attack: "Register a lookalike domain and send from it; DMARC on your real domain does nothing to protect someone reading 'yourcompany-services.com'."
    defence: "Domain monitoring and takedowns, plus training that reads the domain — the display name is free text."
  - attack: "Reply in an existing thread from a compromised mailbox, with changed bank details and correct history."
    defence: "A finance rule that bank changes are verified by calling a number already held, never one in the email."
  - attack: "Create an inbox rule that moves replies containing 'invoice' to a folder marked read, so the victim never sees the negotiation."
    defence: "Alert on new rules that forward externally or hide mail; audit existing rules per mailbox."
  - attack: "Use HTML smuggling or a QR code to move the payload past attachment scanners."
    defence: "Detonate rendered HTML and images, block first-contact QR links, and treat any 'sign in' link as suspicious until verified."
  - attack: "Authenticate with a password over IMAP or SMTP AUTH, which cannot carry a second factor."
    defence: "Block legacy authentication at the tenant, then fix the one appliance that breaks."
---

## How it works

**SMTP** moves the message; **IMAP** and **POP** retrieve it. Sending is a relay: your client hands the
message to a submission server, which looks up the recipient domain's **MX** record and delivers it
to their mail server. Every hop is a conversation in plain commands, and the protocol has no concept
of a verified sender identity.

The From address in the message body and the envelope sender used for delivery are two different
fields. Attackers exploit that gap; DMARC exists to close it.

Three mechanisms work together:

- **SPF** publishes the IP addresses allowed to send for a domain. Receivers check that the sending
  server is on the list. It breaks when mail is forwarded or relayed.
- **DKIM** signs selected headers and the body with a private key, published as a public key in DNS.
  It proves integrity and that the domain owner approved the message.
- **DMARC** ties them together. It requires **alignment** — the domain in the From header must match
  one that passed SPF or DKIM — and publishes a policy: `none` (monitor), `quarantine`, or `reject`,
  plus a reporting address.

A domain with `p=none` is telling the world "I know about this, and I am not enforcing it". Anyone
can still send as you.

## The layers you can attack

1. **The From address.** Without DMARC, it is an unverified string.
2. **The display name.** "IT Support" travels regardless of the domain, and it is what people read.
3. **The conversation.** A compromised mailbox makes every technical control irrelevant, because the
   message genuinely comes from the right account.
4. **The client rules.** Server-side rules are persistence: they hide, forward and delete.
5. **The attachment or the link.** Both are one click from an HTML page that looks like the real
   login.
6. **The retrieval protocol.** Legacy authentication bypasses MFA entirely.

## What to check

- Is there a DMARC record, at what policy, and are the reports being read?
- Does SPF stay within the 10-lookup limit, and does it include every legitimate sender?
- Is DKIM rotated, and is the private key somewhere a person could reach?
- Is legacy authentication blocked for every account, including the scanner's?
- Who can create an inbox rule, and would anyone notice if one appeared?

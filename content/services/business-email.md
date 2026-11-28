---
title: "Business email: M365 and Google Workspace"
layout: "service"
category: "email"
hosted: "cloud"
weight: 30
summary: "The account that resets every other password, and the channel through which most money is lost. No exploit required — just a convincing reply in a real thread."
issues: ["office/issues/vpn-without-mfa"]
tags: ["dmarc", "bec", "mailbox-rules", "legacy-auth"]
tech: ["technologies/smtp-email", "technologies/dns"]
red_blue:
  - attack: "Send mail as the domain from an arbitrary server because nothing in DNS says otherwise."
    defence: "SPF, DKIM and DMARC at p=reject, monitored through the aggregate reports."
  - attack: "Hide the replies with a server-side rule so the victim sees a quiet, normal mailbox."
    defence: "Alert on new rules that forward externally or move messages to a folder marked read."
  - attack: "Authenticate with a password over IMAP, which cannot carry a second factor."
    defence: "Legacy authentication blocked at the tenant, exceptions fixed rather than allowed."
  - attack: "Reply inside a real thread with a new bank account for the next invoice."
    defence: "Bank changes verified by calling a number already held \u2014 never one in the email."
---

## How it works

Mail is delivered by looking up **MX records** for the domain and handing the message to whichever
server answers. Three DNS records decide whether anyone can tell a real message from a forgery:

- **SPF** lists the servers allowed to send as your domain.
- **DKIM** attaches a cryptographic signature to each message.
- **DMARC** tells receiving servers what to do when a message claiming to be from you fails those
  checks, and where to send reports.

DMARC at `p=none` is monitoring. At `p=reject` it is enforcement, and it is the difference between a
lookalike domain being obviously fake and it being indistinguishable from the real thing.

Inside the mailbox, the features that matter for security are the boring ones: **rules** (which run
server-side, before you see anything), **forwarding**, **delegate access**, **shared mailboxes**, and
**legacy authentication** — IMAP, POP and SMTP AUTH with a plain username and password. Legacy auth
does not support MFA, which is why it remains the single most useful door in most tenants.

## What's inside

- The domain's DNS records, and whether DMARC is enforced
- Mailbox rules and forwarding, which are invisible in the message list
- Delegates: other people with full access to a mailbox, often a whole assistant relationship
- Shared mailboxes, often secured by a password three people know instead of by permissions
- Transport rules, journaling and retention, which also decide what survives an investigation
- For Google: OAuth apps, app passwords, and the same rule-and-forwarding mechanics

{{< env "Small office" >}}
### What goes wrong in a small office

- No DMARC record, or one at `p=none`, so anyone can send as the company and it lands in the inbox.
- `info@` is a shared mailbox whose password lives in a shared password document, used by four people
  and never changed after a leaver.
- The assistant has delegate access to the director's mailbox — correct, and also a single account
  that reads everything.
- A mailbox rule exists that nobody remembers creating. Rules are the persistence mechanism of
  choice: they forward, they file, and they delete the evidence.
- IMAP still enabled for an old scanner or a CRM, giving a password-only path into mail.

### The small-office specific failure

**The invoice thread.** A supplier's mailbox is compromised, a reply arrives in an existing thread
from the correct address, and the bank details change. Finance checks the PDF, not the phone number.
No malware, no suspicious domain, no alert — and the money is gone within the hour.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- DMARC is enforced, and the marketing platform sending on your behalf is not, so the fix is
  "add an exception" and the alignment quietly breaks.
- Legacy authentication is disabled for users and still enabled for one service account that a
  scanner uses — which is enough.
- Mailbox auditing was historically off by default; retention policies vary by licence, so the
  evidence you need may have expired before you looked.
- Auto-forwarding to external addresses is allowed because one team needed it, and it is the single
  most common exfiltration path after a mailbox compromise.
- Third-party mail gateways, signatures and archiving tools all hold credentials and all sit in the
  mail path.

### The larger-organisation specific failure

**The rule that hides the replies.** After taking a mailbox, attackers create a rule that moves
anything containing "invoice", "payment" or "bank" to a folder marked read. The victim sees nothing
unusual; the attacker negotiates in the background for weeks. The control that catches this is
alerting on rule creation, not inspecting message content.
{{< /env >}}

## What to check

- Is there a DMARC record, and is it at `p=reject`?
- Is legacy authentication blocked for every account, including service accounts?
- Which mailboxes have forwarding, and where does it go?
- Who has delegate access to whose mailbox?
- Are new inbox rules alerted on, particularly rules that forward externally or move to a hidden
  folder?

## What to do

- Publish DMARC, move it to reject, and monitor the reports until they are clean.
- Block legacy auth tenant-wide, then fix the one thing that breaks rather than exempting it.
- Require MFA, and prefer phishing-resistant methods for finance and administrators.
- Alert on new forwarding rules and on delegate additions; review the existing ones now.
- Change the finance process: any bank detail change is verified by calling a number you already
  held, never one in the email.

---
title: "The helpdesk and the reset desk"
layout: "service"
category: "operations"
hosted: "hybrid"
weight: 60
summary: "A team whose job is to bypass authentication for people who ask nicely. Every technical control in the organisation routes around it, so the verification step is the control."
issues: []
tags: ["social-engineering", "mfa-reset", "vishing", "process"]
red_blue:
  - attack: "Call the desk, claim to be travelling with a new phone, and ask for MFA to be re-enrolled."
    defence: "Callback to a number already on record; manager approval for any MFA reset."
  - attack: "Answer verification questions with details taken from a company website and a social profile."
    defence: "Verify with something not published, and give agents explicit permission to refuse."
  - attack: "Reset a privileged account by asking someone who does not know what privileged means."
    defence: "A separate, slower path for privileged accounts, with a second agent."
---

## How it works

The service desk exists to unblock people. That means it can reset passwords, unlock accounts,
re-enrol multi-factor devices, change distribution list membership and restore access to mailboxes.
Each of those actions is, from the directory's point of view, an administrative change — and the
person requesting it is identified by a conversation rather than by a credential.

The verification step is therefore the entire security model: **who is allowed to ask, and how do you
know it is them?** Everything else about the desk is process design.

The most powerful action is not a password reset. It is **MFA re-enrolment** — removing an existing
factor and adding a new one. After that, the attacker holds a valid second factor and the victim
cannot get back in, because their own authentication is now the thing locking them out.

## What's inside

- The reset process itself: what is asked, who approves, what is logged
- Agent permissions in the identity system — frequently more than they need
- The ticket system, which holds the history of every identity change
- Verification data: employee numbers, dates of birth, manager names — much of it on LinkedIn
- Outsourced or overflow support, which follows a script written by someone else
- The callback numbers, and whether they are the numbers on record or the ones the caller gave

{{< env "Small office" >}}
### What goes wrong in a small office

- Reset by phone, verified by "what's your employee number", which is on a shared spreadsheet.
- The IT person is also the finance person and the person who approves their own resets.
- A mobile number used as the only second factor, and a replacement SIM requested at a phone shop
  with a plausible story.
- No record of resets at all, so an incident cannot be reconstructed.

### The small-office specific failure

**The familiar voice.** A caller says they are the director, they are travelling, they have a new
phone, and they need access urgently. There is no process to fall back on, so the person on the phone
makes a judgement call, and the judgement is usually wrong.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- A scripted verification that asks for data an attacker can find: employee ID, manager's name, office
  location, date of birth.
- **MFA reset without a second check.** The attacker authenticates with a stolen password, claims a
  new phone, and the desk re-enrols it. This single flow has been the entry point for extortion crews
  against large, well-defended organisations.
- Outsourced first line staff who have targets for handling time, and a script that rewards closing
  tickets.
- Agent accounts with broad directory permissions, so the desk can reset anyone — including
  administrators.
- No alerting on the pattern: several resets for the same person, resets out of hours, resets followed
  immediately by a mailbox rule creation.

### The larger-organisation specific failure

**The reset is the breach, and it looks like a normal Tuesday.** Nothing about the ticket is
anomalous in isolation. It is caught only by correlating: a password reset, an MFA re-enrolment, a
new login location and a mailbox rule, in that order, inside ten minutes.
{{< /env >}}

## What to check

- What exactly is asked to verify a caller, and could you find all of it online in ten minutes?
- Can the desk reset MFA, or only passwords? Who approves that?
- Which accounts can the desk reset — everyone, or everyone except the ones that matter?
- Are resets logged, and is the pattern alerted on?
- What happens at 2am, and at month end when the desk is busy?

## What to do

- Verify by calling back a number already on record. Never a number the caller provides.
- Require manager approval, or a second agent, for MFA resets and for any privileged account.
- Give agents the minimum directory permissions and separate accounts for privileged actions.
- Log every identity change in one place, and alert on the sequence: reset → re-enrol → new location.
- Train the desk on what a social-engineering attempt sounds like, and give them explicit permission
  to refuse and escalate.

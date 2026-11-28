---
title: "Screens that stay unlocked"
slug: "unlocked-screens"
env: "office"
room: "Open plan"
device: "Workstation / laptop"
severity: "medium"
weight: 60
effort: "low"
summary: "An unlocked laptop in an open office is a logged-in session with access to everything that person can reach — and it takes four seconds to use, with no technical skill."
tags: ["physical", "insider", "session-hijack"]
references:
  - title: "NCSC: 10 Steps to Cyber Security"
    url: "https://www.ncsc.gov.uk/collection/10-steps-to-cyber-security"
    kind: "guidance"
red_blue:
  - attack: "Use an unlocked session to change a supplier's bank details and send the confirmation yourself."
    defence: "Five-minute automatic lock, enforced by policy rather than guidance."
  - attack: "Open the browser's saved passwords on a machine that is already logged in."
    defence: "Password manager that re-locks with the screen."
  - attack: "Photograph a screen or a whiteboard from the corridor."
    defence: "Privacy filters on customer-facing desks; whiteboards cleared at end of day."
---

## What this is

An unlocked workstation is not a small thing. It is the account, the email, the file shares, the
finance system, the CRM, and usually a saved password manager with a session already open. No
credentials are needed because the machine already has them.

The barrier to exploiting it is not skill. It is the length of time someone is away from the desk
and whether anyone in the room would say something.

## Why it matters here

Open plan offices are designed for collaboration and are terrible for this. The person at the next
desk is not watching, visitors walk through, and the culture of "we all trust each other" is
exactly what makes the control feel unnecessary.

The risk is not mainly malicious colleagues. It is a contractor at an empty desk, a visitor
between meetings, or a cleaner with a trolley and thirty seconds.

## How it actually gets abused

- **Session hijack.** Change the bank details on a supplier record, email the finance team, done.
  No password typed, no login logged as unusual.
- **Credential harvesting.** Open the browser's saved passwords, or the password manager that is
  already unlocked.
- **Email from the real account.** A request from a genuine internal address defeats most
  phishing-awareness instincts.
- **Screen photography.** A whiteboard or a screen photographed from a corridor; often the
  screenshot ends up in a chat group.
- **The unlocked screen as a pretext.** "I was just checking something" is a complete explanation
  when the screen was already open.

## What you should do

1. Set a **short automatic lock** — 3 to 5 minutes is normal, 15 is too long.
2. Make locking habitual: a keyboard shortcut people use without thinking (Win+L, Ctrl+Cmd+Q).
3. Push the setting centrally rather than relying on individuals. Policy that isn't enforced is
   a suggestion.
4. Do not rely on a screensaver with a password as the only control — it fails on modern systems
   more often than people expect.
5. Keep the password manager locked when the machine is unattended, and set it to re-lock with
   the screen.
6. Desk-clear policy: nothing sensitive visible at the end of the day, including paper.
7. Make it socially normal to lock a colleague's screen for them, and to say so. The awkwardness
   is the whole control.

## How to check

Walk the floor at lunchtime and count unlocked screens. That number is the actual state of the
control, regardless of what the policy says.

Then check the enforced setting on a managed machine: how long until lock, and whether it can be
changed by the user.

## If it's already happened

Ask the person to change their password and terminate active sessions, then review what the
session did: sent mail, changed records, downloaded files.

Check for mailbox rules created during the window — forwarding rules are the standard technique
and are invisible in the sent items.

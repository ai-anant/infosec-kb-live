---
title: "The microphone in the bedroom"
slug: "voice-assistant-in-bedroom"
env: "home"
room: "Kids' room"
device: "Smart speaker / voice assistant"
severity: "medium"
weight: 50
effort: "medium"
summary: "A device whose entire purpose is to listen, placed in the room where people are most private, connected to an account with a payment method attached."
tags: ["iot", "privacy", "voice", "account"]
references:
  - title: "NCSC: smart devices and privacy"
    url: "https://www.ncsc.gov.uk/guidance/smart-devices-in-the-home"
    kind: "guidance"
  - title: "FTC: guidance on connected toys and devices"
    url: "https://www.cisa.gov/news-events/alerts/2017/07/17/fbi-releases-article-privacy-risks-associated-internet-connected-childrens-toys"
    kind: "guidance"
red_blue:
  - attack: "Obtain the household account and open Drop In on the bedroom speaker."
    defence: "Account 2FA, Drop In off, separate profiles per adult."
  - attack: "Install a skill that asks for calendar and contacts, and keeps the access."
    defence: "Quarterly skill review, minimum scopes, and removal of anything with no owner."
  - attack: "Read the stored recordings and transcripts attached to the account."
    defence: "Recordings set to auto-delete, human review opted out."
---

## What this is

A smart speaker holds a microphone, a network connection, a cloud account and usually a payment
method, because ordering things by voice is the feature. It listens for a wake word continuously
and records when it thinks it hears it. Third-party "skills" or "actions" installed on it run code
written by someone else and can be given broad permissions.

None of that is a secret. The question is whether it belongs in a bedroom, and whether anyone has
looked at what is attached to it.

## Why it matters here

The kitchen is a shared room and a speaker there is a convenience. A bedroom is different, and a
child's bedroom is more different again: it is the room where a child has the least ability to
consent and the least control over what the device does.

There is also a mundane risk that gets ignored: the account attached to the speaker is usually the
household's main account, the one with the shop and the subscriptions. A shared account with a
stored card is a purchase path that anyone with access to the device or the account can use.

## How it actually gets abused

- **Recording review.** Assistants keep snippets of what they misheard; those recordings are
  reviewable and, historically, were reviewed by contractors. People have found private
  conversations in their own history.
- **Third-party skills with excessive permissions.** A skill that reads your calendar, your
  contacts and your shopping list is a lot of access for a novelty.
- **Account takeover.** The speaker account is a login like any other. Reused passwords and no
  two-factor mean the account — including its purchase history and linked devices — is one breach
  away.
- **Shared household accounts.** One password for five people means one person's mistake is
  everyone's compromise, and no way to remove access for one person.
- **Physical access.** A visitor, a cleaner, a contractor alone in a room with a device that has
  a microphone and a mute button that is a button.

## What you should do

1. Decide whether a listening device belongs in a bedroom at all. "No" is a defensible answer and
   the most effective control available.
2. If it stays: turn the microphone off when it is not needed. Most devices have a hardware mute
   that physically cuts the mic — use it, and check that the light indicates muted.
3. Review installed skills and remove everything you cannot explain the purpose of. Do this
   quarterly; skills persist.
4. Turn on two-factor authentication on the assistant's account and remove the stored payment
   method if you do not use voice purchasing.
5. Give each adult their own profile or voice match, so activity is attributable and access is
   revocable.
6. Delete voice recordings on a schedule. The setting exists in every major assistant's privacy
   menu; the default is not "off".
7. For children's devices, check the parental controls and the account it is signed into — often
   it is a parent's account that was signed in during setup and never changed.

## How to check

Open the assistant's privacy page and look at the voice history. Read three entries at random. That
is what is stored, and it is stored per account, not per device.

Then look at the list of devices on the account. Every echo, every speaker, every display, with
its location name. If one is in a room you did not expect, someone added it.

## If it's already happened

Change the account password and sign out all devices, then re-pair them. Review purchase history
and linked cards. Remove third-party skills wholesale rather than auditing them one at a time, and
delete the stored recordings — they are not needed for the device to work.

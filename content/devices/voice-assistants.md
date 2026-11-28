---
title: "Always-listening assistants: Alexa, Google, Siri"
layout: "device"
category: "voice"
envs: ["home", "office"]
weight: 60
summary: "A microphone in the room, a wake word on the device, and everything after it going to somebody's cloud. The interesting question is not whether it listens — it is what happens after it decides it heard you."
issues: ["home/issues/voice-assistant-in-bedroom"]
tags: ["microphone", "cloud", "skills", "privacy", "transcripts"]
red_blue:
  - attack: "Take the household account and listen through Drop In."
    defence: "Account 2FA, Drop In off, and one profile per adult."
  - attack: "Install a skill with calendar and contact access that is never removed."
    defence: "Quarterly skill audit with least privilege; anything unexplainable comes out."
  - attack: "Read the recordings and transcripts stored against the account."
    defence: "Auto-delete on, human review opted out, hardware mute when not in use."
---

## How it works

The device is always listening in the narrow sense: a low-power chip watches the audio stream for
a wake word — "Alexa", "Hey Google", "Siri". That detection happens on the device itself, which is
why the light comes on instantly and why the audio before the wake word is (in normal operation)
not transmitted.

After the wake word, the audio is streamed to the vendor's cloud, transcribed, matched to an
intent, acted on, and a response comes back. The transcript and often the audio are stored against
the account. That is the design, not a defect: it is how you get "what's the weather" answered in
under a second on a device that costs less than a takeaway.

The capability that makes these useful is also the one that makes them risky — **third-party
skills** (Alexa) and **actions** (Google) are apps written by anyone, installed with a phrase, and
granted permissions over your calendar, contacts, shopping list or smart home. Nothing about the
interaction tells you who wrote the thing answering.

Around the assistant sits an ecosystem that is less discussed: **Drop In** and similar features
that turn a speaker into an open intercom, **Amazon Sidewalk**, which uses domestic devices as a
shared low-power mesh for the neighbourhood, and household profiles that share one account across
several people.

## What's inside

- A microphone array, and on some models a camera
- A cloud account holding transcripts, purchase history, and linked devices
- A wake-word engine that can mishear, and does
- Third-party skills with broad OAuth scopes
- A hardware mute button — the only control that physically cuts the microphone
- For displays: a camera, and often a video calling feature

{{< env home >}}
### What goes wrong at home

- The device in the bedroom, where the conversations are the ones people would least like
  transcribed.
- One household account for everyone, holding the payment method, with no way to tell who asked
  for what or to remove one person's access.
- Voice purchasing enabled, so a child, a guest or a television advertisement can order things.
- Skills installed once for a novelty and never removed, retaining calendar and contact access.
- Drop In enabled, which turns the speaker in a child's room into an intercom that anyone with the
  account can open.
- The recordings themselves: reviewable, shareable with contractors historically, and never
  deleted by default.

### What the microphone does not tell you

**Misheard wake words are the normal case, not the exception.** The interesting risk is not
surveillance-by-design; it is a device that decides it heard something, transmits thirty seconds of
a private conversation, and files it against your account where you will never look.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The same device in a boardroom is a **transcription device for confidential meetings**, whether
  or not that is why it was installed. Minutes of a restructuring discussion, in a vendor cloud,
  under a consumer account.
- It is frequently signed into an individual's personal account — the person who set it up — so
  the organisation has no control and the individual has all of it.
- Meeting-room assistants integrated with calendaring join calls automatically, and can be
  invoked by anyone who knows the room name.
- Reception and lobby devices make a good listening post: visitor conversations, phone calls taken
  at the desk, names and companies.
- Voice profiles enrolled for personalisation are biometric data, with the retention and consent
  questions that implies.
- The corporate account, if there is one, is usually a shared login with the password in a
  spreadsheet, because procurement bought twelve of them.

### The office-specific failure

**The device nobody owns.** It was bought with a team's budget, set up on someone's personal
account, is on the guest Wi-Fi, and appears on no asset register. It is in the room where the
board meets, and it has been recording since 2022.
{{< /env >}}

## What to check

- Does the device have a hardware mute, and is it actually muted when not needed?
- Which account is it signed into, and whose payment method is attached?
- What skills or actions are installed, and what can each one read?
- Is Drop In, calling, or any always-on video feature enabled?
- Where are the recordings, how long are they kept, and who can review them?

## What to do

- Decide per room. A bedroom and a boardroom are not the same decision; "no" is a defensible
  answer for both.
- Use the hardware mute, and verify the indicator.
- Give each adult their own profile or voice match, and remove the shared household account from
  the payment method.
- Delete recordings on a schedule, and turn off human review of voice data where the vendor allows.
- In an office: one corporate account, owned by IT, on the corporate network, with a written answer
  to "what happens to the transcript of a board meeting".

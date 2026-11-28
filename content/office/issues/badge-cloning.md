---
title: "Badges that can be copied in seconds"
slug: "badge-cloning"
env: "office"
room: "Reception"
device: "Proximity badge reader (125 kHz)"
severity: "high"
weight: 30
effort: "medium"
summary: "Older proximity badges carry a fixed number and no cryptography. A reader the size of a phone can copy one from a metre away, and the copy opens the door."
tags: ["physical", "access-control", "rfid"]
references:
  - title: "Proxmark3 — open RFID research hardware"
    url: "https://github.com/RfidResearchGroup/proxmark3"
    kind: "tool"
  - title: "CISA: Physical Security"
    url: "https://www.cisa.gov/topics/physical-security"
    kind: "guidance"
red_blue:
  - attack: "Clone a 125 kHz badge from a metre away with a handheld reader."
    defence: "Migrate to cryptographic or mobile credentials; badge plus PIN on sensitive doors."
  - attack: "Follow somebody through the door carrying a box."
    defence: "Reception training, and a mantra that holding the door for a stranger is the wrong kind of polite."
  - attack: "Use a badge that should have been deactivated when the person left."
    defence: "Same-day deactivation, and a quarterly reconciliation against the staff list."
---

## What this is

Many office door badges use 125 kHz proximity technology from the 1990s. The badge transmits a
static identifier — effectively a serial number — when it is near a reader. There is no
challenge, no secret, and no expiry. If you know the number, you can make a badge that has it.

The hardware to do this costs less than a dinner. It is sold openly, documented thoroughly, and
used legitimately by locksmiths and security testers.

Newer badges — 13.56 MHz with cryptographic authentication, or mobile credentials — are
meaningfully better. Plenty of buildings still run the old ones because they work and nobody has
had a reason to change them.

## Why it matters here

A badge is a physical key that is also worn visibly on a lanyard, photographed at conferences,
and left on desks. Once the number is copied, the building's access control system believes the
holder is the employee — including for the door to the server room, the comms cupboard, and the
floor with the finance team.

It also composes badly with tailgating. One cloned badge plus one polite "can you hold that"
defeats a door that would otherwise require an insider.

## How it actually gets abused

- **Cloning from proximity.** A handheld reader records a badge number from a metre away in a
  lift, a queue, or a coffee shop. The copy is a blank card written in seconds.
- **Photographing badge numbers.** On cheaper systems the number is printed on the badge. A photo
  of a lanyard at a conference is enough.
- **Lost badges.** A badge reported lost is often not deactivated quickly, and a badge found by a
  cleaner may never be reported at all.
- **Tailgating.** The cheapest attack, which needs no equipment: follow someone through a door
  while carrying something heavy.
- **Reception as the weak point.** Visitors are signed in and escorted in policy but not in
  practice, and the visitor log lists names and companies for anyone at the desk to read.

## What you should do

1. Find out what technology the badges are. 125 kHz is the old one; a reader that responds to a
   badge waved from several centimetres away, with no tap, is usually 125 kHz.
2. Migrate to 13.56 MHz with cryptographic mutual authentication, or to mobile credentials. This
   is a capital project, but it is the only real fix.
3. Until then: enforce badge deactivation on the same day someone leaves, and audit the list of
   active badges against the list of current staff every quarter.
4. Require badge **and** PIN for the sensitive doors — server room, comms cupboard, finance.
   Two factors means a cloned number is not enough.
5. Train reception on tailgating, and put the visitor log face-down or in a system.
6. Ask people not to photograph badges, and give out lanyards that cover the number if it is
   printed.
7. Review door alarm data: a badge used at two doors in different parts of the building within a
   minute is a clone, not a fast walker.

## How to check

Look at the badge. If it has a printed number and no chip visible, it is likely the old technology.
Ask the facilities or security team directly — they usually know, and often know it is a known
gap.

Then look at the logs, if you can get them: out-of-hours entries, entries by people on leave, and
the same badge at two doors at once.

## If it's already happened

Deactivate the badge immediately rather than waiting for a report, and check the access logs for
where it was used. Pull CCTV for the entries that do not match the person's known location.

If a cloned badge opened a sensitive door, treat the room as visited and review what was in it —
which is usually paperwork, keys, or a network port.

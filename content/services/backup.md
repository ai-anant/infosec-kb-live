---
title: "Backup and recovery"
layout: "service"
category: "operations"
hosted: "hybrid"
weight: 70
summary: "The system that decides whether an incident is a bad week or the end of the company — which is why attackers go for it first, before they encrypt anything else."
issues: []
tags: ["3-2-1", "immutable", "rpo", "restore-test"]
red_blue:
  - attack: "Delete the backup catalogue first, so the recovery path disappears before the encryption starts."
    defence: "Immutable or offline copies, with credentials that do not live in the directory."
  - attack: "Encrypt the backup appliance because it was on the same network with a domain account."
    defence: "Backup infrastructure segmented, no domain trust, separate admin credentials."
  - attack: "Discover at restore time that the job has been failing quietly for months."
    defence: "Quarterly restore test, timed, with the result written down."
---

## How it works

A backup is a copy plus the ability to restore it, and only the second half is difficult. Three
numbers and one rule describe the whole discipline:

- **RPO** — how much data you can afford to lose, in time. This decides frequency.
- **RTO** — how long you can afford to be down. This decides infrastructure, not storage.
- **Retention** — how far back you can reach, which decides whether you survive a compromise that
  ran quietly for six weeks.
- **3-2-1** — three copies, two media, one offsite. Still the correct heuristic, thirty years on.

The implementations are snapshots (fast, on the same system, useless against deletion of the
system), image-level backups (bare-metal restore), and replication (not a backup at all — it
faithfully copies the encryption). The distinguishing feature of a serious backup is that it cannot
be deleted by the credentials that protect the production environment.

## What's inside

- The backup server or appliance, which holds credentials to everything it protects
- An agent on every host, running with high privilege — and therefore a target itself
- The catalogue, which maps what exists where; lose it and the backups are unreadable
- Storage: disks, object storage, tape, and the immutability setting on each
- The restore process, documented to varying degrees and tested to varying degrees
- The credentials for the backup software, often a domain account with broad rights

{{< env "Small office" >}}
### What goes wrong in a small office

- A nightly copy to an external drive that has never been restored from.
- The drive sitting on the same desk, connected to the same machine, encrypted by the same ransomware.
- "We have a NAS with RAID" — which is neither a backup nor a defence against deletion.
- The one person who knows how the backup works has left, and the documentation is a Post-it.
- Backup jobs that have been failing silently for months, because nobody reads the success rate.

### The small-office specific failure

**The untested restore.** Everything looks fine until the day it is needed, and then the backup
contains an empty database, an excluded folder, or a file the software could not open. The test is
the control; the job is just intent.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **The backup infrastructure is on the domain**, managed by a domain account, so an attacker who
  reaches domain admin can delete the catalogue before encrypting production.
- **No immutability.** Object storage offers write-once retention and most organisations leave it off
  because it complicates deletion requests.
- **Backup software is internet-facing** for remote administration, and backup products have a long
  history of pre-authentication vulnerabilities.
- **Retention shorter than dwell time.** Ransomware groups operate for weeks before encrypting; a 14-day
  retention window means every clean copy has already been cycled out.
- **Restore tests are annual, partial, and performed by the same team that runs the backups.**

### The larger-organisation specific failure

**The recovery plan assumes the team.** In the middle of a ransomware event the people who run
backups are the people doing forensics, talking to insurers and rebuilding servers. The plan needs to
work with a named deputy, documented steps and credentials available offline.
{{< /env >}}

## What to check

- When did you last restore something real, end to end, and how long did it take?
- Can the account that runs backups delete the backups? Can a domain administrator?
- What is the retention window, in days, and how does it compare to a realistic dwell time?
- Is the backup infrastructure reachable from the internet?
- Are the credentials needed for recovery available if the directory is down?

## What to do

- Make backups immutable or offline: object-lock retention, or tape, or a drive that is physically
  disconnected. This is the single most effective control against ransomware.
- Keep credentials for recovery outside the directory — a sealed envelope, a password manager that
  is not federated to the thing you are recovering.
- Test a restore quarterly, and time it. Write down what broke.
- Retain at least 30 days, and keep one monthly copy for a year if the data matters.
- Segment the backup network and never expose the console to the internet.
- Document the plan for someone who is not in the room.

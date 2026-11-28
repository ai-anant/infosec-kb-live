---
title: "The network drive"
layout: "device"
category: "storage"
envs: ["home", "office"]
weight: 20
summary: "A small Linux server with disks in it, a web admin page, and a habit of being reachable from the internet because somebody wanted their photos on holiday."
issues: ["home/issues/nas-exposed-to-internet", "office/issues/exposed-admin-panels"]
tags: ["smb", "nfs", "raid", "snapshots", "ransomware"]
tech: ["technologies/smb"]
red_blue:
  - attack: "Exploit a pre-authentication flaw on an appliance that is internet-facing by design."
    defence: "No port forward; remote access through a VPN; firmware on a schedule rather than a mood."
  - attack: "Read the shares through a guest-enabled folder nobody remembers creating."
    defence: "Guest access off, per-user permissions, and a share named 'everyone' treated as a finding."
  - attack: "Encrypt the drive with the same credentials that protect the backups to it."
    defence: "A copy that is offline or immutable, with different credentials from production."
---

## How it works

A NAS is a computer. It runs Linux, boots from flash, and exposes its disks over network file
protocols: **SMB** (which Windows calls a share), **NFS**, and on older units AFP. Clients mount
those shares and they behave like local folders, which is exactly the danger — once mounted, the
distinction between "my files" and "the network" disappears for the user and for any software
running as that user.

Most units also run a small app platform: a photo organiser, a media server, a backup target, a
sync client. Each of those apps listens on a port, runs with elevated rights, and is updated on a
different schedule from the firmware.

RAID is the thing most often misunderstood. It protects against a disk dying. It does not protect
against deletion, encryption, or a bad sync — it faithfully mirrors all three.

## What's inside

- An admin web interface, often on port 5000/5001 or 443, with a known default account
- SMB/NFS shares with permissions that default to permissive
- A cloud relay or DDNS feature so the unit can be reached from outside
- App packages, each with its own update cycle and vulnerability history
- A snapshot feature that is usually available and usually switched off
- A USB port for an external disk — the simplest backup that exists, and rarely used

{{< env home >}}
### What goes wrong at home

- Remote access turned on so holiday photos work, forwarding a port straight to the admin page.
- Firmware from three years ago, on a device class with a long history of pre-authentication
  remote code execution.
- One share called "shared" with guest access enabled, because permissions got in the way.
- The admin password is the same as the Wi-Fi password, or the one on the sticker.
- It is the family's only copy of every photograph, and it is the backup destination for the
  laptops, so one incident removes all copies at once.

### What people usually miss

**A NAS is not a backup.** If it is the only place the photos exist, it is primary storage with
extra steps. The backup is the drive that gets unplugged and put in a drawer.

**The apps are the attack surface, not the filesystem.** Photos, media server, download station,
Docker — each is a separately maintained service, and the vendor's firmware update does not
necessarily update them.
{{< /env >}}

{{< env office >}}
### What is different in an office

- It is a file server, so shares map to business functions: finance, HR, projects, "everyone".
  Permissions were set when the share was created and audited never.
- It is the ransomware target of choice for small organisations, because it holds the only copy of
  the thing the business cannot lose, and because encryption of a NAS is fast and total.
- It is frequently the backup destination *and* on the same network as what it backs up, so a
  single set of credentials removes both the data and the recovery path.
- Snapshots exist and are off, which is the difference between an incident and a disaster.
- The unit is joined to the domain for convenience, giving every domain user a mapped drive to
  everything.

### The office-specific failure

**The service account in the sync app.** A NAS running a cloud-sync or backup agent usually
authenticates to something else with a stored credential — a mail account, a cloud bucket, the
domain. That credential is the real prize, and it is sitting in a web interface protected by
whatever the installer chose in 2018.
{{< /env >}}

## What to check

- Is the admin page reachable from outside the building? Test from mobile data.
- Do the shares allow guest or "everyone" access?
- Are snapshots enabled, and does a restore actually work?
- Is there a copy of this data that is offline, or on a different system entirely?

## What to do

- Remove internet exposure. Use the vendor's cloud relay or a VPN, never a port forward to the
  admin page.
- Set per-user permissions, disable guest access, and remove shares nobody can name an owner for.
- Turn snapshots on, and test one restore.
- Keep an offline copy, rotated. In an office, that is a documented job with a named owner.
- Patch firmware and the app packages separately, on a schedule.

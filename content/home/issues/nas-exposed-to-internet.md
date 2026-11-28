---
title: "The network drive that is open to the internet"
slug: "nas-exposed-to-internet"
env: "home"
room: "Study"
device: "NAS / home server"
severity: "high"
weight: 30
effort: "medium"
summary: "The box holding every photo and every document in the house is often the one device in the house deliberately made reachable from outside — and it is running an operating system nobody ever updates."
tags: ["nas", "backup", "ransomware", "exposure"]
references:
  - title: "CISA: Known Exploited Vulnerabilities catalog"
    url: "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"
    kind: "data"
  - title: "IBM: Cost of a Data Breach"
    url: "https://www.ibm.com/reports/data-breach"
    kind: "report"
red_blue:
  - attack: "Exploit a pre-authentication flaw on the admin page that was forwarded from the router."
    defence: "No port forward; remote access through a VPN, firmware current."
  - attack: "Encrypt the shares and the snapshots with the same credentials used to log in."
    defence: "Snapshots on separate credentials, and one copy that is offline or immutable."
  - attack: "Browse a share with guest access enabled and read everything the household owns."
    defence: "Guest access off, per-user permissions, access-based enumeration on."
---

## What this is

A network-attached storage device is a small computer with disks in it. It runs Linux, it has a
web administration page, it often has photo apps, media servers and remote-access features, and
it is usually bought by the person in the house who is most comfortable with technology. Which
means it gets configured properly once, and then not touched for four years.

The specific failure is a combination: remote access turned on so photos are available away from
home, firmware never updated, and admin credentials that are either the default or the same one
used everywhere else.

## Why it matters here

It holds the things that cannot be regenerated. Photographs, scanned documents, tax records,
anything someone bothered to back up. A NAS is also — by design — the backup destination for
everything else in the house, so when it is gone, the other copies are usually on the machines
that were wiped as well.

It is the highest-value, lowest-maintenance device in the building. That is a bad pairing.

## How it actually gets abused

- **Pre-authentication remote code execution** on NAS firmware has been a recurring pattern for a
  decade. Because these devices are internet-facing by design, a single vulnerability is not a
  theoretical risk — it is a mass-exploitation event within days of publication.
- **Ransomware groups target NAS devices specifically**, because a NAS is where small
  organisations and households keep their only copy of things. Encryption of a NAS is often
  total: the appliance is bricked as well as the data within it.
- **Deadbolt and similar campaigns** have hit tens of thousands of consumer NAS units by
  exploiting exactly one known vulnerability on devices that had not been updated.
- **Open SMB shares** — a share with no password, or guest access enabled for convenience — let
  anyone on the network, including a compromised smart device, read everything.

## What you should do

1. Turn off the features you do not use: media server, web server, FTP, SSH, "cloud" relay apps,
   remote access. Each is a door, and most households need at most one of them.
2. If you need access from outside, use the vendor's cloud relay or a VPN — not a port forward
   straight to the admin page.
3. Update firmware on a schedule. Put it in a calendar reminder; these devices do not nag.
4. Change the admin password to a unique one, and turn on two-factor if offered.
5. Use a standard user account for daily access, keeping the admin account for updates only.
6. Turn off guest access on every share. Set permissions per user, not "everyone read/write".
7. Keep a **second copy that is not on the network** — an external drive, rotated, or an offline
   backup. A NAS is not a backup if it is the only copy.

## How to check

Look at the router's port-forwarding list. Anything forwarded to the NAS should be a deliberate
decision you can name out loud. Search your public IP on a service like Shodan; if the NAS admin
page appears, it is exposed.

Then look at the shares: open one from a device that is not normally allowed and see whether it
opens.

## If it's already happened

Disconnect the NAS from the network first, not after. Check the vendor's advisories for the
specific model and firmware — mass exploitation is usually announced with a model list. Do not pay
a ransom on a home NAS; recovery rates are poor and payment funds the next campaign.

Rebuild rather than clean: reinstall firmware, restore data from an offline copy, and re-issue
credentials. Then work out how the data got out — the answer is usually the port forward.

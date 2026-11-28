---
title: "Printers and multifunction devices"
layout: "device"
category: "printing"
envs: ["home", "office"]
weight: 110
summary: "A server with a paper tray. It holds documents, credentials, and an admin password that is almost always the default."
issues: ["office/issues/mfp-default-admin"]
tags: ["mfp", "spooler", "scan-to-email", "ldap", "stored-jobs"]
tech: ["technologies/smb"]
red_blue:
  - attack: "Log into the web interface with the vendor default and change the scan-to-email destination."
    defence: "Admin password changed; interface restricted to a management VLAN."
  - attack: "Read the LDAP bind credentials out of the address book."
    defence: "Minimum-privilege service account, password held in a vault rather than on the device."
  - attack: "Recover documents from the disk when the device goes back at end of lease."
    defence: "Job retention of hours, secure erase, and a wipe step in the return process."
---

## How it works

A modern printer is a Linux computer with a print engine attached. It runs a web server for
administration, a spooler that queues jobs, and — on multifunction devices — a scanner that emails
documents, writes them to a network share, or files them in a document management system.

To do the scanning part, the device has to authenticate somewhere. It holds an SMTP account for
scan-to-email, an SMB credential for scan-to-folder, and often an LDAP bind account so it can look
up contacts in the corporate directory. Those credentials sit in the device's configuration,
readable by anyone who can log into the admin page.

Print jobs are not ephemeral. Most devices spool to an internal disk or flash, and hold completed
jobs until the space is reused. Print, fax and scan archives persist long after the paper is in the
bin.

## What's inside

- A web admin interface, typically with a vendor default password
- An internal disk holding spooled and scanned documents
- An address book, often populated from LDAP, with the bind credentials stored alongside
- Protocols nobody uses: Telnet, FTP, IPP exposed broadly, raw port 9100
- Firmware updated separately from everything else, if at all
- On leased devices: a return process that does not wipe the disk

{{< env home >}}
### What goes wrong at home

- An inkjet connected to Wi-Fi by whoever set it up, with the admin page open and password default,
  so anyone on the network can read its job history.
- A document printed and forgotten in the tray: a passport scan, a bank letter, a medical result.
- The printer's cloud service enabled so it can be printed to from anywhere, which means the vendor
  account is now a route into the device.
- A web-connected printer receiving unsolicited jobs from the internet — a real and well-documented
  phenomenon, sometimes with a message printed on them.
- A device recycled or given away with the disk intact.

### What people usually miss

**The job history.** Most printers will show you the last fifty documents printed, by name, to
anyone who opens the web interface.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The device is joined to the directory, so it holds a real domain service account with read access
  to a share or to LDAP.
- Scan-to-email means the device can send mail as a service account, to any address it is
  configured for. Changing that destination is a two-click data exfiltration path.
- Print jobs from finance, HR and legal sit on the same disk, and pull printing is rare because
  "it's inconvenient".
- The device is on the office network, on the guest network if the vendor set that up, and reachable
  from the internet on a public address more often than anyone expects.
- Firmware updates require a maintenance window nobody schedules, so it runs the version it shipped
  with.
- Lease returns: the device goes back to the supplier with the disk in it.

### The office-specific failure

**PrintNightmare, and its successors, live here.** The print spooler has been a reliable source of
remote code execution for years, and printers are the asset class least likely to be in the patch
cycle at all.
{{< /env >}}

## What to check

- Can you reach the printer's web page from a normal desk? Does the default password work?
- What is in the address book, and what credentials are stored?
- Is there a job or scan archive on the disk, and how long is it kept?
- Does the device answer on the internet? Search the public IP.

## What to do

- Change the admin password; disable Telnet, FTP and any unused protocol.
- Set job retention to hours, and enable secure erase or disk encryption.
- Replace the directory bind account with a minimum-privilege service account, and store its
  password in a secrets manager rather than in the device.
- Segment printing so it cannot reach the file server directly.
- In an office: require badge release at the printer so jobs are not sitting in a tray, and wipe the
  disk before any lease return.

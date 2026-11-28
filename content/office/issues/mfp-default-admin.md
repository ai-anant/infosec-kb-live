---
title: "The printer that knows your domain password"
slug: "mfp-default-admin"
env: "office"
room: "Print room"
device: "Multifunction printer / scanner"
severity: "medium"
weight: 40
effort: "low"
summary: "A multifunction printer is a small server with a hard disk, a web admin page, stored documents, and often a domain service account in its address book."
tags: ["printer", "default-creds", "stored-data"]
references:
  - title: "NCSC: managing deployed devices"
    url: "https://www.ncsc.gov.uk/collection/device-security-guidance/managing-deployed-devices"
    kind: "guidance"
red_blue:
  - attack: "Log into the printer's web interface with the default password and read the address book."
    defence: "Admin password changed; the interface restricted to a management network."
  - attack: "Export the LDAP bind credentials stored in the device and authenticate with them."
    defence: "A minimum-privilege service account, password vaulted rather than stored on the device."
  - attack: "Recover documents from the disk when the device is returned at end of lease."
    defence: "Secure erase or encrypted storage, and a wipe step in the lease-return process."
---

## What this is

The machine that prints and scans is a computer. It runs an operating system, serves a web
administration page, keeps a hard disk for spooled jobs and scan-to-email addresses, and is
frequently joined to the corporate directory so it can look up contacts.

Default admin credentials on these devices are the norm, not the exception. So is a stored
service account, because scan-to-email needs one to authenticate to the mail server, and
scan-to-folder needs one to write to a share.

## Why it matters here

Nobody thinks of the printer as part of the estate, which is exactly why it is usually the least
patched and least monitored device on the network. It is on the internal network, trusted, and
often reachable from the guest network too, because someone needed to print from a laptop.

The documents it holds are not abstract: contracts, offer letters, payslips, medical notes and
identification scans pass through it every week.

## How it actually gets abused

- **Default admin login** on the web interface, giving access to the address book, the job
  history, and often the ability to configure scan-to-email to an attacker's address.
- **Stored documents.** Spooled jobs and scan archives persist on the internal disk until
  overwritten. A disposed printer is a data breach waiting for a skip.
- **LDAP bind credentials in the address book**, readable by anyone who can log into the admin
  page, giving a domain account to authenticate with.
- **Scan-to-SMB into a share everyone can write to**, which is both a data leak and a place to
  drop malicious files.
- **Pass-back attacks**: the printer is told to authenticate to an attacker's server, and hands
  over the stored service account credentials.

## What you should do

1. Log into the web interface and change the admin password. Check first whether it is still the
   vendor default.
2. Disable the protocols nobody uses: Telnet, FTP, IPP over the internet, and any "web services"
   you cannot name.
3. Turn on **secure erase** or disk encryption, and wipe the storage before disposal or lease
   return.
4. Replace the LDAP bind account with a service account with the minimum read permissions, and
   store its password in a secrets manager rather than in the address book where possible.
5. Restrict who can reach the printer's web interface — management VLAN, not the whole office.
6. Put printers on their own network segment. They are the most compromised device type in most
   office networks and the least defended.
7. Keep firmware updated, and set a job retention period of hours rather than days.

## How to check

Open the printer's IP address in a browser. If a login page appears with no certificate warning
and the default credentials work, that is the finding.

Then look at the address book and the job history: what is stored, and who can see it.

## If it's already happened

Wipe the device's storage, rotate the service account and any directory credentials configured on
it, and check the mail server logs for scan-to-email sent to unfamiliar addresses.

Then review what the account could reach. A print service account with read access to a finance
share is a much bigger problem than a printer admin page.

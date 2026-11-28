---
title: "Active Directory and Entra ID"
layout: "service"
category: "identity"
hosted: "hybrid"
weight: 10
summary: "The directory everything trusts. Whoever controls it is not an administrator of one system — they are every user in the organisation at once."
issues: ["office/issues/vpn-without-mfa", "office/issues/exposed-admin-panels"]
tags: ["kerberos", "ldap", "gpo", "entra", "tier-0"]
tech: ["technologies/dns"]
red_blue:
  - attack: "Request a service ticket for an account with a registered service name and crack the password offline."
    defence: "Group managed service accounts, or 25+ character service account passwords rotated on a schedule."
  - attack: "Spray one common password across every account in the directory."
    defence: "MFA on every interactive path, account lockout tuned, and a banned-password list."
  - attack: "Replicate the directory with the rights inherited by a forgotten admin account."
    defence: "Tier-0 ACL review, alerting on directory replication from non-DC hosts."
  - attack: "Abuse a certificate template that lets the requester specify who the certificate is for."
    defence: "Annual AD CS template review; remove requester-supplied subject names."
---

## How it works

Active Directory is two things wearing one name: a **database** of users, computers and groups,
queried over LDAP; and an **authentication service**, Kerberos, which issues the tickets that prove
who you are to every Windows machine and most applications on the network.

The flow is short and worth knowing, because most attacks are a variation on it. You log in and the
domain controller gives you a **ticket-granting ticket** — proof you authenticated, valid for hours.
When you open a file share, your machine presents that ticket and asks for a **service ticket** for
that specific service. The service trusts the ticket because it trusts the domain controller.

Three consequences fall out of that design, and they explain most of what goes wrong:

- **Service accounts have a secret tied to a service name.** Anyone who can request a ticket for
  that service can take it away and crack the password offline, at leisure. No lockout, no alert.
- **Trust flows downhill, badly.** A workstation administrator is not supposed to be able to become
  a domain administrator, but the permission graph is dense and nobody has drawn it.
- **The domain controller is the whole game.** Everything above is only as strong as the machine
  holding the database and the key used to sign those tickets.

Entra ID is the cloud half. It speaks SAML and OIDC rather than Kerberos, and it is where
**Conditional Access** lives — the policy engine that decides whether a login is allowed based on
device, location, risk and group. The two are joined by a synchronisation server (Entra Connect)
which holds credentials to both worlds and is, functionally, tier zero.

## What's inside

- Domain controllers, and their database file — the crown jewel, copied by anyone with replication
  rights
- The **krbtgt** account, whose password signs every ticket; changing it twice is the recovery step
  after a domain compromise
- Group Policy, delivered from a share that every machine reads at boot, including startup scripts
- Service accounts, which frequently hold more privilege than the humans
- Certificate Services (AD CS), if it exists — a parallel authentication system, often unmanaged
- Entra: global administrators, app registrations, Conditional Access policies, break-glass accounts,
  and the sync server's own credentials

{{< env "Small office" >}}
### What goes wrong when one person is the IT department

- A single domain controller, physically in a cupboard, patched when something breaks.
- The IT person is a domain administrator and does everything — email, browsing, a bit of scripting —
  from an account with those rights, on a machine with those rights.
- The backup software, the antivirus console and the print server all run as domain administrator,
  because that made them work.
- One local administrator password, identical on every machine, so one stolen laptop is every
  laptop.
- No MFA on anything that matters, because "we're behind a firewall".
- Shared accounts: `admin`, `info`, `reception`, each with a password three people know.

### The small-office specific failure

**The sync server nobody notices.** Going cloud-only leaves an Entra Connect box somewhere, holding
a highly privileged sync account and, on some configurations, copies of password hashes. It is
rarely patched, rarely monitored, and it is the shortest path from an on-premises foothold to the
entire cloud tenant.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **No tiering.** Domain controllers, admin workstations and the marketing team's laptops all live on
  one flat network, so a phished marketing account is two hops from a domain controller.
- **The helpdesk can reset anyone.** A service desk that can reset a domain administrator's password
  is a domain administrator, in practice.
- **AD CS misconfiguration.** Certificate templates that let a requester specify who the certificate
  is for turn a normal user into any user, including a domain controller. It is a single checkbox,
  and it is one of the most reliable findings in real environments.
- **Stale privilege.** Groups accumulate members; `Domain Admins` has people who left; service
  accounts have interactive logon rights nobody intended.
- **Break-glass accounts** that exist, are never used, and are never monitored — so a login as one is
  the loudest possible signal, and nobody is listening.

### The larger-organisation specific failure

**The permission graph nobody owns.** Every organisation of size has a path from an ordinary user to
domain administrator through nested groups, ACLs on objects, delegated rights and certificate
templates. It was built by accretion and no single person can describe it. Attackers do not need a
vulnerability — they need ten minutes with a graph tool.
{{< /env >}}

## What to check

- Who is a domain administrator, an enterprise administrator, or a global administrator — and can
  every name be justified today?
- Are privileged accounts used for daily work, or only for privileged work?
- Is the sync server on the same network as ordinary workstations? What credentials does it hold?
- Is there a certificate authority, and who can request certificates for other users?
- Does the helpdesk have a documented, verified process for resetting a privileged account's MFA?

## What to do

- Separate privileged accounts from daily ones, and put privileged work on separate machines.
- Treat the synchronisation server, the certificate authority and the hypervisor as tier zero, with
  the same protections as a domain controller.
- Rotate local administrator passwords per machine, and stop reusing one across the estate.
- Require MFA on every path into identity, including the helpdesk's reset flow.
- Restrict who can modify group membership, and alert on changes to privileged groups.
- Audit certificate templates once a year. If AD CS exists, this is not optional.

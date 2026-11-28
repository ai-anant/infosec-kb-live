---
title: "SMB and file sharing"
layout: "tech"
layer: "application"
category: "filesharing"
weight: 70
summary: "The protocol behind every Windows share and most network drives. It authenticates with a hash you can replay, and older versions will happily negotiate themselves down to something worse."
used_in:
  - label: "The network drive"
    url: "devices/network-drive"
  - label: "Printers and multifunction devices"
    url: "devices/printers"
  - label: "Active Directory"
    url: "services/active-directory"
red_blue:
  - attack: "Authenticate to a share with a captured NTLM hash rather than a password, because the hash is the credential."
    defence: "Disable NTLM where Kerberos can do the job; enforce SMB signing so a relayed session cannot be established."
  - attack: "Relay an inbound NTLM authentication to a file server and inherit the victim's access without cracking anything."
    defence: "SMB signing required on client and server, LDAP signing and channel binding, and no NTLM where it is not needed."
  - attack: "Negotiate the connection down to SMBv1, where the pre-authentication bugs of 2017 still live."
    defence: "SMBv1 removed, not disabled; verify with a scan rather than a policy document."
  - attack: "Browse a share that permits anonymous or guest access and map the file layout of the company."
    defence: "Guest access off, restrictive share permissions, and access-based enumeration so unreadable folders are invisible."
  - attack: "Use a service account with write access to every share to encrypt or exfiltrate the lot."
    defence: "Per-share least privilege, separate backup credentials, and alerting on mass writes or deletions."
  - attack: "Bypass share permissions by assuming NTFS permissions are the same thing — one is checked before the other, and the more restrictive wins only if both are set correctly."
    defence: "Set share and NTFS permissions deliberately, and audit effective access rather than configured access."
---

## How it works

SMB is a stateful protocol with four stages. **Negotiation** agrees a dialect — and the dialect list
matters, because it includes SMBv1 on many systems. **Session setup** authenticates, usually with
NTLM or Kerberos. **Tree connect** mounts a share. Then **file operations** proceed.

Two authentication models explain most of the security history:

- **Kerberos** issues a ticket for a specific service, and the server trusts the domain controller's
  signature. There is no password on the wire, and a ticket is bound to a service.
- **NTLM** proves knowledge of a password hash through a challenge-response exchange. The consequence
  is that the hash itself is enough to authenticate — which is why "pass the hash" exists, and why
  relaying NTLM to another service is so effective.

**SMB signing** signs each message so it cannot be altered or replayed by a party in the middle,
which is what blocks relay. It is available in every version and enabled by default in almost none of
the ones in the wild.

**Share permissions** and **NTFS permissions** are two separate layers, and effective access is the
more restrictive of the two — but only if both were set on purpose.

## The layers you can attack

1. **The dialect.** SMBv1 negotiation gives an attacker a decade of pre-authentication bugs.
2. **The authentication.** NTLM hashes are bearer credentials; capture one and you are that user.
3. **The relay.** An inbound authentication can be forwarded to another server, and signing is what
   stops it.
4. **The share.** Guest access, "everyone" groups and inherited permissions make a fileserver a map
   of the organisation.
5. **The write path.** A share everyone can write to is both an exfiltration route and a place to
   drop something that will be opened.
6. **The service account.** One account with rights across every share is the ransomware shortcut.

## What to check

- Does any host still negotiate SMBv1? Scan rather than trust the inventory.
- Is SMB signing required on servers and on clients?
- Are guest and anonymous access disabled on every share?
- Which accounts have write access to more than one business function's data?
- When was effective access to the finance share last verified against who should have it?

---
title: "VPN access without a second factor"
slug: "vpn-without-mfa"
env: "office"
room: "Server room"
device: "VPN concentrator / remote access gateway"
severity: "high"
weight: 10
effort: "medium"
summary: "A password alone protecting the door into the corporate network. Every credential-stuffing list in existence has been tried against exactly this door, and it is how most ransomware starts."
tags: ["remote-access", "mfa", "credentials", "ransomware"]
references:
  - title: "CISA: Known Exploited Vulnerabilities catalog"
    url: "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"
    kind: "data"
  - title: "Verizon Data Breach Investigations Report"
    url: "https://www.verizon.com/business/resources/reports/dbir/"
    kind: "report"
red_blue:
  - attack: "Spray a short list of common passwords against the VPN portal, slowly, under the lockout threshold."
    defence: "MFA enforced on the portal, lockout tuned, and geographic or device restrictions."
  - attack: "Proxy the login page, relay the second factor in real time, and replay the resulting session."
    defence: "Phishing-resistant factors (passkeys or hardware keys) that a proxy cannot reuse."
  - attack: "Exploit an unpatched flaw in the VPN appliance itself and walk in with no credentials."
    defence: "Advisory monitoring, a named patch owner, and the appliance removed from direct internet exposure where possible."
  - attack: "Send push approvals until somebody taps yes to make it stop."
    defence: "Number matching, and rate limiting on authentication attempts."
---

## What this is

Remote access — VPN, SSL-VPN, remote desktop gateway — is how people work from home. It is also
the only door into the internal network that faces the internet, which makes it the single most
attacked service on any corporate perimeter.

The specific problem is authentication that ends at a password. Even a good password. Because a
password can be phished, reused, stuffed from a breach list, or guessed from spraying a common one
against every account in the directory.

## Why it matters here

A VPN login is not a small win for an attacker. It puts them inside the network, on the same
segment as the file servers, past the firewall rules that assume external traffic is hostile.
From there, the distance to domain administrator is usually a matter of a few days and no
exploitation at all — just enumeration and credential abuse.

It is also, in most companies, one of the few services where a single missing control converts
directly into a total compromise.

## How it actually gets abused

- **Credential stuffing.** Breach lists contain hundreds of millions of email/password pairs.
  Spray them at a VPN portal and a small percentage will work, because people reuse passwords.
- **Password spraying.** One common password tried against every account in the tenant, slowly
  enough to stay under lockout thresholds.
- **Phishing a VPN login page.** A replica of the corporate login portal, emailed to staff, that
  captures the password and the session token in real time.
- **Exploited VPN appliances.** Multiple major VPN products have had pre-authentication
  vulnerabilities that allowed attackers inside with no credentials at all. Unpatched appliances
  are mass-scanned for within days of disclosure.
- **MFA fatigue.** Where push-based MFA is enabled, an attacker who has the password repeatedly
  sends approval prompts until someone taps "approve" out of irritation.

## What you should do

1. Enforce **MFA on every remote access path** — VPN, remote desktop, webmail, admin portals. Not
   "encouraged": enforced, with no exception list.
2. Prefer **phishing-resistant factors**: passkeys, FIDO2 security keys, certificate-based
   authentication. Push notifications are better than nothing and worse than a hardware key.
3. If you must use push MFA, enable **number matching** so an accidental approval does not
   authenticate an attacker.
4. Patch the appliance like it is on fire. Subscribe to the vendor's security advisories and have
   a named person who reads them.
5. Restrict who can authenticate from where. Geography allow-listing and device posture checks
   cost little and remove most of the internet from your login page.
6. Limit what a VPN session can reach. Remote access should land in a segment, not on the domain
   controller's subnet.
7. Log and alert on failed authentication spikes and on successful logins from new countries.
   Those are the two signals that catch this in progress.

## How to check

Sign out, then try to log in with the password alone from a device that has never been used
before. If it works, MFA is not enforced on that path.

Then list every remote-access service the organisation exposes: VPN, RDP, Citrix, VDI, webmail,
the firewall's own admin page. Each one is a separate door and they are rarely all covered.

## If it's already happened

Assume the network is compromised, not just the account. Disable the account, terminate all
sessions, and force a credential reset — but treat that as containment, not as the fix.

Look for what the session did: new accounts created, group membership changes, scheduled tasks,
new VPN profiles, disabled logging. Then hunt for lateral movement rather than looking for
malware, because in this scenario there often is none.

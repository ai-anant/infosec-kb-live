---
title: "The office threat model"
env: "office"
summary: "Two kinds of attacker, two very different paths: the automated one that scans for an exposed door, and the human one that sends an email about an invoice."
red_blue:
  - attack: "Buy a foothold instead of earning one, from somebody selling access to an exposed service."
    defence: "A maintained inventory of what faces the internet, and alerting on anything new appearing there."
  - attack: "Authenticate with valid credentials rather than exploiting a bug."
    defence: "MFA, conditional access, and identity telemetry that notices a login behaving oddly."
  - attack: "Travel through a trusted vendor's access."
    defence: "Vendor access scoped, named, logged, and reviewed on a schedule."
---

## What's in here

1. **The money.** Payroll, supplier payments, the bank portal, the finance mailbox. Anything that
   can be redirected to another account.
2. **The identity directory.** Active Directory, the identity provider, the single sign-on tenant.
   Whoever controls it can become anyone.
3. **Customer and client data.** Regulated, reputationally expensive, and the thing ransomware
   groups threaten to publish.
4. **The management planes.** Hypervisor, out-of-band controllers, build servers, backup
   appliances. Power over everything, and often the least watched.
5. **Physical access.** Badges, keys, network ports, an unattended laptop.
6. **Staff attention.** The scarcest resource in the building, and the one most attacks are
   actually aimed at.

## Who comes looking

<ul class="actors">
  <li class="actor"><span class="n">01</span><div><h3>The initial-access broker</h3><p>Scans the internet for exposed services, breaks in, and sells the foothold to whoever pays. The organisation is not chosen for any reason other than being findable.</p></div></li>
  <li class="actor"><span class="n">02</span><div><h3>The ransomware affiliate</h3><p>Buys that foothold, moves laterally for a few days, steals data, then encrypts. Runs a business with staff, targets and customer support.</p></div></li>
  <li class="actor"><span class="n">03</span><div><h3>The business email compromise operator</h3><p>No malware. A convincing email, a supplier relationship, a change of bank details, a Friday afternoon. Often the largest single loss an organisation suffers.</p></div></li>
  <li class="actor"><span class="n">04</span><div><h3>The insider</h3><p>A leaver taking the customer list, or someone who clicked because they were tired. The second is far more common and far more useful to an attacker.</p></div></li>
  <li class="actor"><span class="n">05</span><div><h3>The compromised vendor</h3><p>An MSP, a contractor, a SaaS integration with remote access that was granted legitimately. Trust, used as a weapon.</p></div></li>
  <li class="actor"><span class="n">06</span><div><h3>The person who walks in</h3><p>Tailgates through the door, clones a badge, or simply sits at an empty desk with an unlocked laptop. Low skill, high yield.</p></div></li>
</ul>

## How they get in

- **An exposed remote access service.** VPN, RDP, a firewall's admin page, a hypervisor console.
  These are found by scanning and entered with a password, a bug, or both.
- **A message that a person acts on.** Invoice fraud, a shared document link, a QR code, a fake
  login page. No exploit required.
- **A vendor's access.** Trusted remote access that is compromised upstream rather than here.
- **A physical entry.** Badge clone, tailgate, or an escort who did not check.
- **The building's other systems.** CCTV, HVAC, badge controllers — internet-connected, unowned,
  and unpatched.

## What it looks like when it goes wrong

<div class="scenario">
<h3>Forty-eight hours from a login page</h3>
<p>A VPN portal without a second factor is hit with a credential list. One account matches. The
attacker enumerates the directory overnight, finds a service account with excessive rights, and
by Thursday evening holds domain administrator. Nothing was exploited. Every step used a password
someone had legitimately set.</p>
</div>

<div class="scenario">
<h3>The invoice that changed its bank details</h3>
<p>A supplier's mailbox is compromised. A reply arrives in an existing thread, from the correct
address, with a new bank account for the next invoice. Finance checks it against the invoice PDF,
not against the phone number they have called for years, and pays. The money leaves within the
hour.</p>
</div>

<div class="scenario">
<h3>The printer that had an account</h3>
<p>An unpatched multifunction printer has its default admin login and a domain service account in
its address book. An attacker on the internal network logs in, reads the credentials, and uses them
against the file server. The printer was never on anyone's asset list as a security-relevant
device.</p>
</div>

## What this model implies

Three things carry most of the weight: a second factor on every door into the network, keeping the
internet-facing inventory small and current, and a finance process that verifies bank changes by
phone call rather than by email. Everything else is worth doing, and those three are worth doing
first.

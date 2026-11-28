---
title: "Endpoint management: MDM and EDR"
layout: "service"
category: "operations"
hosted: "cloud"
weight: 80
summary: "The system that decides what every laptop and phone is allowed to be. It is also the most privileged software in the estate — capable of wiping, isolating and watching every device."
issues: ["office/issues/unlocked-screens"]
tags: ["mdm", "intune", "edr", "compliance", "exclusions"]
red_blue:
  - attack: "Stop the endpoint agent, using the local administrator rights that were granted for convenience."
    defence: "Tamper protection on, local admin removed, and any device without an agent treated as unmanaged."
  - attack: "Hide inside an EDR exclusion path that was added to fix an application in 2021."
    defence: "Short, dated exclusion list reviewed quarterly, with alerting on new entries."
  - attack: "Bring an unmanaged device onto the network and rely on it being trusted by association."
    defence: "Compliance-gated access: no enrolment, no mail, no files, no VPN."
---

## How it works

**MDM** (Intune, Jamf, Workspace ONE) enrols a device, pushes configuration profiles, and reports
compliance — encryption on, screen lock set, OS version current. That compliance state then feeds
**Conditional Access**, which is the part that matters: a non-compliant device is refused access to
mail and files, regardless of who is holding it.

**EDR** is different: an agent with kernel-level visibility that records process behaviour and can
respond — isolate the host, kill a process, quarantine a file. It is the thing that catches attacks
that look like normal administration, because it watches what code does rather than what files look
like.

Both are, by design, extremely privileged. The EDR agent can read memory, intercept system calls and
run code with high rights. The MDM can wipe a device remotely. Whoever administers either can do
those things too.

## What's inside

- Enrolment rules and device ownership records: corporate, personal, shared
- Compliance policies, and the exclusions that quietly accumulate around them
- Deployment rings, which decide how long a critical patch waits
- EDR exclusions — paths and processes deliberately excluded from scanning
- The agent's own protection: tamper protection, and whether a local administrator can stop it
- The management console, holding the ability to isolate, wipe and push software everywhere

{{< env "Small office" >}}
### What goes wrong in a small office

- No MDM at all, so "is it encrypted?" is a question answered by asking people.
- Antivirus installed but not centrally managed, so a machine that stopped updating three months ago
  looks fine from the outside.
- The one IT person is the only person who can unlock the console, and there is no second account.
- Staff laptops that are actually personal machines, with no agent and no compliance check, joining
  the same network as everything else.
- The recovery key for disk encryption held by whoever set it up, and nobody knows who that was.

### The small-office specific failure

**The 90% that is managed.** The estate looks compliant because the report covers the devices someone
enrolled. The devices that matter are often the ones that predate the programme, or belong to the
director, or were bought on a card and never handed to IT.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **Exclusion sprawl.** An application did not work, so a folder was excluded from EDR scanning.
  Attackers know this and install into exactly those folders. Exclusions are a map of the estate's
  compromises.
- **Deployment rings that protect nothing.** A "pilot" ring of 5% means 95% of devices are exposed to
  a known-exploited vulnerability for a fortnight. That is a decision, and it should be an explicit one.
- **BYOD compliance that nobody enforces**, because requiring a passcode on personal phones caused
  complaints, so the policy was relaxed until it was decorative.
- **The console is the crown jewel.** An MDM administrator can push software to every device in the
  organisation. That account is tier zero and is rarely treated as such.
- **Legacy coexistence.** Two management systems during a migration, with devices falling between
  them and reporting to neither.

### The larger-organisation specific failure

**Tamper protection off.** Where an agent can be stopped by local administrator rights — common on
machines where users were granted admin "temporarily" — the first thing sophisticated malware does is
stop it. Coverage reports 99%; the one device that matters is unprotected.
{{< /env >}}

## What to check

- What percentage of devices are enrolled, and can you name the ones that are not?
- Are EDR exclusions documented, justified, and reviewed?
- Can a local administrator stop or uninstall the agent?
- Who administers the console, and is that access behind MFA and separate accounts?
- Does compliance actually block access, or does it only report?

## What to do

- Make compliance conditional: non-compliant means no mail, no files, no VPN.
- Keep the exclusion list short, dated, and reviewed quarterly — and alert on new ones.
- Turn on tamper protection, and treat any device where it is off as unmanaged.
- Protect the console like a domain controller: MFA, separate admin accounts, alerting on policy
  changes and on mass actions.
- Have a documented path for the devices you cannot manage, or accept that they are outside the
  control and treat them as such on the network.

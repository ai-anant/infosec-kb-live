---
title: "Servers and the management chip inside them"
layout: "device"
category: "network"
envs: ["office", "home"]
weight: 30
summary: "Every server has a second computer inside it that stays awake when the machine is off. It is the most powerful interface in the building and the least supervised."
issues: ["office/issues/exposed-admin-panels", "office/issues/vpn-without-mfa"]
tags: ["bmc", "ipmi", "hypervisor", "out-of-band", "vlan"]
red_blue:
  - attack: "Log into a management controller still on vendor default credentials from a public address."
    defence: "Management plane on its own VLAN, credentials vaulted, exposure re-checked monthly."
  - attack: "Use the legacy IPMI cipher that permits authentication bypass on a host nobody has updated."
    defence: "Legacy cipher suites disabled, firmware on a separate patch schedule from the OS."
  - attack: "Move from a normal desk to the hypervisor console because they share a VLAN."
    defence: "Tier-0 separation: hypervisor management reachable only from a designated admin network."
---

## How it works

A server is two machines in one chassis. There is the operating system you log into, and there is
a **baseboard management controller** — iLO, iDRAC, IPMI, or a vendor equivalent — with its own
processor, its own network interface and its own web console. The BMC exists so an administrator
can power-cycle a hung machine, watch the boot screen and reinstall an OS without being in the
room. It can read the screen and send keystrokes. It can mount an ISO as if it were a DVD.

That is equivalent to physical access. Whoever holds the BMC controls the hardware, and no amount
of operating-system hardening matters.

The same pattern repeats up the stack: a **hypervisor** (ESXi, Hyper-V, Proxmox) with a management
console, a **storage array** with a management UI, a **backup appliance** with a web interface, and
a **build server** that can deploy code and read every secret in the pipeline.

## What's inside

- A web console, often on 443 or 8443, with vendor default credentials
- IPMI on UDP 623, a protocol designed in 1998 with authentication that can be bypassed
- Firmware with its own release cycle, separate from the OS
- Remote media and console redirection — the feature that makes it powerful
- In virtualised estates: a management network that reaches every host at once
- In CI systems: credentials for production, sitting in environment variables

{{< env office >}}
### What goes wrong in an office

- A management interface given a public address "temporarily" for a vendor, and left there. These
  are indexed by search engines that anyone can query by product name.
- Vendor default credentials, because the installer set them and nobody re-set them.
- IPMI exposed with the old cipher suite that allows authentication bypass — a documented,
  still-common misconfiguration.
- Hypervisor management on the staff VLAN, so one compromised laptop reaches every host.
- Build servers with broad tokens, no MFA, and a web UI reachable from the same flat network.

### What people usually miss

**Patching the OS does not patch the BMC.** It is separate firmware, and it is frequently the
component with the oldest code in the building.

**The management network is a trust boundary.** If the BMC, the hypervisor, the storage array and
the backup appliance are all on one subnet with no authentication between them, then one foothold
is every foothold.
{{< /env >}}

{{< env home >}}
### What goes wrong at home

The same device, smaller. A homelab, a Proxmox box, a second-hand server from an auction site —
bought precisely because it has an iLO or iDRAC.

- The management port is on the home network with the factory password, because it was interesting
  to explore for a weekend.
- A hypervisor console is port-forwarded so it can be reached from work. This is the single most
  common way a home lab becomes someone else's compute.
- The machine runs services for other people — game servers, a media stack — with an exposed
  management plane behind them.
- It is the device holding the household's backups, and it is also the most complex thing on the
  network, which makes it the least understood.

### The home-specific failure

**The lab is more capable than the person maintaining it.** A hypervisor with a web console and a
default password, reachable from the internet, is a rented server that someone else pays the
electricity for.
{{< /env >}}

## What to check

- From outside the network, can anything on 443, 8443, 623 or 5900 answer?
- Search the public IP on a service that indexes exposed services, and read what comes back.
- Are BMC and hypervisor logins still on defaults? Has anyone logged in recently, and from where?
- Is the management plane on its own network, or flat with everything else?

## What to do

- Remove public exposure. Management belongs on a management VLAN behind the VPN.
- Change default credentials on every appliance, and put them in a secrets manager.
- Patch BMC and hypervisor firmware on a schedule of its own.
- Send appliance logs to a central place, so an unexpected login is visible.
- In a home lab: if it is reachable from the internet, assume it is already someone else's.

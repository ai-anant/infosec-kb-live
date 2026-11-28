---
title: "The laptop on the desk"
layout: "device"
category: "endpoint"
envs: ["home", "office"]
weight: 40
summary: "The browser is the real operating system now, and everything interesting that happens on a laptop happens inside it. Disk encryption and who has admin rights are the two decisions that matter."
issues: ["home/issues/work-laptop-on-home-network", "office/issues/unlocked-screens"]
tags: ["endpoint", "encryption", "browser", "usb", "admin-rights"]
red_blue:
  - attack: "Steal the browser session cookie so the second factor never appears."
    defence: "Short session lifetimes, device-bound tokens, and a password manager that re-authenticates."
  - attack: "Phish a local administrator and disable the security agent that would have caught the next stage."
    defence: "Standard account for daily work; elevation only when installing."
  - attack: "Take the machine and read the disk because it was never encrypted."
    defence: "Full-disk encryption with the recovery key stored somewhere that survives the laptop."
---

## How it works

A modern laptop is a browser with a filesystem attached. Mail, documents, chat, payroll and
banking all arrive as a web page running JavaScript, and the browser is the component with the
largest attack surface and the fastest update cycle. Everything else on the machine exists to
support it.

Two settings do most of the defensive work, and both are invisible in daily use:

- **Full-disk encryption.** Without it, the disk is readable by anyone who removes it or boots
  from a USB stick. With it, a stolen laptop is a hardware loss rather than a data breach. The
  recovery key matters as much as the encryption — losing it is losing the data.
- **Account privilege.** An account that can install software can also disable the security
  software, so daily use on an administrator account turns every successful phish into a full
  compromise.

## What's inside

- An OS with an update mechanism that users can pause, and do
- A browser with saved passwords, session cookies and a history of everything
- Local accounts, often shared, often with no password on wake
- A sync client for a personal or corporate cloud, mirroring files somewhere else
- USB ports, an SD slot, Bluetooth, a camera and a microphone
- Sleep, which keeps the session alive; lid close, which usually does not lock

{{< env home >}}
### What goes wrong at home

- No disk encryption, because "it's just a home laptop" — until it is stolen from a car.
- One account for the household, or a child using the parent's administrator login.
- Updates paused for months to avoid a restart, and a browser two major versions behind.
- Software from a search result rather than an official site, with an installer that also brought
  a browser toolbar, an ad injector, or worse.
- Documents synced to a personal cloud account with the password that was reused everywhere.
- The one work-issued laptop in the house sitting on the same network as everything else.

### What people usually miss

**The recovery key.** People enable encryption and never store the key, then lose a motherboard
and every photograph with it.

**Pirated or "cracked" software is the most common route to a ransomware infection in a home**, and
it usually arrives inside the thing that was supposed to disable the licence check.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The laptop is managed, so the decisions above are made centrally — and are only as good as the
  policy that set them. Local admin for everyone is still common because it is convenient.
- The endpoint agent (EDR, antivirus) is present on most machines and missing on a subset,
  usually the ones built by hand for a specific team.
- BYOD laptops join the network with no agent, no encryption requirement and no patching
  discipline, and are treated as trusted because they authenticated to Wi-Fi.
- The laptop is the target of choice for phishing because it is where the session cookies live —
  stealing a session token bypasses MFA entirely and leaves no password to reset.
- It travels: home, airport, hotel, conference. The office network is the safe place it spends the
  least time in.

### The office-specific failure

**The unlocked desk.** A logged-in session on an open-plan floor needs no password, no exploit and
no skill — just thirty seconds and a reason to be standing there. Everything the person can reach
is reachable, and the logs will show their account doing it.
{{< /env >}}

## What to check

- Is the disk encrypted, and is the recovery key stored somewhere recoverable?
- Does the daily account have administrator rights?
- How far behind are the OS and the browser?
- Are passwords saved in the browser, and is the browser profile protected by anything?

## What to do

- Turn on full-disk encryption and store the recovery key somewhere that survives the machine.
- Use a standard account for daily work, and elevate only when installing.
- Let updates install, and reboot when asked. Enable automatic updates everywhere.
- Use a password manager rather than browser-saved passwords, with a strong master password.
- Lock the screen automatically, and get into the habit of locking manually.
- In an office: enforce encryption and update policy centrally, and stop granting local admin by
  default.

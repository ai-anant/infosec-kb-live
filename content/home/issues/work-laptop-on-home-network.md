---
title: "The work laptop on the home network"
slug: "work-laptop-on-home-network"
env: "home"
room: "Study"
device: "Employer-issued laptop"
severity: "medium"
weight: 40
effort: "low"
summary: "One machine on the home network is managed by someone else, holds other people's data, and is the most attractive target in the house. It is also the one device the household cannot fix."
tags: ["work", "byod", "network-separation"]
references:
  - title: "NCSC: working from home securely"
    url: "https://www.ncsc.gov.uk/section/advice-guidance/all-topics/remote-working"
    kind: "guidance"
  - title: "CISA: Telework guidance"
    url: "https://www.cisa.gov/topics/risk-management/coronavirus/telework-guidance-and-resources"
    kind: "guidance"
red_blue:
  - attack: "Use a compromised smart plug as a position on the same subnet as the work laptop."
    defence: "Work devices on a segment that cannot talk to IoT devices at all."
  - attack: "Serve a poisoned DNS answer and capture the corporate credential as it is typed."
    defence: "Router hardened, corporate VPN with MFA, and DNS changes visible."
  - attack: "Print a work document to a home multifunction printer that retains jobs."
    defence: "Job retention set to hours, or work documents not printed at home."
---

## What this is

A laptop issued by an employer and used at the kitchen table. It sits on the same home Wi-Fi as
the camera, the console and the child's tablet, and it holds a VPN client with access to a
corporate network. The household owns none of the security decisions on it, and that is correct —
but it means the home network becomes part of an employer's attack surface, and the employer's
laptop becomes part of the home's.

## Why it matters here

The interesting direction of attack is both ways. A compromised smart device in the house can
reach the work laptop on a flat home network. A compromised work laptop — which is more likely,
because it is targeted by email campaigns aimed at the employer — sits inside the home network
where nothing is defended.

The other half is quieter: personal habits migrating onto the work machine. Printing a passport
scan to the shared printer, syncing a personal cloud folder, using the work laptop for personal
banking because it is the one that is on.

## How it actually gets abused

- **Lateral movement from consumer IoT.** A camera or router compromise gives an attacker a
  position on the same subnet as the work laptop, where internal services are reachable that are
  never exposed to the internet.
- **Credential capture on a shared network.** With a compromised router, DNS and traffic routing
  are attacker-controlled for every device in the house, including the one holding corporate
  credentials.
- **Personal use leaking into the corporate estate.** Personal accounts on a managed device
  create a path from consumer phishing into a corporate tenant, and the reverse.
- **Home printers.** A document sent to a home printer with default credentials and stored jobs
  is a document nobody accounted for.

## What you should do

1. Ask your employer what the policy is, and follow it — that overrides everything below.
2. Put work devices on a **separate network from smart devices**. Most routers offer a guest
   network; use it for cameras, TVs and consoles, and keep the work laptop on the main network.
   The isolation matters more than which side you choose.
3. Do not print work documents on a home printer with default settings. If you must, check whether
   the printer keeps copies — most multifunction devices do.
4. Keep personal accounts off the work machine: no personal email in the mail client, no personal
   password manager in the browser, no personal cloud sync folders.
5. Lock the screen when you leave it. The house has visitors and children.
6. Report anything odd to your employer's IT, early. A managed device is recoverable; a managed
   device nobody reported is not.
7. When the device is replaced or you leave, hand it back wiped — do not keep the old one "for
   the house".

## How to check

Look at which network the laptop is on and what else shares it. On most home routers the client
list groups by network; if the work laptop and the cameras are in the same list, they can talk to
each other.

Then check the printer's job history, if it has one.

## If it's already happened

Tell your employer immediately — this is the one case where the right move is not to fix it
yourself. Then change the home Wi-Fi password, and change any personal password that was typed on
that machine.

Keep the laptop powered on and connected if IT asks, so they can investigate. Uninstalling things
first destroys the evidence they need.

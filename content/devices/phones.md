---
title: "Phones and tablets"
layout: "device"
category: "endpoint"
envs: ["home", "office"]
weight: 50
summary: "The device with the most permissions, the most sensors, and the account that holds everything else. It is also the one people unlock fifty times a day without thinking."
issues: ["home/issues/voice-assistant-in-bedroom", "office/issues/vpn-without-mfa"]
tags: ["android", "ios", "mdm", "permissions", "mfa"]
tech: ["technologies/bluetooth"]
red_blue:
  - attack: "Send approval prompts until the person taps yes out of irritation."
    defence: "Number matching, or a hardware key for anything privileged."
  - attack: "Install an APK from outside the store and grant it message access."
    defence: "Store-only installation, and a permission review twice a year."
  - attack: "Port the number to a new SIM and receive the one-time codes."
    defence: "Non-SMS second factors, plus a SIM PIN and a carrier port-lock."
---

## How it works

A phone runs apps in sandboxes: each app has its own storage, and reaching anything outside it
requires a permission the user grants. That model is genuinely good, and it is defeated by the
habit of granting permissions to make a dialog go away.

Above the apps sits an account — Apple ID or Google account — which is the real identity. It holds
the backups, the device location, the app purchases, and in many households the payment method.
Losing that account is worse than losing the phone.

Corporate management (**MDM**) works by installing a profile that can enforce a passcode, require
encryption, push apps and in some configurations wipe the device. That last point is the tension
in every bring-your-own-device programme: the organisation needs the ability to remove its data,
and the employee does not want their personal photos in scope.

## What's inside

- A screen lock that is often four digits, and a face or fingerprint unlock that is good
- Notification previews on the lock screen, showing message contents to anyone nearby
- An app store account with a payment method and a backup of everything
- Bluetooth, Wi-Fi and location services, usually on, usually unrestricted
- For managed devices: a profile that can read device details and remove data
- For Android: a bootloader that can be unlocked, and APK files that can be installed from
  anywhere if "unknown sources" is allowed

{{< env home >}}
### What goes wrong at home

- A four-digit PIN, or no PIN because a fingerprint "is enough".
- Apps from outside the store — a modded version of something, a "premium unlocked" APK — running
  with full access to messages and banking apps.
- Permissions granted wholesale: a torch app with contacts and location access.
- A child using a parent's phone, or a parent's account signed into a child's tablet, so parental
  controls apply to the wrong person and purchases go to the wrong card.
- Backups to a cloud account with a reused password and no second factor.
- The phone number itself as a security factor, when the SIM can be swapped by anyone convincing
  enough on the phone to a mobile operator.

### What people usually miss

**The lock screen preview.** Messages, one-time codes and email subject lines, visible to whoever
is holding the phone, with no unlock required.

**"Sign in with Google" is an account grant, not a login.** Every app you used it for keeps access
until you go and revoke it.
{{< /env >}}

{{< env office >}}
### What is different in an office

- The phone is the second factor for everything: VPN, email, the finance system. Compromise it and
  every MFA prompt the organisation relies on is answered by the attacker.
- Push-based MFA is the weak point — an attacker with the password sends prompts until someone
  taps approve. Number matching and hardware keys exist because of this.
- BYOD means corporate mail, calendar and files live in the same device as personal apps of unknown
  provenance, and the organisation has limited visibility into either.
- MDM is often deployed badly: too much access requested, so staff refuse to enrol, so the policy
  covers the people who did not need convincing.
- The device leaves the building every evening, and is used at conferences, in cafés and on hotel
  Wi-Fi where the corporate VPN client is the only thing protecting the session.

### The office-specific failure

**The phone is the recovery path.** Password resets, MFA enrolment and account recovery all end at
this device. An attacker who takes the phone — or the number — has a route into every account the
person owns, and no amount of laptop hardening helps.
{{< /env >}}

## What to check

- Is the screen lock six digits or better, with an auto-lock of a minute or less?
- Are lock-screen notification previews showing message content?
- How many apps have access to location, contacts, microphone and photos — and does each one need it?
- Which apps have been signed into with the main account, and can you revoke them?
- Is there a SIM PIN or a carrier lock on number porting?

## What to do

- Six-digit PIN or better, and treat the phone as a key to everything else you own.
- Turn off lock-screen message previews, or set them to "when unlocked".
- Install from official stores only, and audit permissions twice a year.
- Protect the account with a second factor that is not SMS where the service allows it.
- In an office: use number matching on push MFA, move privileged accounts to hardware keys, and
  keep MDM enrolment limited enough that staff will actually accept it.

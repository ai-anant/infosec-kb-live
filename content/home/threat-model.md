---
title: "The home threat model"
env: "home"
summary: "Who would attack a house, what they want, and the four paths that actually work. Shallow on purpose — it exists to explain the issues, not to be a report."
red_blue:
  - attack: "Attack the one account that can reset every other account."
    defence: "MFA on the primary email, and a breach check that tells you when a password is already public."
  - attack: "Consume the devices that answer the internet."
    defence: "Remove the exposure first: no port forwards to cameras or drives, and a periodic scan of your own public address."
  - attack: "Use radio proximity rather than the network."
    defence: "WPA3 or a long passphrase, rotated; a changed mesh key; Bluetooth off when unused."
---

## What's in here

Ranked by what an attacker actually wants, which is not the same as what cost the most money.

1. **The primary email account.** It is the reset button for everything else: banking, shopping,
   cloud photos, work accounts. One email account is worth more than any device in the house.
2. **Payment cards and bank access.** Directly monetisable, and reachable through the email
   account or through a single phishing message.
3. **Photos and personal documents.** Irreplaceable, and a lever for extortion when combined with
   anything embarrassing or intimate.
4. **The router.** Not valuable in itself — valuable as a position. Everything above passes
   through it.
5. **Compute and bandwidth.** A camera or a router is a useful soldier in someone's botnet.
6. **Physical access and presence signals.** When the house is empty, who lives there, when they
   sleep.

## Who comes looking

<ul class="actors">
  <li class="actor"><span class="n">01</span><div><h3>The automated scanner</h3><p>Not a person. Software sweeping whole IP ranges for services with known bugs or default passwords. It does not know your house exists until something answers. Responsible for the majority of home incidents by volume.</p></div></li>
  <li class="actor"><span class="n">02</span><div><h3>The botnet herder</h3><p>Runs the scanner, collects the devices, rents out the resulting network of cameras and routers as attack infrastructure. Motivation is entirely financial and entirely indifferent to who you are.</p></div></li>
  <li class="actor"><span class="n">03</span><div><h3>The fraud operator</h3><p>Sends the parcel message, the bank message, the "your line will be disconnected" call. Cheap, high volume, works on a small percentage. Wants card details and account access.</p></div></li>
  <li class="actor"><span class="n">04</span><div><h3>The ransomware crew</h3><p>Usually arrives via a pirated download, a fake installer, or an exposed network drive. Wants to encrypt what cannot be regenerated and get paid. Home targets are small but numerous.</p></div></li>
  <li class="actor"><span class="n">05</span><div><h3>Someone with physical access</h3><p>A visitor, a contractor, a landlord, a partner, a family member. Under-represented in mainstream advice and over-represented in what actually happens: stalkerware, account takeover, a camera pointed at the wrong thing.</p></div></li>
  <li class="actor"><span class="n">06</span><div><h3>The opportunistic thief</h3><p>Parcel on the step, laptop through a window, phone on a café table. No technical skill, no interest in the network, and still the most likely physical loss in the household.</p></div></li>
</ul>

## How they get in

The number of ways in is small, which is the encouraging part.

- **A device answering the internet.** Camera, router, network drive. Found by scanning, entered
  with a default password or a known bug.
- **A message.** Email, SMS, a phone call, a QR code. The most-used entry point by a wide margin,
  and the one that bypasses every technical control.
- **A shared password.** One breach at a shop becomes access to the email account, which becomes
  access to everything.
- **A flat home network.** One compromised smart device reaching everything else, including the
  work laptop.
- **The front door.** Bins, post, parcels, an open window, a spare key everyone knows about.

## What it looks like when it goes wrong

<div class="scenario">
<h3>The camera that answered</h3>
<p>A doorbell camera has been running on the password from the box for three years. It appears in
a scan, is added to a botnet, and starts sending junk traffic to a gambling site under DDoS
protection. The household notices nothing except a slow connection. The video feed was available
the whole time.</p>
</div>

<div class="scenario">
<h3>The email that was the master key</h3>
<p>A password reused across a decade of shops is exposed in a breach nobody remembers. It is tried
against the email account and works. From there: password reset on the bank, on the cloud photo
account, on the shopping account with the saved card. The household's first signal is a declined
payment.</p>
</div>

<div class="scenario">
<h3>The parcel that was never coming</h3>
<p>A text message says a delivery failed and asks for a small redelivery fee. The card details are
entered on a page that looks exactly right. The card is used for a series of small subscriptions
before anyone looks at the statement closely enough to notice.</p>
</div>

## What this model implies

Almost nothing here requires you to be interesting. The controls that matter are boring and
cheap: change the defaults, turn off what you do not use, stop reusing the password on the account
that can reset everything else, and keep one copy of your photos somewhere that is not plugged in.

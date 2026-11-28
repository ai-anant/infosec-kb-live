# 03 — Environment inventory

The raw material. Everything on the site — the scene, the hotspots, the threat model, the
issues — is derived from these lists. Nothing here is on the site verbatim; this is the
"what would a photograph of a normal place actually contain" pass.

Deliberately includes boring, unglamorous items. The printer and the sticky note matter more
in practice than the exotic IoT gadget, and their absence is what makes most awareness material
feel like it wasn't written by someone who has been in a real office.

---

## Home

### Network
- ISP router / gateway, often the only Wi-Fi source, admin panel never opened
- Wi-Fi: single network, WPA2 PSK shared by everyone including guests, no guest SSID
- Extenders / mesh nodes, sometimes left with default setup open
- WPS button on the router, still enabled
- UPnP on by default
- A NAS or Raspberry Pi someone set up and forgot

### Living room
- Smart TV (mic, always-listening features, sideloaded apps, ad ID)
- Streaming stick / console (payment method stored, shared account logins)
- Voice assistant (records, account linkage, third-party skills with broad permissions)
- Smart bulbs / plugs / hub — cloud-dependent, often Zigbee/Z-Wave with a bridge
- Router sitting in plain sight, possibly with the WPS button reachable from outside a window

### Front door / outside
- Video doorbell and cameras — cloud-stored footage, shared family access, default password
- Smart lock or keypad deadbolt
- Package deliveries left on the step
- Visible NVR or camera cabling

### Home office corner
- Work laptop on the same home network as everything else
- VPN client that "sometimes connects"
- Personal and work password reuse
- Printed documents, sticky note with a password on the monitor
- Personal cloud drive syncing work files

### Bedrooms / kids' rooms
- Children's tablets and consoles with no parental controls
- Phones with no screen lock, or a 4-digit PIN
- Smart speaker in a bedroom
- School-issued laptop and its accounts
- Wearables / health trackers syncing to a cloud account

### Paper and physical
- Bills and bank statements in the recycling
- Post with account numbers left in a hallway
- Spare key location known to more people than expected
- Router/ISP credentials on a card in a drawer

### Cloud and accounts
- Primary email account as the crown jewel — usually one address, no MFA
- Photo backup, family sharing group, shared streaming accounts
- Password reused across shops, email, and banking
- Old accounts on services that no longer exist

### Home threat actors
1. **Opportunistic Wi-Fi neighbour / wardriver** — weak PSK, WPS, wide-open guest net. Motive: free internet, curiosity, sometimes worse.
2. **Botnet herder** — automated scanning for exposed cameras, routers, NAS. No human target selection at all.
3. **Phisher / smisher** — fake ISP "your line will be disconnected", fake parcel, fake bank. Cheap, works.
4. **Ransomware crew** — usually arrives via a family PC, a pirated download, or an exposed NAS.
5. **Stalkerware / domestic abuse** — physical access, account takeover, location tracking. Under-served by mainstream advice and should not be.
6. **Physical thief** — packages, laptops through a window, a phone at a cafe.

### Home kill chains worth telling
- Default camera password → botnet → camera used as attack traffic source, and household watched
- Reused password → one breached shop → email takeover → password resets everywhere → bank
- Fake "delivery failed" SMS → card details → recurring charges
- Guest Wi-Fi shared with a visitor's infected laptop → flat network → NAS ransomwared

---

## Office

### Network edge
- Firewall / UTM nobody has logged into since install
- VPN concentrator, often with an old client and no MFA
- Exposed RDP / SSH / web admin on a public IP, found by Shodan in minutes
- Shadow IT: a team's own cloud app, a marketing site on a shared host
- Guest Wi-Fi with the PSK written on a whiteboard in reception

### Endpoints
- Unmanaged BYOD laptops and phones on the corporate network
- Missing EDR on a subset of machines — usually the ones that matter
- Local admin rights for everyone because "it's easier"
- Personal Dropbox / WeTransfer used because the sanctioned tool is slow

### Servers and management planes
- Unpatched internal app servers
- Default credentials on iLO / iDRAC / ESXi / Jenkins / Tomcat manager
- Backup NAS reachable from the same network as the thing it's backing up
- Staging environments with production data and no auth

### Identity
- Active Directory: password spraying, no MFA on VPN or OWA, stale accounts from leavers
- Service accounts with domain admin and a password from 2016
- Shared mailboxes with no owner
- A password spreadsheet on a network share, sometimes "encrypted" with a weak password

### Meeting rooms
- Conference room system / room booking panel with a browser and a default password
- Smart TV or assistant in the boardroom, signed into someone's personal account
- Whiteboard left with architecture or credentials on it
- Printed decks in the recycling; visitor badges on a table

### Printers and MFPs
- Default admin panel on the LAN
- Stored scan-to-email and print jobs on an internal disk
- LDAP bind credentials sitting in the address book
- Scan-to-SMB into a share everyone can read

### Phones and physical security
- VoIP handsets with default web UI credentials, on the data VLAN
- Badge readers on 125 kHz HID — clonable with a €30 tool
- Tailgating at the door held open by a smoker
- Unlocked screens while people get coffee
- Visitor log with names and companies in plain view

### Building systems
- CCTV / NVR with a web UI on the corporate LAN
- HVAC / building management system, sometimes with a vendor remote-access path
- Badge access control server, unpatched
- A smart TV in reception on the guest network, signed into the corporate YouTube account

### Development
- Secrets in git history, in a public repo or a private one with too many forks
- CI/CD tokens with broad scope, never rotated
- A Postman collection with production keys on a shared drive
- An accidentally public S3 / Azure blob holding customer uploads

### People-facing
- Finance: BEC, invoice redirection, "the CEO needs this urgently" on a Friday afternoon
- HR: payroll diversion, shared drive with salary data
- Helpdesk: password reset social engineering, MFA fatigue push bombing
- Everyone: QR codes in emails, macro documents, "shared document" links to a fake login page

### Office threat actors
1. **Initial-access broker / ransomware affiliate** — scans the internet for exposed services, buys access, sells or deploys.
2. **Business email compromise operator** — no malware, just a convincing email and a payment instruction.
3. **Insider** — leaver taking the customer list, or someone clicking out of fatigue.
4. **Malicious or compromised vendor / MSP** — remote access that was granted legitimately.
5. **Physical intruder** — tailgating, badge cloning, a stolen laptop from an unlocked desk.
6. **Opportunistic employee** — shadow IT, personal cloud, unapproved AI tools pasting client data.

### Office kill chains worth telling
- Exposed VPN without MFA → credential stuffing → VPN access → domain admin in 48 hours
- BEC on a Friday afternoon → invoice paid to a new account → recovered only by luck
- Unpatched MFP + LDAP bind account → domain enumeration → password spray → access
- Badge clone from a photo on LinkedIn (badge visible) → physical entry → unlocked desk
- Vendor's helpdesk gets socially engineered → MFA reset → attacker inside the tenant

---

## Cross-cutting (both environments)

Not environment-specific, so they belong in a shared component rather than being written twice:

- **Password reuse and the email account as the master key**
- **MFA: which factors are actually phishing-resistant**
- **Updates — why "later" is the whole problem**
- **Backups — the 3-2-1 idea and the one restore test that matters**
- **Phishing recognition — the three signals that survive every redesign**
- **Recovery planning — what to do in the first hour**

Shared issues get a `environments: [home, office]` front matter value and are listed at the
bottom of both hubs rather than duplicated as content.

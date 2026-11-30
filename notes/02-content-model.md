# 02 — Content model

## URL scheme

```
/                          landing: two doors (Home, Office)
/home/                     environment hub: the picture + summary + entry points
/home/threat-model/        assets, actors, attack paths, impact
/home/issues/              index of issues (filterable by severity / effort / room)
/home/issues/<slug>/       one issue
/home/tips/                actionable checklist (printable)
/office/  ...              same four-beat structure
/library/                  papers & talks (curated + ours)
/library/<slug>/           one entry
/about/                    who this is for, how to use it, licence, contact
```

Deep links are the reason for per-issue pages. Every issue must be sendable as a single URL —
"read this one thing" is how awareness actually spreads.

## Environment hub page (the picture page)

Ordered blocks, top to bottom:

1. **Scene** — full-width SVG illustration. Hotspots over each device/object, keyboard-focusable,
   each linking to its issue. A legend underneath for anyone who can't use the hotspots.
2. **One-paragraph reality check** — "this is a normal home, most of these devices are fine,
   three or four of them usually aren't."
3. **At a glance** — counts: N issues, of which M are high severity and fixable in under 10 minutes.
4. **Threat model in one screen** — the short version; full detail one click away.
5. **The five that matter** — editorially chosen top issues, not automatically sorted by severity.

## Issue page

Front matter:

```yaml
---
title: "Smart cameras with default passwords"
slug: smart-camera-default-password
environment: home          # home | office
room: "Front door"         # where it sits in the scene; drives the hotspot grouping
device: "Video doorbell"
severity: high             # high | medium | low
effort: low                # low | medium | high  (how hard to fix)
actors: [opportunistic-scanner, botnet-herder]
summary: "One sentence a non-technical person understands."
hotspot: { x: 62, y: 41 }  # % position on the scene, if the scene uses coordinates
tags: [iot, default-creds, cloud]
references:
  - title: "..."
    url: "..."
    kind: paper | talk | advisory | news
---
```

Body sections, always the same six, always in this order:

1. **What this is** — plain description of the thing being discussed.
2. **Why it matters here** — specific to this environment, not generic.
3. **How it actually gets abused** — concrete incidents, not hypotheticals. Cite them.
4. **What you should do** — numbered, imperative, ordered by cost. Starts with the free fix.
5. **How to check** — how the reader confirms whether they're affected.
6. **If it's already happened** — the containment steps. Most awareness content skips this and
   it's the part people need at 11pm.

## Tip page

A checklist grouped by effort: **Under 5 minutes** / **An afternoon** / **Worth paying someone
for**. Every item links back to its issue. Print stylesheet. This is the handout.

## Threat model page

Fixed four-part template so Home and Office are directly comparable:

- **What's in here** — assets, ranked by what an attacker actually wants (money, accounts,
  data, compute), not by what's expensive.
- **Who comes looking** — 4–6 actor profiles with motivation and capability. Home and office
  share some (ransomware crews) and differ sharply on others (wardriver vs. insider).
- **How they get in** — entry points mapped to the scene.
- **What it looks like when it goes wrong** — 2–3 short narratives, each 60 words, concrete.

## Device pages (`/devices/`)

Added after the first pass, because the environment pages answered "what is in this room" but not
"how does this thing work, and why is it a different problem here than there".

A device page has one job: explain the mechanism, then split by environment. Front matter:

```yaml
---
title: "Always-listening assistants: Alexa, Google, Siri"
layout: "device"          # required, or the page gets the generic single template
category: "voice"         # grouping; drives "same category" in the sidebar
envs: ["home", "office"]  # which environments list it; "same device, different problem"
weight: 60
summary: "One sentence."
issues: ["home/issues/voice-assistant-in-bedroom"]   # back-links, resolved with site.GetPage
---
```

The body uses a fixed sequence of H2s — **How it works**, **What's inside**, **What to check**,
**What to do** — with the environment split in between, rendered by the `env` shortcode:

```markdown
{{< env home >}}
### What goes wrong at home
- ...
### What people usually miss
- ...
{{< /env >}}

{{< env office >}}
### What is different in an office
- ...
### The office-specific failure
- ...
{{< /env >}}
```

That shortcode is the whole design idea. The same device appears twice on one page, with a green
rule for home and a blue one for office, so the reader can see the difference rather than be told
about it.

**Ordering and integration.** `weight` orders the index. Every device that declares an environment
is listed on that environment's hub under "The devices in here", and every issue page looks up the
devices that reference it, giving a two-way link between the room view, the device view and the
issue.

**Adding a device** is one file plus one line in `content/devices/_index.md` if the count changes.
The count in the lede is written by hand — check it.

## System pages (`/services/`)

The third content type, added because the office is not only a floor. Devices answer "what is in the
room"; systems answer "what is the company actually running on, and who holds the keys".

These are office-only, so the environment split does not apply. The split that matters for software
is **scale**, because the failure modes genuinely differ: in a small office one person is the whole
IT department, and in a large one the problem is process nobody can see the edges of.

```markdown
{{< env "Small office" >}}
### What goes wrong when one person is the IT department
- ...
### The small-office specific failure
- ...
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale
- ...
### The larger-organisation specific failure
- ...
{{< /env >}}
```

The `env` shortcode slugifies its argument, so any label works and gets its own accent colour. Known
keys (`home`, `office`) get nicer display text; anything else is used verbatim. Colours live in
`main.css` under `.env-block-<slug>`.

Two diagrams sit on the office hub, deliberately: the floor plan (physical) and the systems map
(everything hangs off identity). Both are full-width figures with a `.scene-inner` wrapper, which is
what lets them pan on a phone instead of shrinking to unreadable text.

**Front matter:**

```yaml
---
title: "Active Directory and Entra ID"
layout: "service"
category: "identity"     # identity | email | files | collaboration | operations
hosted: "hybrid"         # cloud | on-prem | hybrid — shown as a chip
weight: 10
summary: "One sentence."
issues: ["office/issues/vpn-without-mfa"]
---
```

## Scene tiers

The scene has two layers, because a seventh dot on the home drawing would have made the first tier
unreadable on a phone.

- **Tier 1 — the issues.** Numbered dots, always visible, one per problem page. This is the reading
  order and the printable index.
- **Tier 2 — the devices.** A room button zooms the drawing into that room and reveals the devices
  inside it, labelled, each linking to its `/devices/` page. Tier 2 is where a device that is
  *not a problem on its own* still gets a mention — the games console, the tablet, the printer.

Both layers are front matter on the environment page:

```yaml
zoom_reset: "Whole house"      # label for the reset button
rooms:
  - name: "Living room"
    box: [80, 280, 200, 330]   # [x, y, w, h] in the 1200x700 drawing
    note: "the screen everyone shares"
    items:
      - label: "Smart TV"
        url: "devices/smart-tv/"   # relative to site root, either devices/ or an issue path
        x: 12.6                     # percent of the whole canvas
        y: 46.4
```

`box` decides the zoom: the scale is `min(viewBoxWidth / box.w, viewBoxHeight / box.h)`, capped at
3.2. Percent coordinates for items mean they ride the same transform as the drawing, so they land on
the right object at any screen size.

**Implementation, and why it is written this way.** `static/js/scene-zoom.js` sets a
`translate(...) scale(...)` on `.scene-inner` with `transform-origin: 0 0`, then counter-scales every
dot by `1/s` so the tap targets stay 30px instead of growing with the zoom. Tier-1 dots fade out;
tier-2 dots for the active room un-hide.

Three details that were learned by breaking them:

1. **Detail dots need their own `left`/`top`.** Forgetting them makes the anchors stack in the corner
   of the canvas — they are absolutely positioned, and "absolute with no offsets" means "wherever the
   flow put it". Checked by comparing each dot's centre against the scene rectangle, not by eye.
2. **Do not reuse `data-room` for both the buttons and the dots.** The selector becomes ambiguous and
   any script (including a test) clicking `[data-room][0]` gets a device link instead of a room.
   Buttons use `data-room`, dots use `data-room-idx`.
3. **Progressive enhancement is the default.** Tier-2 anchors carry the `hidden` attribute in the
   HTML and `[hidden]{display:none!important}` in CSS, so with JS off the first tier works exactly as
   before and nothing appears stuck.

Escape resets the view, as does the reset button, and resizing recalculates the transform.

## Three levels of depth

The office now has three pictures, each answering the question the previous one raises.

| Level | Picture | Question it answers | Where |
|-------|---------|--------------------|-------|
| 1 | Floor plan | What is in the building? | `/office/` |
| 2 | Room zoom | What is in this part of it? | `/office/` (zoom bar) |
| 3 | Rack elevation | What is in the box, and what can someone standing in front of it reach? | `/office/the-edge/` |

Level 3 gets its own page rather than another figure on the hub, for a reason worth recording: a rack
elevation is read top-to-bottom in rack units, which is a different reading direction from a floor
plan. Squeezing it onto the environment page would have made both worse.

The rack page is data-driven from `units:` — label, note, optional `url`, and a `y` percentage —
so adding a unit is one block of front matter. A unit without a `url` still appears in the list, it
just has no dot, which is how the patch panel and the UPS are handled.

**The trap here was arithmetic.** The dot percentages were first computed against assumed 50px row
spacing, which put every dot between rows. The check that catches it is comparing each dot's centre
against the rectangle it is supposed to be inside, and its nearest label:

```js
const units = [...svg.querySelectorAll('rect')].filter(r => r.getAttribute('x') === '406');
// for each dot: is its centre inside a unit rect, and is that the expected one?
```

After the fix every dot sits 1–2px from its label centre. Percentages are now derived from geometry
(`(102 + 50*i) / 700`), not typed by hand — worth remembering for any future diagram.

## Where the levels link

- `/office/` → level 3, via `scene_more` under the floor-plan caption
- level 3 → every device page, plus the issues in that room
- the rack page's sidebar states the ladder explicitly: floor → room → box

## Offence and defence, as data

Every content page carries an optional `red_blue` list. It is not prose — it is a list of pairs, and
the partial renders them as a two-column table with the attack on the left and the control on the
right.

```yaml
red_blue:
  - attack: "Spray one common password across every account in the directory."
    defence: "MFA on every interactive path, lockout tuned, and a banned-password list."
```

**Why pairs rather than two lists.** A separate "attacks" section and a separate "defences" section
can be read independently and still leave the reader unable to answer "so what stops that one?".
Pairing forces the content to be honest: if there is no defence, the row is visibly one-sided.

**Where it renders** — the same partial, `layouts/partials/red-blue.html`, is included by every
template that can carry pairs: `single.html` (issues, threat models), `device.html`, `service.html`,
`tech.html`, `tips.html`, `rack.html`, and `section.html` (the environment hubs). It is guarded by
`{{ with .Params.red_blue }}`, so pages without pairs simply do not render it.

**Coverage** — 63 of 82 content files. The ones without are section indexes, the library entries
(external documents, not our claims), the glossary, About, and Everything. That is deliberate.

## Technology pages (`/technologies/`)

A second axis, orthogonal to devices: the mechanism rather than the box. Eight pages — Wi-Fi,
Bluetooth/BLE, Zigbee/Thread/Matter, TLS, DNS, SMTP/email, SMB, USB — each following the same shape:

**How it works** (the mechanism in the order it happens: association, handshake, record, resolution)
→ **The layers you can attack** (the mechanism mapped to where it is weak) → **What to check** →
the shared red/blue pairs.

The rule that keeps them from duplicating the device pages: a device page says *turn off WPS*; a
technology page says *why the PIN is attackable*, which is what makes the control credible.

Devices and systems link sideways into these with a `tech:` front matter list, rendered in the
sidebar as "The mechanism". Sixteen pages currently do.

**The trap:** `site.GetPage "home"` resolves to the **site homepage**, not the `/home/` section —
the word is special. Use `site.GetPage "/home"`. That bug made the Everything index list the site
title as a section heading and link to `/` where it meant `/home/`.

## Black Hat briefings (`/talks/`)

52 briefings, 2016–2025, newest first, stored in `data/talks.yaml` and rendered by
`layouts/_default/talks.html`. Each entry carries a year, an edition, a one-line reason it belongs
here, one or two links to the pages on this site it informs, and an archive link to the recording.

**How the data was obtained matters, because it is not scrapeable on demand.** blackhat.com sits
behind a Cloudflare challenge that blocks `curl`, the headless browser, and most reader proxies. The
reliable route was the public conference mirror at `infocon.org/cons/Black Hat/...`, whose directory
listings give the full talk list per year as filenames. Those filenames become the titles, so
punctuation differs from the official form (a colon becomes a space). For 2024 the official schedule
page was reachable once, so those nine titles and their exact anchors were corrected against it.

**If you extend this:** expect the mirror route, not the vendor site. Store the archive URL in
`watch` and the official URL in `schedule` when you have one; the template prefers `schedule` for the
title link and always offers `watch`.

**Known gaps:** 2011–2015 listings on the mirror do not use `.mp4` and returned nothing to the
parser; Black Hat Europe is not yet covered; talks that match a topic but were not selected are
still in the mirror if you want more.

## The scene drawings are generated, not hand-edited

`tools/build_home_scene.py` and `tools/build_office_scene.py` write
`layouts/partials/scene-home.html` and `scene-office.html`, and print the `hotspots:` and `rooms:`
blocks that go with them.

**Why.** The first version of these drawings was hand-written SVG with hand-typed percentages, and the
two drifted apart every time anything moved — the rack dots ended up between rows, the TV dot ended up
three percent off the screen. Generating the coordinates from the same numbers that place the shapes
removes that class of bug entirely: `obj("router", 228, 404, 46, 20)` puts the router at that rectangle
*and* emits `x: 20.9, y: 59.1` for its hotspot.

**To change a scene:** edit the builder, run it, paste the printed YAML over the `hotspots:`/`rooms:`
blocks in `content/<env>/_index.md`, rebuild. Do not edit the partial by hand; it carries a comment
saying so.

**Style decisions worth keeping.**

- The home is a **cutaway elevation** (a doll's house): rooms side by side, furniture drawn from the
  front, a little depth from a darker offset face behind each piece (`box()`).
- The office is an **architectural plan**: poché walls, door swings, windows in the top wall, desks
  drawn from above, a north arrow and a "not to scale" note. Plans are read differently from
  elevations, and the two drawings should not look interchangeable.
- One palette across both: ink `#14161a`, paper `#f7f5ef`, wood `#c8a684`, sage `#93a49a`, rust
  `#b4451f`, green `#2f6f4e`.

**Verification that works without eyes.** Rasterise the inline SVG to a canvas, hide the hotspot layer,
and sample the pixel under each dot:

```js
const c = document.createElement('canvas'); c.width = 1200; c.height = 700;
g.drawImage(img, 0, 0, 1200, 700);
const d = g.getImageData(px-1, py-1, 3, 3).data;   // px,py from the hotspot's left/top percentages
```

A dot on the television samples near-black; a dot on the desk samples the wood colour; a dot floating
in the room samples the paper background. That check caught nothing this time and caught everything
last time, which is the point.

## The drawing is the navigation

There are no numbered dots on the scenes. The drawn object is the link.

**How it works.** The scene builders emit a hit layer as the last group in the SVG: one `<a class="hot">`
per object, containing a `<title>` (the accessible name and the native tooltip) and a transparent
`<rect class="halo">` sized to the object plus a 5px pad. The rect has `fill: transparent` so it is
hit-testable without being visible; CSS gives it a stroke and a 9% fill on hover, focus or `.lit`.

```svg
<a class="hot" href="/infosec-kb-live/home/issues/router-never-configured/"
   data-obj="router" data-issue="…" data-device="…" aria-label="The router nobody has logged into">
  <title>The router nobody has logged into</title>
  <rect class="halo" x="223" y="399" width="56" height="30" rx="7"/>
</a>
```

**Two targets per object, resolved by context.** `data-issue` and `data-device` are both on the
element. At rest the object links to its issue; zoomed into a room, `scene-zoom.js` swaps every
`href` to the device page and reveals a `.devlabel` pill beside each device. The caption says which
mode you are in, and Escape or the reset button swaps them back. Objects with no issue (the fridge,
the games console) carry an empty `data-issue` and link straight to the device page — **do not emit the
site root for a missing URL**, which is exactly the bug that sent the fridge to the homepage.

**Making the affordance visible without hovering — three cues.** A hover-only cue is invisible until you find it, so
every clickable object carries two resting cues:

- a **raised card** — a paper-coloured rounded rect, 10px larger than the object on every side, with
  a drop shadow, drawn in a layer inserted *behind* the furniture (`out.insert(FURN_AT, …)`)
- an **accent outline** — the halo at `stroke: accent 62%`, 2px, with a soft glow. This uses each
  environment's accent, so home outlines are green and office outlines are blue
- the outline carries on its own where a card is hidden behind furniture the object stands on

On hover, focus or legend highlight the halo goes to accent at 2px and the lift deepens to `.28`.

One caveat worth knowing: the shadow is drawn behind everything, so an object standing on a piece of
furniture casts its shadow onto that furniture and it can be hidden. The outline covers those cases.

**The legend is the index.** Numbers are gone; each row carries `data-target="<object id>"`, and
hovering either the row or the object lights the other (`.lit` on the object, `.lit` on the `<li>`).
That is the only JavaScript in the drawing, and it is an enhancement: with JS off, every object still
links to its issue and the legend still lists every one.

**The rack works the same way.** Each unit row is an absolutely positioned `.rack-hit` sized
`left:33.8%; top:(centre-3.14)%; width:32.4%; height:6.3%` — the drawn row, not a dot on top of it.
The unit name appears on hover.

**What this cost.** The builders had to know the link for every object, so `LINKS` in each script is
now the source of truth for ids, labels and destinations as well as geometry. Adding an object means
adding its rectangle, its drawing, and its `LINKS` entry.

## The fold rule for the landing page

The two doors are the product; they must be visible without scrolling. That is a testable claim, and
the site is built to pass it:

```js
const bottoms = [...document.querySelectorAll('.door')].map(d => d.getBoundingClientRect().bottom);
Math.max(...bottoms) <= window.innerHeight;   // must be true
```

The hero is `min-height: calc(100svh - 3.9rem)` with the doors inside it and the three-step strip
moved *below* the fold deliberately. Three breakpoints keep the promise:

- `max-height: 720px` — eyebrow hidden, h1 smaller, lede clamped to two lines, doors 8rem
- `max-width: 40rem` + `max-height: 720px` — doors 7.2rem, hero padding halved
- `max-height: 640px` — lede and door descriptions hidden, doors 6.6rem

Verified at 1440×900, 1366×768, 1280×720, 1280×650, 1024×768, 768×1024, 430×932, 390×844, 390×667,
360×640 and 360×600: doors end above the fold at every one.

## Cross-links

- environment hub → devices (filtered by `envs`)
- office hub → all systems, with the systems map
- system → the issues that reference it
- device → issues (`issues:` front matter)
- issue → device (reverse lookup on the same field), plus the generic "more in here" list
- library → the research behind specific claims, via `references:` on issue pages

Nothing links *to* the library from an issue yet. That is the next obvious improvement: an issue
about camera default passwords should link the Mirai paper directly.

## Library entry

```yaml
---
title: "..."
authors: [...]
kind: paper | talk | report | tool
audience: home | office | both
level: intro | intermediate | technical
url: "..."
why: "One or two sentences on why this is worth the reader's time."
---
```

The `why` field is mandatory. A library without annotations is a bookmarks folder.

## Navigator component

A reusable per-page strip: *Environment → Threat model → Issues → Tips*, with the current step
marked. Keeps the four-beat path visible no matter where someone lands from a search result.

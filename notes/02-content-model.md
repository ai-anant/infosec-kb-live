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

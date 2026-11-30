# infosec-kb-live

IT security awareness knowledge base — a static site about what actually turns up in real
environments, what it means, and what people should do about it.

**Live:** https://ai-anant.github.io/infosec-kb-live/

```
home  ──►  Home environment  ──►  cutaway drawing of a typical home
office ─►  Office environment ──►  floor plan of a typical office
                                     │
                                     ├─ threat model (assets, actors, paths, impact)
                                     ├─ issues (one page per problem, plain language)
                                     ├─ tips (tiered checklist, prints cleanly)
                                     └─ devices (how it works, then home vs office)

technology ─► 8 mechanism pages (how the radio, protocol or handshake actually works)

systems  ──►  8 system pages (AD/Entra, SSO/OAuth, email, SharePoint, chat,
              helpdesk, backup, endpoint management) — split by office scale

devices  ──►  27 device pages, each split by environment
              e.g. the same voice assistant is a bedroom decision and a
              boardroom transcription problem
```

Two doors on the landing page; everything else hangs off those two environments.

## Repo layout

| Path | What's in it |
|------|--------------|
|  Pages: environments, issues, threat models, checklists, library, about | Pages: environments, issues, threat models, checklists, library, about |
| `layouts/` | Templates, including the two hand-drawn SVG scenes |
| `static/css/main.css` | The whole stylesheet, no framework, no web fonts |
| `tools/` | Scene builders — they emit the SVG *and* the hotspot coordinates |
| `notes/` | Spec, decisions, content model, environment inventory, deploy notes |
| `hugo.toml` | Site config |

Build output goes to `public/` (gitignored) and is published to the `gh-pages` branch. See
[`notes/05-deploy.md`](notes/05-deploy.md).

## Status

- [x] Repo public, Pages live from `gh-pages`
- [x] Hugo site: landing fork, two environment hubs, issue pages, threat models, checklists, library
- [x] Scenes where the drawn object is the link: hover to light it, zoom a room to reach its devices
- [x] Original SVG scenes with two tiers: numbered issue hotspots, plus room zoom that
      reveals the devices inside each room (5 rooms at home, 4 in the office)
- [x] 27 device pages: how it works, what's inside, home concerns, office concerns, checks, actions
- [x] 8 technology pages: the mechanism underneath (Wi-Fi, Bluetooth, mesh, TLS, DNS, email, SMB, USB)
- [x] 52 Black Hat briefings, 2016–2025, each linked to the pages it informs
- [x] Offence/defence pairs on 63 pages — every issue, device, system, threat model, checklist and hub
- [x] Two-way links: environment → devices, devices → issues, issues → devices
- [x] 8 office system pages + a systems map showing everything hanging off identity
- [x] Three levels of depth: floor plan → room zoom → the rack elevation (`/office/the-edge/`)
- [x] Diagrams go full width and pan on phones rather than shrinking to unreadable
- [x] Verified: build clean, 0 broken internal links, 50 external links responding, no horizontal
      overflow at 390px or 1280px, hotspot click-through lands on the right issue
- [ ] More environments (school, clinic, small shop)
- [ ] Link issues to the library entry behind each claim
- [ ] Our own talks and papers in the library
- [ ] Optional: move to Actions builds once a token with `workflow` scope exists

## Reading order for notes

1. [`notes/00-brief.md`](notes/00-brief.md) — the brief, verbatim
2. [`notes/01-decisions.md`](notes/01-decisions.md) — what's settled, what's open
3. [`notes/02-content-model.md`](notes/02-content-model.md) — URL scheme, front matter, page templates
4. [`notes/03-environment-inventory.md`](notes/03-environment-inventory.md) — the raw material
5. [`notes/04-open-questions.md`](notes/04-open-questions.md) — remaining decisions
6. [`notes/05-deploy.md`](notes/05-deploy.md) — build, publish, and the traps

## Licence

Content and illustrations CC BY-SA 4.0. Code MIT.

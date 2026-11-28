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
                                     └─ papers & talks
```

Two doors on the landing page; everything else hangs off those two environments.

## Repo layout

| Path | What's in it |
|------|--------------|
| `content/` | Pages: environments, issues, threat models, checklists, library, about |
| `layouts/` | Templates, including the two hand-drawn SVG scenes |
| `static/css/main.css` | The whole stylesheet, no framework, no web fonts |
| `notes/` | Spec, decisions, content model, environment inventory, deploy notes |
| `hugo.toml` | Site config |

Build output goes to `public/` (gitignored) and is published to the `gh-pages` branch. See
[`notes/05-deploy.md`](notes/05-deploy.md).

## Status

- [x] Repo public, Pages live from `gh-pages`
- [x] Hugo site: landing fork, two environment hubs, issue pages, threat models, checklists, library
- [x] Original SVG scenes with numbered, linkable hotspots (6 per environment)
- [x] Verified: build clean, 0 broken internal links, 50 external links responding, no horizontal
      overflow at 390px or 1280px, hotspot click-through lands on the right issue
- [ ] More environments (school, clinic, small shop)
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

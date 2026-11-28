# infosec-kb-live

IT security awareness knowledge base — a static site about what actually turns up in real
environments, what it means, and what people should do about it.

Private repo: notes, specs, and source for the site. The published site is what this becomes.

## Shape of the thing

```
home  ──►  Home environment  ──►  picture of a typical home
office ─►  Office environment ──►  picture of a typical office
                                     │
                                     ├─ threat model (assets, actors, paths, impact)
                                     ├─ issues (one card per problem, plain language)
                                     ├─ tips (short, do-this-today actions)
                                     └─ papers & talks (curated + our own)
```

Two doors on the landing page. Everything else hangs off those two environments, so the same
reading pattern works whether someone lands from a training session, a talk, or a search engine.

## Repo layout

| Path | What's in it |
|------|--------------|
| `notes/` | Spec, decisions, content model, environment inventory, open questions. Start here. |
| `site/` | Hugo source (to be created) |
| `.github/workflows/` | Pages build + deploy (needs a token with `workflow` scope) |

## Status

- [x] Repo created (private)
- [x] `anantshri` invited as collaborator (write)
- [x] Notes: brief, decisions, content model, environment inventory
- [ ] Illustration system for the two environment scenes
- [ ] Hugo scaffold
- [ ] Content: home + office (threat model, issues, tips)
- [ ] Library: papers & talks
- [ ] Pages deployment

## Reading order for notes

1. [`notes/00-brief.md`](notes/00-brief.md) — what was asked for, in the words it was asked in
2. [`notes/01-decisions.md`](notes/01-decisions.md) — what's settled, what's still open
3. [`notes/02-content-model.md`](notes/02-content-model.md) — site structure, URL scheme, front matter
4. [`notes/03-environment-inventory.md`](notes/03-environment-inventory.md) — the actual stuff in each environment (this is what the art and the threat models are built from)
5. [`notes/04-open-questions.md`](notes/04-open-questions.md) — blockers and decisions needed

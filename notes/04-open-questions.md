# 04 — Open questions and blockers

## Blockers

**B1 — Pages on a private repo needs a paid account.**
GitHub Pages for a private repository requires GitHub Pro (or Team/Enterprise for orgs). If
`ai-anant` is on the free plan, options in preference order:
1. Publish from a **separate public repo** (`infosec-kb-live-site`) built from this one. Notes
   stay private, site is public. Cleanest separation, and it's where the Actions build naturally
   writes to anyway.
2. Make this repo public. Fine if the notes are publishable — they contain the working spec, not
   secrets — but it forecloses writing anything candid in `notes/`.
3. Upgrade to Pro.

**B2 — Token scope blocks the Actions workflow.**
The current `GITHUB_TOKEN` has `gist, project, read:org, repo` — no `workflow`. GitHub refuses
any push that adds or edits `.github/workflows/*.yml` with such a token. Options:
1. Regenerate the token with `workflow` added (then I push the build/deploy workflow as planned).
2. Skip Actions: build locally with Hugo, push `public/` to a `gh-pages` branch, set Pages source
   to that branch. Works today, no token change, but every content edit needs a local build.

Recommendation: option 1 if the token is easy to rotate; otherwise option 2 unblocks the site now.

## Decisions still needed

**Q1 — Generator.** Hugo is the default I'd go with (installed, single binary, trivial Actions
build). Confirm or redirect to Eleventy/Astro before I scaffold, because it determines the whole
directory layout and the content templates.

**Q2 — Name and domain.** `infosec-kb-live` is a repo name, not a site name. If there's a domain
or a working title, it should land before the first commit of `config.toml`, otherwise every
canonical URL and every QR code printed for a talk is wrong.

**Q3 — Languages.** English only at launch, or Hindi/Marathi from day one? Affects URL structure
(`/hi/home/...`) and roughly doubles content work.

**Q4 — How much of the issue content is ours to write?** The inventory is drafted; the issues
themselves need a voice decision — I can write them as drafts for review, or the site can ship
with structure and short stubs that get filled by a human who's done the training sessions.

**Q5 — Licence.** CC BY-SA 4.0 for content and MIT for code is the usual split for this kind of
site, and it lets other trainers reuse the material with attribution. Worth a deliberate yes.

## Known risks to the approach

- **The scene becomes the project.** An SVG with twenty labelled devices is a lot of drawing.
  Mitigation: launch with the six highest-value hotspots per environment, add the rest later;
  the scene is designed to accept new labels without redrawing.
- **Awareness content ages badly.** Version-stamped advisories and dated screenshots go stale.
  Mitigation: prefer advice that doesn't depend on a specific UI, and put a `reviewed:` date in
  front matter so stale pages are findable.
- **Wrong tone is fatal.** Anything that reads as scolding gets closed. The site should assume
  the reader is competent and busy, not careless.

# 01 — Decisions

Status legend: **settled** · **provisional** (defaulted, confirm) · **open**

## Settled

| # | Decision | Rationale |
|---|----------|-----------|
| D1 | Static site on GitHub Pages | Requirement. No server, no auth surface of its own. |
| D2 | Two environments only at launch: Home, Office | Brief. Two is enough to prove the pattern; adding environments later is cheap if the content model is right. |
| D3 | Landing page is a fork, not a content page | Brief: "home page gives you option to pick home or office". No hero essay that people skip — two doors. |
| D4 | Illustrations are original SVG scenes drawn for this site | Chosen over stock photography: editable, no licensing, style-consistent, scales to any screen, and hotspots/links can be embedded in the art itself. |
| D5 | Library carries both curated public material and our own papers/talks | Chosen over "fill later": gives the site credibility before we've published anything ourselves. |
| D6 | Repo `ai-anant/infosec-kb-live`, private, `anantshri` collaborator (write) | As instructed. |

## Provisional

| # | Decision | Why provisional |
|---|----------|-----------------|
| D7 | **Hugo** as the generator | Installable here, single binary, no Node toolchain to rot, fast enough that the Actions build is trivial. Eleventy was the other serious candidate (plain JS, easier to bend). Astro only pays off if we later want real interactivity. Not confirmed — see note below. |
| D8 | Content as Markdown with YAML front matter, issues as individual pages | Keeps authoring readable in the GitHub web editor, which matters if non-technical contributors add issues. |
| D9 | Severity shown as three bands (high / medium / low) plus an effort-to-fix band | Awareness content needs the "cheap wins" axis as much as the "scary" axis. People fix what feels doable. |

## Open

| # | Question | Impact |
|---|----------|--------|
| Q1 | Does `ai-anant` have GitHub Pro? Pages on a **private** repo requires Pro/Team. | If not: either the repo goes public (fine for a site we're publishing anyway — but the notes may not be), or the site source lives here and a public `-site` repo is the deploy target. |
| Q2 | Token scope: current token has `repo` but not `workflow`. | I cannot push `.github/workflows/*.yml` with it. Either regenerate the token with `workflow`, or deploy without Actions (build locally, push `gh-pages` branch, set Pages source to that branch). |
| Q3 | Diagrams: pure SVG art, or SVG with HTML-overlaid hotspots? | HTML overlay = accessible, responsive, easy to re-target; pure SVG = single asset, works in print. Leaning HTML overlay on top of an SVG scene. |
| Q4 | Does this site carry a name/brand beyond `infosec-kb-live`, and is there a domain? | Affects baseURL, logo, footer. |
| Q5 | Languages — English only at launch? | Hindi/Marathi editions would roughly double authoring effort; worth knowing before the URL and content model solidify. |

## Rejected

- **Jekyll** — GitHub builds it natively, which is genuinely convenient, but Ruby toolchain locally is worse than a Hugo binary and the theme ecosystem is dated.
- **Stock photography for environments** — a photo of someone else's living room doesn't teach anything; the value is in the labels, and labels on a photo look like a corporate safety poster.
- **Single long scrolling page per environment** — hides the model, kills deep links, and makes it impossible to send someone "the printer page".

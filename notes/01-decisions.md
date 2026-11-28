# 01 — Decisions

Status legend: **settled** · **provisional** (defaulted, confirm) · **open**

## Settled

| # | Decision | Rationale |
|---|----------|-----------|
| D1 | Static site on GitHub Pages, repo **public** | Requirement. Public was chosen over a paid plan: no server, no auth surface, and Pages on a private repo needs GitHub Pro. |
| D2 | Two environments at launch: Home, Office | Brief. Two is enough to prove the pattern; adding more is cheap now that the content model exists. |
| D3 | Landing page is a fork, not a content page | Brief: "home page gives you option to pick home or office". No hero essay people skip — two doors. |
| D4 | Illustrations are original SVG scenes drawn for this site | Chosen over stock photography: editable, no licensing, style-consistent, scales to any screen, and the hotspots live in the markup. |
| D5 | Library carries both curated public material and our own papers/talks | Curated entries with an annotation each; our own material gets added above them. |
| D6 | Repo `ai-anant/infosec-kb-live`, `anantshri` collaborator (write) | As instructed. Write rather than admin — GitHub would not grant admin to a non-owner on this account. |
| D7 | **Hugo** as the generator | Confirmed by the user. Single binary, fast, no Node toolchain to rot, and the Actions build (if adopted) is two lines. |
| D8 | Content as Markdown with YAML front matter, issues as individual pages | Authoring stays readable in the GitHub web editor, which matters if a non-technical contributor adds an issue. |
| D9 | Severity shown as three bands plus an effort band | Awareness content needs the "cheap wins" axis as much as the "scary" axis. People fix what feels doable. |
| D10 | Deploy by publishing the build to `gh-pages`, not via Actions | The working token has `repo` but not `workflow`, and GitHub refuses workflow files without it. Branch publishing needs no workflow. |
| D11 | Hand-drawn ink aesthetic: paper background, serif headings, monospace metadata, wobble filter on the SVG linework | Reads as a field notebook rather than corporate compliance material. No web fonts, so it loads on a training-room projector with bad Wi-Fi. |

## Provisional

| # | Decision | Why provisional |
|---|----------|-----------------|
| D12 | Tags stored in front matter but taxonomy pages disabled | Nothing links to tag pages yet. Re-enable `disableKinds` when a tag index is designed. |
| D13 | Voice: second person, no scolding, "you" not "users" | Working tone, set by the first six issues. Worth a read-through by someone who has run actual awareness sessions. |
| D14 | Site title is `Infosec KB` — a repo name doing duty as a brand | Needs a real name and possibly a domain before any talk QR code is printed. |

## Open

| # | Question | Impact |
|---|----------|--------|
| Q1 | Real site name and domain | Affects `baseURL`, canonical URLs, and anything already printed. |
| Q2 | Languages — English only at launch? | Hindi/Marathi would roughly double authoring effort and change the URL scheme. |
| Q3 | Who reviews issue content before it goes live? | Written as drafts. A second pair of eyes from someone who does awareness training would improve the tone. |
| Q4 | More environments — school, clinic, small shop, co-working? | The content model supports it; each needs an inventory pass and a scene. |

## Rejected

- **Jekyll** — GitHub builds it natively, but the local Ruby toolchain is worse than a Hugo binary and the theme ecosystem is dated.
- **GitHub Actions build** — nicer, blocked by token scope. Revisit when a token with `workflow` exists; see `notes/05-deploy.md`.
- **Stock photography for environments** — a photo of someone else's living room teaches nothing; the value is in the labels.
- **Single long scrolling page per environment** — hides the model, kills deep links, and makes it impossible to send someone "the printer page".
- **A pricing/citation page per issue** — nobody reads a bibliography before fixing a router password.

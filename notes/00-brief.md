# 00 — Brief

Recorded as given, before interpretation.

## Verbatim

> Tech stack we use github pages any static site generator is fine.
>
> Main aim is to provide awareness about various things people find in environments.
>
> Say something like home page gives you option to pick home or office.
>
> Then for each we provide a picture which describes what we generally find in that environment
> and then we show sort of threat modeling and then we focus on issues and security tips for
> people. We can include whitepapers and or talks around that.

## What that means, unpacked

**Audience** — ordinary people, not security professionals. A homeowner, a parent, an office
worker, maybe an office manager. Not a pentester. Reading level: someone who knows what
"two-factor authentication" is but not what "Kerberoasting" is.

**Structure** — one fork (home / office), the same four-beat narrative on each side:

1. **The picture.** One illustration of a typical environment, labelled with the actual devices
   and objects you find there. This is the anchor. Someone should recognise their own house or
   their own office floor in it.
2. **The threat model.** Who would attack this, what they want, how they get in, what breaks.
   Deliberately shallow — it exists to justify the issues, not to be a red-team report.
3. **The issues.** One page per problem. What it is, why it's a problem here, how it's actually
   abused (real-world, not theoretical), what to do.
4. **The tips.** Short and actionable. "Change this setting today." Printable checklist.

**The picture is load-bearing.** It's not decoration — it's the index. The illustration should
carry hotspots: click the printer, get the printer issue. That's what makes an awareness site
feel like a place rather than a list of articles.

**Papers and talks** — a library page. Both curated public material and whatever we produce.
Not a dump of links; each entry says why it's worth reading and who it's for.

**Constraint** — static, GitHub Pages. No backend, no auth, no analytics beyond what we choose.
Must survive being opened on a phone from a QR code in a training slide.

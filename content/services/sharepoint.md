---
title: "SharePoint and OneDrive"
layout: "service"
category: "files"
hosted: "cloud"
weight: 40
summary: "Where the documents live, and where permissions quietly stop meaning anything. The default sharing setting is generous, the default inheritance is broad, and the search index finds it all."
issues: []
tags: ["sharing-links", "permissions", "sync", "retention"]
red_blue:
  - attack: "Create an anonymous link, forward it, and let it outlive the project it was made for."
    defence: "Specific-people links only, with expiry, and a periodic sweep of existing links."
  - attack: "Read a library because inheritance left 'everyone' as a member six years ago."
    defence: "Permission review per site; sensitivity labels that drive sharing defaults."
  - attack: "Use search to find what permissions should have hidden."
    defence: "Run the same search as a normal user every quarter, and fix what comes back."
---

## How it works

SharePoint is built from **site collections**, each with **libraries**, each with folders. Permissions
are inherited from above unless someone breaks inheritance, which is done in a hurry and forgotten.
That inheritance model is the thing to understand: most oversharing is not a mistake anyone made,
it is the default propagating down a tree that grew for six years.

Sharing is a separate system on top. A sharing link can be:

- **Anyone with the link** — anonymous, no sign-in, forwarded by email, and indexed if it escapes.
- **People in your organisation** — any account in the tenant, including accounts that should not
  exist.
- **Specific people** — the only one that is actually a permission.

The **sync client** mirrors a library to a laptop's disk, which turns a cloud permission into a local
file that outlives the permission.

And the **search index** crawls everything the user can see. If a permission is too broad, search is
how someone finds out — often by accident, sometimes deliberately.

## What's inside

- Tenant-level and site-level external sharing settings, which are two different decisions
- Permission inheritance, broken in places nobody documented
- Sharing links, including ones created years ago that never expire
- Guest accounts, one per invitation, rarely removed
- The sync client, which copies to unmanaged devices
- Version history and retention, which decide whether a mistake is recoverable
- Third-party migration tools, which hold credentials with read access to everything

{{< env "Small office" >}}
### What goes wrong in a small office

- One site for the whole company, with "everyone" as a member, so every document is visible to
  every person including contractors.
- External sharing left at "anyone with the link" because it made sharing with a client easy in 2021.
- HR documents in the same library as the project files, because creating a second site was work.
- Anonymous links sent by email and then forwarded onward, with no expiry and no way to trace who has
  them.
- The whole library synced to a personal laptop that has no disk encryption.

### The small-office specific failure

**The link that outlives the relationship.** A proposal was shared with a client using "anyone with
the link". The client forwarded it, the link never expired, and a competitor read the pricing two
years later. Nothing was hacked; the link worked exactly as designed.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **Tenant sprawl.** Every Team creates a site, every site has a library, and nobody owns the
  majority of them. Deleted projects leave their data and their guests behind.
- **Inheritance broken ad hoc** during a crisis, granting a group access to a folder rather than a
  site, and never un-broken.
- **Guests accumulate.** Each external collaborator is an account in the directory, with a lifecycle
  that nobody manages and a name nobody recognises in the access review.
- **Sensitivity labels applied partially**, so the material that most needed labelling is the material
  that was in a hurry.
- Migration and DLP tools with service-account credentials that can read everything, typically
  installed by a partner and left running.

### The larger-organisation specific failure

**Search as the discovery tool.** The classic finding is not a breach but a demonstration: open the
search box as a normal employee, type "salary", and get results. No permissions were bypassed — they
were simply never narrowed.
{{< /env >}}

## What to check

- What is the tenant's external sharing setting, and do site-level settings override it upward?
- Do any anonymous links exist, and do they have expiry dates?
- Which sites have "everyone" or "all users" as members?
- Who are the guests, and when was each one last active?
- Is anything important synced to a device you do not manage?

## What to do

- Set external sharing to "specific people only" and require sign-in. Accept the friction.
- Set expiry on sharing links, and audit and revoke the old ones.
- Create sites per function — HR, finance, projects — rather than one site with folders.
- Review guests quarterly; remove anyone who has not accessed anything in ninety days.
- Apply sensitivity labels to the categories that matter, and let them drive sharing defaults.
- Enable versioning and retention so that a deletion is recoverable, and test a restore.

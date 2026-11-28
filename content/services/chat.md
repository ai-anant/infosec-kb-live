---
title: "Slack and Teams"
layout: "service"
category: "collaboration"
hosted: "cloud"
weight: 50
summary: "The place where decisions are actually made and recorded — which makes it the system of record, the biggest data store nobody classifies, and a collection of long-lived tokens."
issues: []
tags: ["tokens", "webhooks", "guests", "retention", "apps"]
red_blue:
  - attack: "Steal the browser session and read every channel the person was in, with no MFA prompt."
    defence: "SSO with device compliance, short session lifetimes, and alerting on new locations."
  - attack: "Install an app that asks for read access to all channels and never gets removed."
    defence: "App approval workflow, scope review, and removal of anything without an owner."
  - attack: "Use a webhook URL pasted into a repository to post into the channel \u2014 or read its history."
    defence: "Webhooks stored in a secrets manager, rotated on staff changes."
---

## How it works

A workspace (Slack) or tenant (Teams) is a tenant in the cloud-provider sense: a boundary containing
members, channels, files and an identity configuration. Channels are public, private, or shared
across organisations. Direct messages are channels with two members and no oversight.

Two mechanisms carry most of the risk:

- **Apps and bots.** An app is installed with a set of OAuth scopes — read messages, post as the app,
  read files, list members. A bot token is a long-lived credential, and a misconfigured app can read
  every channel it is added to, forever.
- **Incoming webhooks.** A webhook is a URL that posts into a channel when something curls it. There
  is no authentication beyond knowing the URL, which means a webhook pasted into a script, a CI
  config or a public repository is a password in plain text.

Slack Connect and Teams external access let channels span organisations. That is genuinely useful
and it means the membership of a channel is no longer bounded by your directory.

Authentication usually happens through SSO, which is good — and means the platform inherits the
identity problem, including token theft.

## What's inside

- The member list, including guests, bots and deactivated accounts that were never removed
- Apps and their scopes, which are rarely reviewed after install
- Webhook URLs, scattered across scripts, dashboards and code
- Message history, which is a record of decisions, incidents and occasionally credentials
- Export and eDiscovery permissions — who can pull the entire workspace
- Retention settings, and whether messages are ever actually deleted

{{< env "Small office" >}}
### What goes wrong in a small office

- Everyone is an administrator, so "workspace admin" is not a role, it is a personality trait.
- No SSO: separate passwords, no MFA requirement, and an offboarding process that is "remind someone
  to remove them".
- Alerting webhooks in scripts on a server, and the same URL in a repository that was briefly public.
- Guests invited for a project and never removed, still reading channels two years later.
- Salary, performance and legal discussions in a channel everyone can read, or a DM that gets
  exported in a dispute.
- Retention set to "forever", which means an incident requires trawling years of chat by hand.

### The small-office specific failure

**The alert channel is a door.** Monitoring posts to Slack through a webhook. That webhook can also
be used to post *into* the channel, spoofing alerts, and — depending on the app — to read history.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **App sprawl.** Every team builds a small integration. Each requires a token, each token is stored
  somewhere convenient, and the aggregate is read access to most of the organisation's conversation.
- **Session theft.** The browser session for the chat platform is a long-lived credential. Stealing
  the cookie steals the account — and on a chat platform that means reading every channel the person
  was in, as them, without triggering an MFA prompt.
- **Shared channels across organisations** blur the boundary: a partner's compromise becomes a route
  into a channel your staff treat as internal.
- **Export as exfiltration.** Someone with export rights can take the whole workspace. It is a
  documented action, so it is visible — if anyone is watching for it.
- **The incident channel** becomes the place everyone shares screenshots, credentials and customer
  data while troubleshooting, and it is retained like everything else.

### The larger-organisation specific failure

**The platform is the record, and the record is unmanaged.** Legal holds, retention schedules and DLP
policies are configured for email and file storage, and the place where people actually talk is
exempt because it "isn't a document store".
{{< /env >}}

## What to check

- Who are the workspace administrators, and is that list short and justified?
- Is SSO enforced, and does it block deactivated accounts immediately?
- Which apps are installed, what scopes do they hold, and who installed them?
- Are there webhook URLs in code or documentation, and can they be rotated?
- Who can export data, and is that action alerted on?
- What is the retention policy, and does it survive a dispute or an incident?

## What to do

- Enforce SSO and provision and deprovision from the directory, so a leaver loses chat the same day.
- Review installed apps quarterly: remove what is unused, narrow scopes, rotate tokens.
- Treat webhooks as credentials: store them in a secrets manager, rotate on staff changes.
- Set retention deliberately — long enough for the business, short enough to be defendable.
- Alert on data export, on new app installs, and on changes to workspace administration.
- Agree what may not be pasted into chat, and make the incident channel exempt from screenshots of
  credentials.

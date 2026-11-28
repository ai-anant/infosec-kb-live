---
title: "Single sign-on and the OAuth grants behind it"
layout: "service"
category: "identity"
hosted: "cloud"
weight: 20
summary: "Everyone signs in once and every app gets a token. That token is the thing attackers steal now, because it does not ask for the password and it does not ask for the second factor."
issues: ["office/issues/vpn-without-mfa"]
tags: ["oauth", "saml", "tokens", "consent", "ssrf"]
red_blue:
  - attack: "Send a link to an application that requests mail and file access, and rely on the user clicking consent."
    defence: "User consent disabled; only administrators can grant, and every grant is reviewed."
  - attack: "Proxy the identity provider's login, relay the second factor, and take the resulting session token."
    defence: "Token protection, device-bound sessions, and phishing-resistant authentication."
  - attack: "Use a service principal with tenant-wide permissions whose secret was set by a contractor."
    defence: "Least-privilege scopes, certificate credentials, and a quarterly review of enterprise applications."
---

## How it works

Single sign-on is a deal between three parties: the **identity provider** (Entra ID, Google, Okta),
the **application**, and the **user**. The user authenticates once at the provider, and the provider
hands the application a signed assertion — a SAML document or an OIDC token — saying "this is who
this is".

OAuth, which usually sits alongside, is about **delegation** rather than identity. An app asks for
**scopes** — permission to read mail, write files, see your calendar — and the user or an
administrator **consents**. The result is a token, and tokens come in flavours that behave very
differently:

- **Access tokens** are short-lived, minutes to an hour.
- **Refresh tokens** are long-lived, and get you new access tokens. They are what makes "stay signed
  in" work, and what makes a stolen session so valuable.
- **Browser session cookies** are the thing that keeps you logged into the portal itself.
- **Primary refresh tokens** on Windows devices do the same for the whole machine.

The critical property: **a token is a bearer credential**. Whoever holds it is you. It is not bound
to your password, your phone, or the device it was issued to, unless someone deliberately configured
it to be.

## What's inside

- The identity provider's configuration: policies, app registrations, consent settings
- Every application with a client secret or certificate — secrets expire, and usually in code
- **Admin consent grants**, which give an application tenant-wide access with no user involvement
- Service principals and enterprise applications, which accumulate silently
- The token lifetime settings, which define how long a stolen session lasts
- SCIM provisioning, which can create and delete users automatically, given the right credentials

{{< env "Small office" >}}
### What goes wrong in a small office

- Apps are connected by whoever needed them, using "Sign in with Google" or "Sign in with Microsoft",
  and nobody has ever looked at the list.
- A tool the team adopted asks for "read and write all files" and is granted it, because the button
  was there and the alternative was a support ticket.
- The same account is the global administrator and the person who does the invoicing.
- Client secrets for integrations are pasted into a shared document and never rotated.
- No policy at all about who can consent to what, so a single phished user can grant a stranger's
  application access to the entire mailbox.

### The small-office specific failure

**Consent is one click and permanent.** An attacker registers an app called something plausible,
sends a link, and the user approves it because the screen looks like a normal sign-in. No password is
stolen, no malware is installed, and the attacker now has a refresh token that survives a password
change.
{{< /env >}}

{{< env "Larger organisation" >}}
### What goes wrong at scale

- **Token theft beats MFA.** A reverse-proxy phishing page sits between the user and the real login,
  relays the second factor in real time, and takes the resulting session cookie. MFA did exactly
  what it was designed to do, and the attacker is inside anyway.
- **App sprawl.** Hundreds of enterprise applications, each granted by someone who has since left,
  each with a secret that expires on a date nobody tracks.
- **Over-scoped integrations.** A sync tool with `Mail.ReadWrite` across the tenant, because asking
  for less broke something in 2021.
- **Conditional Access with holes** — excluded groups for "legacy" clients, break-glass accounts that
  are excluded from everything, and policies that apply to cloud apps but not to the ones that matter.
- Guests and external identities accumulate in the directory, and nobody can say what they can reach.

### The larger-organisation specific failure

**The grant that outlives the project.** An application was piloted, integrated, and abandoned; the
service principal remains, with tenant-wide permissions and a secret held by a contractor. It never
appears in a review because it is not a user and not a device.
{{< /env >}}

## What to check

- List every enterprise application and every consent grant. Can each be explained and owned?
- Who is allowed to consent to an app — users, or administrators only?
- Do service principals have permissions in excess of what the integration does?
- Are client secrets and certificates rotated, and is there an inventory with expiry dates?
- Is there a policy that limits token lifetime, or binds tokens to the device?

## What to do

- Turn off user consent for applications, or restrict it to verified publishers with low-risk scopes.
- Review enterprise applications quarterly and delete what is unused. A grant with no owner is a
  backdoor with a support contract.
- Use Conditional Access properly: require compliant devices, restrict session lifetime, and treat
  exclusions as findings rather than exceptions.
- Prefer certificate-based or workload identity over client secrets, and never in code.
- For high-value accounts, use token protection and phishing-resistant authentication — the point of
  a hardware key is that a proxy cannot replay it usefully.

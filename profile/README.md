<p align="center"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/platform.svg" alt="GhaylStack on the web and Android"></p>

<h1 align="center">Build multi-tenant apps with .NET 10</h1>

<p align="center">Give each organization its own workspace, route approvals across departments, and track service deadlines in one application.</p>

<p align="center"><a href="#product">Product tour</a> · <a href="https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md">Module guide</a> · <a href="#architecture">Architecture</a> · <a href="#availability">Release plans</a></p>

**Built in Oman** · We’re preparing the first free, open-source release.

## Product

### Route a request across departments

Imagine a new employee in Muscat needs a workspace. Their manager is away, so a delegate approves the request. The service desk opens a ticket with an 11 AM deadline. When the team misses the deadline, the ticket escalates.

![Example request from submission at 08:45 to resolution at 11:30](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/request.svg)

Your team defines the handoff from approval to ticket creation. The times above illustrate one service policy.

| What your team decides | What GhaylStack provides |
| --- | --- |
| Which departments can a supervisor manage? | [Roles scoped to organizational units](https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#scope) |
| Who can approve during an absence? | [Approval routing and time-limited delegation](https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#approve) |
| When should someone follow up? | [Ticket deadlines and escalation](https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#service) |
| Where did the team miss its targets? | [Service reports and exports](https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md#reports) |

### Give each tenant its own workspace

Operators manage tenants and platform access in **Admin**. Teams work in **Dashboard**, where each tenant can set its logo and colors. Both web apps support English, Portuguese and Arabic, including right-to-left layouts.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-dark.webp">
  <img width="100%" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-light.webp" alt="Tenant branding settings with separate light and dark palettes">
</picture>

[Light theme](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-light.webp) · [Dark theme](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/brand-dark.webp) · [Personal appearance settings](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/dash-en.webp)

### Check tickets on Android

The optional mobile app brings tickets, files, conversations and notifications into the tenant workspace. This recording shows how to open the ticket list and return home.

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/android-poster.webp"><img width="252" src="https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/android.gif" alt="Android recording showing navigation from Home to Tickets and back"></picture></p>

## Architecture

The React and TypeScript web apps and the Expo mobile app share an ASP.NET Core API. The API checks tenant membership and permissions separately. Aspire starts the local services, including PostgreSQL, Valkey and RustFS.

![Clients, shared API and backing services](https://raw.githubusercontent.com/GhaylStack/.github/main/profile/media/architecture.svg)

## Availability

The source repository is private while we prepare the first release. You can [explore the modules](https://github.com/GhaylStack/.github/blob/main/profile/media/modules.md) now and follow [GhaylStack](https://github.com/GhaylStack) for release updates.

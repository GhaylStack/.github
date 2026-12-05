<p align="center"><a href="https://ghaylstack.github.io/?lang=en"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/wadi-en.jpg?v=brand103" alt="GhaylStack · Open source · Built for enterprise · .NET 11 · PostgreSQL 18.7"></a></p>

<p align="center">GhaylStack is an open-source platform for building enterprise apps in English and Arabic. Give each organization its own branding, set access by department, delegate approvals and track service deadlines.</p>

<p align="center"><a href="https://ghaylstack.github.io/?lang=en#quick"><img height="42" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/action-start-en.png" alt="Quick start"></a> &nbsp; <a href="https://ghaylstack.github.io/?lang=en#docs"><img height="42" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/action-guide-en.png" alt="Developer guide"></a> &nbsp; <a href="https://ghaylstack.github.io/?lang=en#createProject"><img height="42" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/action-stack-en.png" alt="Create a project"></a></p>

<p align="center"><a href="https://github.com/GhaylStack/.github/blob/main/profile/README.ar.md">العربية</a> · <a href="https://ghaylstack.github.io/?lang=en">Website</a> · <a href="https://ghaylstack.github.io/?lang=en#story">Product tour</a> · <a href="https://github.com/GhaylStack/ghaylstack">Source repository</a> · <a href="https://github.com/GhaylStack/ghaylstack/releases/tag/v1.0.2">v1.0.2 · Experimental mobile client</a> · <a href="https://github.com/GhaylStack/ghaylstack/releases/tag/v1.0.2">Release packages</a></p>

### [Create a project with g — install from NuGet.org](https://www.nuget.org/packages/GhaylStack.CLI/1.0.2)

```powershell
dotnet tool install --global GhaylStack.CLI --version 1.0.2
g new MyCompany
cd MyCompany
.\run-local.cmd
```

[NuGet CLI](https://www.nuget.org/packages/GhaylStack.CLI/1.0.2) · [StarterKit on NuGet](https://www.nuget.org/packages/GhaylStack.NET.StarterKit/1.0.2) · [Offline release packages](https://ghaylstack.github.io/downloads/)

## Release and setup status

**Stable v1.0.2** is available both on [GitHub Releases](https://github.com/GhaylStack/ghaylstack/releases/tag/v1.0.2) and **NuGet.org**, confirmed by the [successful publishing and public-feed verification](https://github.com/GhaylStack/ghaylstack/actions/runs/47535901964). Windows startup checks prerequisites and launches Aspire with one command; Caddy supports production HTTPS.

[Windows quick start](https://ghaylstack.github.io/docs/en/quickstart/) · [Production HTTPS guide](https://ghaylstack.github.io/docs/en/deployment/) · [Release status](https://ghaylstack.github.io/docs/en/releases/)

## A workspace for each organization

Platform operators manage organizations in Admin. Each team uses Dashboard to follow requests and tickets within its permissions.

[![A workspace for each organization](https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/dash-en.webp)](https://ghaylstack.github.io/?lang=en#platforms)

## From request to service report

An employee submits a request. A manager or delegate reviews it. The service team can track the work in a ticket, escalate missed deadlines and review the results in a report.

<table><tr><td width="50%" valign="top"><strong>Approvals and delegation</strong><br><a href="https://ghaylstack.github.io/?lang=en#doc-13"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/workflows_definitions.webp" alt="Approvals and delegation"></a></td><td width="50%" valign="top"><strong>Service reports</strong><br><a href="https://ghaylstack.github.io/?lang=en#doc-15"><img width="100%" src="https://raw.githubusercontent.com/GhaylStack/ghaylstack/main/branding/showcase/reports.webp" alt="Service reports"></a></td></tr></table>

## Inside GhaylStack

- **[Platform modules](https://ghaylstack.github.io/?lang=en#units)** — Explore 13 modules covering organizations, access, workflows, tickets and reporting.
- **[Architecture](https://ghaylstack.github.io/?lang=en#architecture)** — The web and mobile clients share an ASP.NET Core API. Aspire coordinates local services and PostgreSQL stores application data.
- **[Web and mobile](https://ghaylstack.github.io/?lang=en#platforms)** — Admin and Dashboard use React. The mobile client uses React Native and Expo. An earlier Android APK was tested on an x86_64 emulator. The release checks passed 13 mobile tests, started Expo and exported Android and iOS bundles. Physical devices and the iOS simulator remain unverified.

[Browse the source on GitHub](https://github.com/GhaylStack/ghaylstack) · [MIT](https://github.com/GhaylStack/ghaylstack/blob/main/LICENSE) · [Known limitations](https://github.com/GhaylStack/ghaylstack/blob/main/KNOWN-LIMITATIONS.md)

## Contribute to GhaylStack

[Contribution guide](https://github.com/GhaylStack/ghaylstack/blob/main/CONTRIBUTING.md) · [Issues and proposals](https://github.com/GhaylStack/ghaylstack/issues)

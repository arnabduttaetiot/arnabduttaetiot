<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
  <img alt="Hi, I'm Arnab Dutta. Full-stack engineer working on system design, agentic AI, and SaaS, IoT and EdTech platforms." src="./assets/hero-light.svg" width="100%">
</picture>

<p>
  <a href="#-at-a-glance"><kbd>&nbsp;📊 At a glance&nbsp;</kbd></a>&nbsp;
  <a href="#-featured-projects-at-etiotdev"><kbd>&nbsp;🚀 Projects&nbsp;</kbd></a>&nbsp;
  <a href="#-how-i-design-systems"><kbd>&nbsp;🧩 System design&nbsp;</kbd></a>&nbsp;
  <a href="#-how-i-build-with-ai-agents"><kbd>&nbsp;🤖 Agentic workflow&nbsp;</kbd></a>&nbsp;
  <a href="#-tech-stack"><kbd>&nbsp;🧰 Tech stack&nbsp;</kbd></a>&nbsp;
  <a href="#-lets-connect"><kbd>&nbsp;🤝 Connect&nbsp;</kbd></a>
</p>

</div>

> [!TIP]
> **TL;DR:** I design and build full-stack platforms end to end, from the data model and API boundaries to the pixels. I work in **TypeScript, Python and Go**, build **multi-tenant SaaS, real-time IoT and EdTech** products, and use **AI agents** as part of a spec-driven engineering workflow.

## 📊 At a glance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg">
  <img alt="257K+ lines of code across 4 private codebases, 4 full-stack platforms, 3 core languages and 35+ technologies. Language mix: TypeScript 44.2%, Python 36.7%, Go 12.8%, other 6.3%." src="./assets/stats-light.svg" width="100%">
</picture>

## 🧭 What I do

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/services-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/services-light.svg">
  <img alt="Product Engineering: Next.js and React 19 web apps, Expo and React Native mobile apps, offline-first kiosk PWAs. System Design and APIs: modular monoliths with ports and adapters, multi-tenant RBAC, SSO and audit, Go, FastAPI and Node.js services. AI, Data and Real-time: human-in-the-loop AI governance, IoT telemetry over MQTT and WebSockets, data reconciliation pipelines." src="./assets/services-light.svg" width="100%">
</picture>

## 🚀 Featured projects at EtiotDev

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/projects-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/projects-light.svg">
  <img alt="Top four EtiotDev projects by commits: 1. Vidyaet, an EdTech ERP for web and mobile, 70 commits (Go, Next.js, Expo, PostgreSQL); 2. Recon360, a data reconciliation engine, 28 commits (FastAPI, pandas, Celery, SQLAlchemy, PostgreSQL); 3. VMS, a multi-tenant Visitor Management SaaS, 10 commits (FastAPI, React, Celery, PostgreSQL, Redis, Kubernetes, Terraform); 4. Asset Pulse, real-time hospital asset tracking over BLE and MQTT, 7 commits (Node.js, TypeScript, Prisma, TimescaleDB, React)." src="./assets/projects-light.svg" width="100%">
</picture>

> [!NOTE]
> These are products I build at **ETIOT** (EtiotDev). Their repositories are private, but I'm happy to walk through the architecture, code quality and trade-offs in a call or a live demo.

## 🧩 How I design systems

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/architecture-light.svg">
  <img alt="Architecture pattern: clients (web, console, kiosk PWA, mobile, IoT gateways) connect through REST, WebSocket, MQTT and identity layers to a modular-monolith domain core, an AI advisory module with human review, and async workers. Data is stored in PostgreSQL/TimescaleDB, Redis and object storage, with OpenTelemetry observability." src="./assets/architecture-light.svg" width="100%">
</picture>

## 🤖 How I build with AI agents

I treat AI coding agents like fast teammates who need **clear specs and strict guardrails**. Every project starts from written requirements, and every change has to pass automated gates before a human signs off.

```mermaid
flowchart LR
    A["📄 BRD"] --> B["📐 SRS & architecture rules"]
    B --> C["🧠 Agent context<br/>AGENTS.md · CLAUDE.md · master prompts"]
    C --> D["🤖 Agent builds in phases<br/>small, reviewable commits"]
    D --> E{{"✅ Quality gates<br/>types · lint · tests · import rules · a11y"}}
    E -- fail --> D
    E -- pass --> F["👀 Human review"]
    F --> G["🚀 CI/CD deploy"]
```

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🧱 Boundaries first</h4>
      Modular monoliths with ports and adapters and enforced import rules, so a codebase stays easy to change as it grows.
    </td>
    <td width="50%" valign="top">
      <h4>⚡ Real-time by default</h4>
      WebSockets, MQTT and background workers keep dashboards live and long-running work off the request path.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🛡️ AI stays accountable</h4>
      AI runs behind feature flags and only gives advice. Every inference is logged, and a person confirms every decision.
    </td>
    <td width="50%" valign="top">
      <h4>🔁 Quality is automated</h4>
      Pre-commit hooks, conventional commits, typed APIs, tests and accessibility checks run on every change.
    </td>
  </tr>
</table>

## 🧰 Tech stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/stack-light.svg">
  <img alt="Tech stack. Languages: TypeScript, Python, Go, JavaScript. Frontend and mobile: React, Next.js, Expo, Tailwind CSS, Vite, Radix UI, TanStack Query. Backend: FastAPI, Node.js, Express, Prisma, Pydantic, SQLAlchemy, Celery. Data and messaging: PostgreSQL, Timescale, Redis, MQTT, pandas, MinIO. DevOps and infra: Docker, Kubernetes, Terraform, GitHub Actions, NGINX, OpenTelemetry, Turborepo. Quality and AI tools: Vitest, Pytest, Storybook, Claude Code." src="./assets/stack-light.svg" width="100%">
</picture>

## 🤝 Let’s connect

I'm open to collaborating on **SaaS platforms**, **real-time and IoT systems**, **AI-powered products** and **internal tools**.

<p>
  <a href="https://github.com/arnabduttaetiot"><img alt="Follow @arnabduttaetiot on GitHub" src="https://img.shields.io/github/followers/arnabduttaetiot?label=Follow&style=for-the-badge&logo=github&color=24292f"></a>
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=arnabduttaetiot&label=Profile%20views&color=8250df&style=for-the-badge">
</p>

<br>

<div align="center"><sub>Thanks for stopping by ✨ Designed and built with care, down to the last pixel.</sub></div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg">
  <img alt="" src="./assets/footer-light.svg" width="100%">
</picture>

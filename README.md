<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" alt="Cassette tape reading Shanthi Sree Lekkala, Software Engineer, Backend, Data, AI, in a seasonal desk scene" width="100%">
</picture>

**Software Engineer · Backend, Data & AI**
MS Computer Science, Purdue · Pennsylvania, USA · [LinkedIn](https://www.linkedin.com/in/shanthi-sree)

</div>

---

## 👋 About

I'm a software engineer who writes Python, C#, Java and TypeScript, mostly on the backend and increasingly on data and AI tooling. Healthcare is where I've done most of my professional work, so I know FHIR, EHR integrations and PHI-safe engineering well, but the skills carry anywhere. I like code that is tested, observable and documented well enough for someone else to run.

| | |
|---|---|
| **Focus** | Backend services · data pipelines · AI-powered tooling |
| **Languages** | Python · C# · Java · TypeScript · SQL · KQL |
| **Cloud** | Azure (primary) · AWS · GCP |
| **Domain** | Healthcare interoperability (FHIR R4, EHR integrations) |
| **Education** | MS Computer Science, Purdue University |

*Most of my professional work is on private systems, so the details below are kept general. Click a track to expand it.*

---

## 🧭 Path so far

| When | What | Highlights |
|---|---|---|
| 2026 → now | **Associate Engineer**, healthcare patient-engagement platform | Reporting automation, Azure monitoring and analytics, an interoperability API, AI tooling |
| 2025 → 2026 | **Software Engineer Trainee** | Agile dev team, dashboards and reports, datasets for AI model training and inference |
| 2023 → 2025 | **MS Computer Science**, Purdue | ML, data mining, cloud computing, databases, AI-assisted software engineering |
| 2021 → 2022 | **Software Engineer**, logistics platform | FastAPI + PostgreSQL APIs for 2,000+ users, React dashboards over 15+ endpoints, JWT auth, CI/CD that cut deployment failures from ~30% to ~15% |
| 2017 → 2020 | **B.Sc.** Maths, Computer Science, Statistics | Osmania University, Hyderabad |

---

## 💼 Healthcare & Software Engineering

<details>
<summary><b>01 · Interoperability API</b> — .NET service connecting healthcare apps to EHR systems</summary>

- **Auth upgrade:** replaced a shared static API key with Azure AD client-credentials tokens. The API checks signature, audience and expiry, then authorizes each caller against a config table. Secrets live in Key Vault.
- **Vendor testing:** exercised scheduling and FHIR endpoints against Epic's sandbox, 11 confirmed working, and documented the one that couldn't be unblocked.
- **Connectors:** Cerner and eClinicalWorks FHIR R4 integrations, plus PHI masking in logs.
- **Debugging:** traced outbound JWT/JWKS failures to their causes, including an expired TLS certificate on a key-hosting endpoint, then added certificate-expiry alerts.
- **Safety net:** a smoke-test suite and validation matrix across 7 organizations.
</details>

<details>
<summary><b>02 · Automated reporting</b> — monthly performance reports for 10 healthcare clients</summary>

- Python on Azure Functions: KQL extraction, metric calculation, Table Storage history, branded PowerPoint output.
- **Config-driven:** per-client time zone, rules and thresholds live in YAML, so a new client needs no code changes.
- **Outage recovery:** when telemetry broke for a month, I merged a secondary log table with the primary logs (deduplicated, timestamps estimated) so reports still shipped.
- Fixed a casing bug in a telemetry property that had been silently dropping conversations.
</details>

<details>
<summary><b>03 · Voice-bot analytics</b> — turning call telemetry into numbers people can trust</summary>

- KQL on Azure Log Analytics for containment, call volume, intents and telephony usage.
- Reconciled one campaign dashboard against four independent sources and found it undercounting by about 1% because of missing start events. The updated dashboard uses the complete counts.
- Replaced an approximate distinct-count function with exact counts after it overstated a total.
</details>

<details>
<summary><b>04 · Provider portal</b> — fixing date entry in a React / TypeScript app</summary>

- **Bug:** typing a date of birth corrupted the value, because each partial date from the picker round-tripped through an unpadded string.
- **Fix:** a reusable date picker that reports only complete dates, with Month/Year dropdowns and full keyboard support, shared across three forms.
- Four PRs, regression tests that failed before the fix, and keyboard-only checks in a real browser. AI-assisted.
</details>

## 🔭 Data & AI Engineering

<details>
<summary><b>05 · LLM enrichment</b> — labeling and analyzing ~94K calls a month</summary>

- **Mystery:** a dashboard tab was empty for an entire month. Root cause: a monthly scheduler ran three days before the upstream transcript upload arrived.
- **Recovery:** attached transcripts to every call, then ran a resumable ~8-hour LLM labeling job on a GPU host, with language detection and embedding-based novelty detection on top.
- Moved a monthly analytics pipeline off an undocumented legacy server, with parity checks and pinned dependencies.
</details>

<details>
<summary><b>06 · Codebase intelligence + MCP</b> — a code-knowledge platform for AI assistants</summary>

- Deployed and operated a platform that indexes **42 repos across 4 Azure DevOps projects**, running as three systemd services on a hardened RHEL host (SELinux, scoped firewall, no-sudo service account, loopback-only backend).
- Built the **streamable-HTTP MCP server** (18 tools), so developers connect from VS Code or an AI assistant with one config block. Solved the Accept-header, Host-header, firewall and bearer-auth problems along the way.
- A 674-line Python automation on a daily cron: authenticates with an Entra ID service principal, clones, pulls, indexes, repairs and refreshes.
- Root-caused a version regression by reading the source and adding instrumentation, rolled back, and upgraded once the fix shipped. Wrote a 579-line runbook.
</details>

<details>
<summary><b>07 · AI-assisted analytics workspace</b> — a reusable kit for monthly reporting</summary>

- Layered design: slash-command entry point, project rules, a knowledge base, about 34 generic KQL templates and per-client folders.
- Persistent, cross-linked notes so context survives between months. Raw data is isolated per month, and every run starts by reproducing last month's numbers with the new code.
- Every figure traces back to a query or file.
</details>

<details>
<summary><b>08 · Service quality</b> — static typing on a FastAPI OCR service</summary>

- Took two type checkers (`ty`, `mypy`) from 24 diagnostics and a hard error to a clean pass over 35 files. AI-assisted.
- Found real bugs along the way: failed batch items that were reported as successes, `None`-unsafe config reads, and a test that never ran because a duplicate name shadowed it.
</details>

<details>
<summary><b>09 · AI security testing</b> — autonomous pentesting under tight constraints</summary>

- Ran an open-source AI-agent security scanner against two services with no Docker and no source code leaving the machine: Podman on WSL2 plus a one-line compatibility shim.
- Learned to tell "scan completed" from "coverage complete" by reading the run's coverage report, and tracked cost and token budgets across runs.
</details>

---

## 🧠 How I work

- **Verify, don't assume.** A script that runs without errors isn't proof it works. I reproduce last month's numbers with new code before trusting it.
- **Trace every number.** One defensible figure per metric, reconciled across independent sources.
- **Fix the source of truth.** Stale docs, templates and READMEs get corrected so later runs inherit the fix.
- **Write the runbook.** If only I can operate it, it isn't done.
- **Least privilege.** Separate credentials, scoped access, secrets kept out of docs and logs.

---

## 🌱 Personal projects

- **CodePulse:** developer analytics platform (React, FastAPI, Celery, Redis, Docker, GitHub OAuth)
- **Multi-Agent Pac-Man:** decentralized Q-learning agents in Python

## ⚡ Tech stack

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,fastapi,cs,dotnet,java,ts,js,react,spring,django,cpp,postgres,mysql,mongodb,redis,azure,aws,gcp,docker,githubactions,git,linux&theme=dark&perline=11">
  <img src="https://skillicons.dev/icons?i=py,fastapi,cs,dotnet,java,ts,js,react,spring,django,cpp,postgres,mysql,mongodb,redis,azure,aws,gcp,docker,githubactions,git,linux&theme=light&perline=11" alt="Python, FastAPI, C#, .NET, Java, TypeScript, JavaScript, React, Spring, Django, C++, PostgreSQL, MySQL, MongoDB, Redis, Azure, AWS, GCP, Docker, GitHub Actions, Git, Linux">
</picture>

**Healthcare interoperability**

![Epic](https://img.shields.io/badge/Epic-Vendor_Services_%C2%B7_FHIR_R4-0F766E?style=flat-square)
![FHIR](https://img.shields.io/badge/FHIR-R4-E36B2C?style=flat-square)
![Cerner](https://img.shields.io/badge/Cerner-FHIR-2F6FB3?style=flat-square)
![eClinicalWorks](https://img.shields.io/badge/eClinicalWorks-FHIR_R4-6B4FBB?style=flat-square)
![athenahealth](https://img.shields.io/badge/athenahealth-API-3A8F5C?style=flat-square)

</div>

---

<div align="center">

*Always happy to talk software, data and AI engineering. Say hi on [LinkedIn](https://www.linkedin.com/in/shanthi-sree).*

</div>

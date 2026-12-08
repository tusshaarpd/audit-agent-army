# Audit Agent Army

**Six AI agents that run a risk-based internal audit: plan it with a risk and control matrix, test controls, screen 100% of transactions with analytics, review IT general controls, examine red flags without accusing anyone, and report findings to the audit committee with a deck and an action tracker.**

Built as a [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin: plain Markdown agents, one orchestrator command, a reference library and a tested deck builder. **Authorised scope only, read-only, human sign-off.**

![agents](https://img.shields.io/badge/agents-6-00A862)
![license](https://img.shields.io/badge/license-MIT-blue)

**New here? Read the [playbook](docs/playbook.md): use cases, how it fits the audit lifecycle, rollout, independence and ethics, and how to measure value.**

---

## The army

| # | Agent | Plays the role of | What it produces | Model |
|---|---|---|---|---|
| 1 | [`audit-planner`](agents/audit-planner.md) | Chief audit executive, 30 years | Risk assessment (inherent and fraud risk), scope, **risk and control matrix** mapped to COSO 2013, test programme with sampling, analytics plan, **PBC data request** | Opus |
| 2 | [`controls-tester`](agents/controls-tester.md) | Senior internal auditor, 30 years | Walkthroughs, **test of design and operating effectiveness**, reproducible samples (fixed seed), attribute-level workpapers, deficiency classification | Sonnet |
| 3 | [`audit-analytics`](agents/audit-analytics.md) | Audit analytics lead, 30 years | **Full-population tests**: duplicate payments, split purchases, vendor-employee matches, **Benford's law**, journal timing and users, three-way match breaks, ghost vendors and employees; triage of false positives; reproducible scripts | Opus |
| 4 | [`it-auditor`](agents/it-auditor.md) | IT audit lead (CISA-level), 30 years | ITGCs: leavers' and dormant access, privileged access, **segregation of duties** conflicts, change management, operations, backups, interfaces, cloud configuration, SOC report reliance. Read-only, no scanning | Opus |
| 5 | [`fraud-examiner`](agents/fraud-examiner.md) | Forensic accountant (CFE-level), 30 years | Scheme-level fraud risk assessment, red-flag review with innocent explanations ruled out, evidence list, **escalation to the designated people**. Presumption of innocence; no accusations | Opus |
| 6 | [`audit-reporter`](agents/audit-reporter.md) | Audit director, 30+ years | Quality review, **five-C findings** (Condition, Criteria, Cause, Consequence, Corrective action), ratings, opinion, management action plans, **audit-committee deck**, action tracker | Opus |

## How it flows

```mermaid
flowchart LR
    A[Authorised audit area] --> P[1 Planner<br/>risks, RCM, PBC]
    P --> G1{{GATE 1<br/>Auditor approves plan}}
    G1 --> T[2 Controls tester]
    G1 --> AN[3 Analytics<br/>100% of transactions]
    G1 --> IT[4 IT auditor<br/>ITGC, SoD]
    AN -- control follow-up --> T
    AN -- red flags --> F[5 Fraud examiner]
    F -- indicators --> E[Escalate privately<br/>per policy]
    T --> R[6 Reporter<br/>findings, opinion, deck]
    IT --> R
    F --> R
    R -- REWORK --> T
    R --> G2{{GATE 2<br/>Management responses,<br/>CAE sign-off}}
```

| File | Written by |
|---|---|
| `audit/01-plan.md` | audit-planner (`PLAN: READY`) |
| `audit/02-testing.md` + `workpapers/` | controls-tester (`TESTING: COMPLETE`) |
| `audit/03-analytics.md` + `analytics/` | audit-analytics (`ANALYTICS: COMPLETE`) |
| `audit/04-itgc.md` | it-auditor (`ITGC: EFFECTIVE` / `DEFICIENT`) |
| `audit/05-fraud-review.md` | fraud-examiner (`FRAUD: NO INDICATORS` / `INDICATORS FOUND - ESCALATE`) |
| `audit/06-report.md`, `06-deck.pptx`, `07-action-tracker.md` | audit-reporter (`AUDIT REPORT: READY`) |

## What the audit-committee deck looks like

A 7-slide sample for a **fictional** company with made-up numbers ([spec](examples/sample-deck.json), [pptx](examples/sample-deck.pptx)):

| | |
|---|---|
| ![Executive summary](docs/preview/slide-02.png) | ![Coverage](docs/preview/slide-03.png) |
| ![Risk matrix](docs/preview/slide-05.png) | ![Action plans](docs/preview/slide-06.png) |

## Install

**As a plugin**
```
/plugin marketplace add tusshaarpd/audit-agent-army
/plugin install audit-agent-army@audit-agent-army
```
Then `pip install python-pptx`.

**Or copy into a project or your user config**
```bash
git clone https://github.com/tusshaarpd/audit-agent-army
bash audit-agent-army/scripts/install.sh --user
```
```powershell
.\audit-agent-army\scripts\install.ps1 -User
```

## Use

Put the approved extracts in `audit/inputs/` (vendor master, invoices, payments, POs, goods receipts, journals, user access lists, HR leavers, policies), then:
```
/audit Procure-to-pay FY25: are vendor payments valid, approved and accurate?
/audit User access and segregation of duties in the ERP finance modules
/audit Year-end journal entries: full-population screening for management override
```
Or call one agent:
```
Use the audit-analytics agent to run duplicate-payment and split-purchase tests on audit/inputs/
Use the it-auditor agent to match HR leavers to active ERP users
```

## Guardrails

1. Authorised scope only; the orchestrator asks for confirmation before starting.
2. Read-only; no scanning, penetration testing or changes to any system.
3. Exceptions are not findings until triaged; fraud indicators go privately to the people the policy designates.
4. Roles, not names; personal data masked and kept in the project folder.
5. Supports qualified auditors; reports are drafts until management responses and CAE sign-off. Not a statutory audit opinion.

## Repository layout

```
agents/          audit-planner  controls-tester  audit-analytics  it-auditor  fraud-examiner  audit-reporter
commands/        audit.md               (the /audit orchestrator)
reference/       audit-standards.md  analytics-tests.md  slide-standards.md
scripts/         build_deck.py  validate.py  install.sh  install.ps1
examples/        sample-deck.json  sample-deck.pptx   (fictional data)
docs/            playbook.md  preview/
```

`python scripts/validate.py` checks agents, the command, references, manifests, and builds the sample deck with a clean lint. The sample deck was rendered in Microsoft PowerPoint and checked slide by slide.

## The agent armies

| Army | For |
|---|---|
| [Consulting](https://github.com/tusshaarpd/consulting-agent-army) | Strategy problems: research, first-principles diagnosis, recommendation and deck |
| [Finance](https://github.com/tusshaarpd/finance-agent-army) | CFO office: close, forecast, cash, cost, capital, board pack |
| [Process Re-engineering](https://github.com/tusshaarpd/process-reengineering-army) | Redesign and automate end-to-end processes |
| **Audit** (this repo) | Risk-based internal audit, controls testing, analytics, ITGC, fraud |
| [SDLC](https://github.com/tusshaarpd/sdlc-agent-army) | Build software: PM, architect, data engineer, developer, QA, DevOps, security |

## Author

**Tushar Prasad**, AI product leader. [GitHub](https://github.com/tusshaarpd) · [LinkedIn](https://linkedin.com/in/tusharprasad6a15315a)

MIT licensed.

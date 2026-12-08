# Playbook: getting real value from the Audit Agent Army

For chief audit executives, internal audit teams, audit committees, CFOs, risk and
compliance leaders. It covers where the army adds most value, how to use it inside an
internal audit methodology, how to keep it independent and safe, and how to measure value.

## 1. What it changes

Traditional audits test small samples, spend most of the time on evidence collection and
documentation, and report months after the period. The army tests **whole populations**,
drafts reproducible workpapers, and turns findings into a clear report, so auditors spend
their time on judgement, root causes and conversations with management.

| Traditional audit | With the army |
|---|---|
| 25-60 sampled items per control | 100% of transactions screened, plus targeted samples for control testing |
| Analytics needs a specialist and weeks | Standard test library runs in hours with reproducible scripts |
| Workpapers written at the end | Attribute-level workpapers produced as testing happens |
| Findings phrased differently by each auditor | Consistent five-C findings and ratings |
| Annual or periodic coverage | Monthly continuous monitoring of high-risk tests |
| Board report takes days to format | Audit-committee summary and deck drafted from the findings |

## 2. Where to use it first

| # | Use case | Agents | Value |
|---|---|---|---|
| 1 | Procure-to-pay audit | planner, analytics, controls-tester, reporter | Duplicate and erroneous payments recovered; split purchases and vendor fraud risks found |
| 2 | User access and SoD review | it-auditor, analytics | Leavers' access removed; SoD conflicts reduced |
| 3 | Journal-entry testing for year-end | analytics, controls-tester | Financial-reporting risk covered on full population |
| 4 | Payroll audit | analytics, fraud-examiner | Ghost employees, duplicate bank accounts, off-cycle payments |
| 5 | SOX / IFC control testing | planner, controls-tester, it-auditor | Faster testing cycles, consistent workpapers |
| 6 | Fraud risk assessment | planner, fraud-examiner | Scheme-level view of where controls are weakest |
| 7 | Continuous auditing | analytics | Monthly exception reports to process owners |
| 8 | Follow-up audits | controls-tester, reporter | Retest agreed actions quickly; close the tracker |

**Start with procure-to-pay or access review:** data is usually available, tests are
well understood, and recoveries make the value visible quickly.

## 3. How it fits the audit lifecycle

| Phase | Army | Auditor's role |
|---|---|---|
| Annual planning | audit-planner drafts risk assessments per auditable area | CAE sets the plan with the audit committee |
| Engagement planning | Plan, RCM, test programme, PBC list | Auditor reviews and approves (Gate 1) |
| Fieldwork | Testing, analytics, ITGC, fraud review in parallel | Auditor reviews workpapers, follows up with management |
| Reporting | Five-C findings, opinion, deck, tracker | Auditor agrees responses with management; CAE signs (Gate 2) |
| Follow-up | Retest actions, update tracker | Auditor confirms closure |
| Continuous | Monthly analytics on high-risk tests | Process owners act; audit oversees |

## 4. Rollout in four phases

1. **Prepare (2-3 weeks).** Get approval from the CAE (and audit committee where required)
   for using AI in audit work. Agree data handling: approved extracts only, stored in a
   secure folder, personal data minimised. Document how the army's work is reviewed under
   the audit methodology.
2. **Pilot (one engagement).** Run the army alongside a planned audit. Compare its
   exceptions, workpapers and findings with the team's. Log misses and false positives.
3. **Embed (6 months).** Standard PBC extracts per process, a tuned analytics library with
   the organisation's limits and calendars, templates in `reference/`, and training for
   auditors on reviewing agent output.
4. **Scale (12 months).** Continuous monitoring for the highest-risk tests, follow-up audits,
   and coverage of more auditable areas without more headcount.

## 5. Independence, ethics and guardrails

1. **Authorised scope only.** Every engagement is in the approved plan or authorised by the CAE. The army asks for this before starting.
2. **Read-only.** No changes to systems or data; no scanning or penetration testing (that needs a separate, authorised security engagement).
3. **Independence.** Internal audit owns the army's use for assurance; management can run its own copy for self-assessment, but not on the same engagement.
4. **No accusations.** Anomalies are not findings until investigated; fraud indicators go only to the people the policy designates; roles, not names, in reports.
5. **Privacy.** Personal data used only for matching, masked in outputs, kept in the project folder, handled under the DPDP Act, GDPR or local law.
6. **Human sign-off.** Workpapers are reviewed by an auditor; reports are signed by the CAE; this supports, and does not replace, professional judgement or statutory audit.
7. **Quality.** Scripts, seeds and file hashes make every test reproducible for the quality assurance and improvement programme and external assessors.

## 6. Measuring value

| Measure | How |
|---|---|
| Coverage | % of transactions tested (population vs sample) |
| Recoveries | Duplicate or erroneous payments confirmed and recovered |
| Risk reduction | SoD conflicts and leavers' access removed; high findings closed on time |
| Speed | Days from fieldwork start to draft report; audits completed per auditor per year |
| Quality | Review notes per workpaper; findings accepted by management; repeat findings |
| Continuous monitoring | Exceptions caught within the month instead of at the next audit |

**Worked example (illustrative):** a procure-to-pay audit on 186,000 payments finds 4.1 Cr of
possible duplicates; if 70% is recovered, that is 2.9 Cr in one engagement, before counting
the value of fixing the controls. Track recoveries confirmed, not exceptions found.

## 7. Maturity path

| Level | What it looks like |
|---|---|
| 1. Assisted | Analytics on request for individual audits |
| 2. Standard | Every engagement uses the planner, analytics library and reporter |
| 3. Continuous | Monthly monitoring of key risks with exception routing to owners |
| 4. Integrated assurance | Audit, risk and compliance share one risk and control library and data; management uses the same tests as self-assessment |

## 8. Pitfalls

1. Treating every exception as a finding: triage first.
2. Running analytics on data that does not reconcile to the ledger.
3. Copying agent findings into reports without auditor review.
4. Scope creep beyond the authorised engagement.
5. Weak handling of personal data in exception files.

## 9. Works with the other armies

- **Process Re-engineering Army:** fixes the processes behind repeated findings; audit retests.
- **Finance Agent Army:** the controller uses audit results; audit independently tests the controller's controls.
- **Consulting Agent Army:** strategic risks surfaced by audit become strategy questions.
- **SDLC Agent Army:** builds continuous-monitoring dashboards and automated controls.

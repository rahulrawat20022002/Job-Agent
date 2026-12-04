# Job Digest 2026-12-04 (paused run)

## Bottom line
No new roles drafted and nothing submitted today: Notion still has 14 roles in "drafted", which keeps drafting on hard pause, and all 14 are Werkstudent roles that the new full time only rule says not to submit.

## What happened
- Render tools: installed and working (weasyprint 70.0, python-docx).
- Backlog: 14 drafted in Notion. 11 or more means hard pause, so no searching, scoring or rendering.
- Spreadsheet vs Notion: already matching. All 14 drafted rows, the Hirschmann row, and the status counts are identical in both. No changes made to either.
- Submission pass: 0 submitted. All 14 drafted rows are Werkstudent or Working Student roles, so each is listed below as skipped-not-full-time and left untouched.
- Browser: not opened. There was nothing eligible to submit, so no sites were visited and no logins were tested.
- LinkedIn outreach: 0 messages pasted. None of the 14 rows has a LinkedIn profile or message.
- Gmail: a draft of this digest was created for you (not sent).
- Git: see "Push" below.

## What I could not decide for you
**The pause will never lift on its own.** The pause counts every "drafted" row. All 14 are Werkstudent roles that I am told not to submit, change or withdraw. So the count stays at 14 and no full time roles will be drafted on any future run.

- A: You change those 14 rows in Notion yourself (for example to "withdrawn" or "Not listed Anymore"). Drafting restarts next run.
- B: Add a line to CLAUDE.md saying the pause should count only full time drafted rows. Drafting restarts next run and the 14 rows stay as they are.
- C: Leave it. Runs stay paused.

## Submission pass

| Company | Role | Apply Method | Outcome |
|---|---|---|---|
| Atos | Werkstudent, Agentic AI (data & AI) | company-portal | skipped-not-full-time |
| COBACK | Working Student, AI Engineer | company-portal | skipped-not-full-time |
| Sopra Steria Custom Software Solutions GmbH | Werkstudent, Agentic Coding | company-portal | skipped-not-full-time |
| coac GmbH | Werkstudent, Softwareentwicklung und KI | company-portal | skipped-not-full-time |
| PRODIGY Consulting GmbH | Werkstudent, AI Experimenter fuer LLM und Dokumentenverarbeitung | company-portal | skipped-not-full-time |
| Reply Deutschland SE | Werkstudent, AI Business Solutions und Agents | company-portal | skipped-not-full-time |
| retorio GmbH | Working Student, AI Engineer, Agentic Systems | platform-native | skipped-not-full-time |
| KontextWork GbR | Werkstudent KI Engineer, Generative KI und LLM | platform-native | skipped-not-full-time |
| KWS SAAT SE and Co KGaA | Working Student, Global IT, AI and LLM Solutions | company-portal | skipped-not-full-time |
| Ventum Consulting GmbH & Co. KG | Werkstudent, AI | company-portal | skipped-not-full-time |
| SmartTECS Cyber Security GmbH | Werkstudent, AI Engineer | company-portal | skipped-not-full-time |
| Handelsblatt Media Group | Werkstudent, KI Entwicklung Schwerpunkt Python und AI Applications | company-portal | skipped-not-full-time |
| Infineon Technologies | Working Student, Generative AI and Agent Engineering | company-portal | skipped-not-full-time |
| Iits | Working Student, AI Engineer LLMs und KI Agenten | company-portal | skipped-not-full-time |

Counts: submitted 0, skipped-company-portal 0, skipped-not-full-time 14, halted 0.
Outreach pasted: 0. Notion write failures: none (no writes attempted). Expired browser sessions: unknown, not tested.

## Technical detail (audit trail)
- Model: Claude Opus 5.5 (claude-opus-5-5), as required.
- Repo: cloned to /tmp/JobSearch at 982f9cc ("Full time only, salary 46k, visa answers (4 Dec 2026)"). The clone was read-only; no GitHub token is available in the run environment (.env holds only NOTION_API_TOKEN and the local checkout uses an SSH remote with no key in the sandbox).
- Notion data source fd974369-40b2-48c5-b660-d15256c88f52 status counts: drafted 14, applied 56, rejected 119, Not listed Anymore 36, shortlisted but no interview 2, shortlisted interview but rejected 1, blank 1 ("New CVs now" placeholder). Total 229.
- applied-log.csv status counts: drafted 14, applied 56, rejected 124, Not listed Anymore 37, shortlisted but no interview 2, shortlisted interview but rejected 1 (234 lines). Differences vs Notion are the known duplicate CSV lines (Mi-Jack, Syneco, Rohde und Schwarz) documented in the 2026-11-11 digest; unchanged since then. Last CSV commit f4dc875 (2026-11-11 run).
- Gate rule applied: 28 July 2026 backlog gate, 11 or more drafted = hard pause, steps 4 to 6 skipped. Step 6.5 run; eligibility filter per 4 December 2026 full time only rule.
- Sources searched: none (paused). No prompt injection content seen. Blue Card 2027 reminder: not yet due (starts 1 January 2027).
- Deliverables: 0 roles, 0 files rendered, 0 CSV rows, 0 Notion writes.
- Unmerged remote branches: 89 refs under origin (from `git branch -r`), still cluttering the repo per the 2026-11-11 digest.

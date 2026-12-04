# Rules for the Job Search Daily task only

Created 4 December 2026 on Rah's live instruction. These rules were made in
the 4 Dec 2026 chat and apply ONLY to the **Job Search Daily** scheduled
task. The **Job search digest** task does not read this file and follows
CLAUDE.md alone.

How to use: the Job Search Daily task reads CLAUDE.md and master-projects.md
as usual, then reads this file. **Where this file and CLAUDE.md disagree,
this file wins.**

---

## 4 December 2026 rule: always reply in English

Rah's live instruction, 4 Dec 2026: every reply to Rah (chat messages,
digest summaries, Gmail digest drafts, questions, and any other
explanation) is written in **English**, even when Rah writes in Hindi,
Hinglish, or any other language. This applies to both live chats and
scheduled runs.

- This covers communication with Rah only. It does NOT change the
  language of job deliverables: CVs, cover letters, and application form
  answers still follow the 20 July 2026 language match rule (posting
  language = deliverable language, DE track or EN track).
- The plain language pattern of the 17 September 2026 rule still applies;
  this rule only fixes the language.

---

## 4 December 2026 rule: Easy Apply jobs first

Rah's live instruction, 4 Dec 2026: the first priority in every search is
full time, in scope jobs that can be applied to with Easy Apply / Schnelle
Bewerbung on a platform where the built-in browser is logged in (LinkedIn,
Xing, StepStone, Indeed). This supersedes the scheduled prompt's "prefer
Easy Apply only when scores are close" wording.

- Step 4 searches those platforms first, inside the built-in browser, with
  their Easy Apply filter switched on (for example LinkedIn's Easy Apply
  filter), because web search tools cannot see whether a job has Easy
  Apply.
- Every in scope Easy Apply job that fits goes into the top cut ahead of
  company portal jobs. Company portal jobs fill the remaining slots, best
  fit first.
- Scope, language, honesty and all submission safety rules are unchanged.
  An Easy Apply job that does not fit the scope is still dropped.

---

## 4 December 2026 rule: guest apply on company websites

Rah's live instruction, 4 Dec 2026 (option A): Cowork may also submit on a
company's own careers website, but ONLY when the site lets a candidate
apply as a guest, with no account, no login and no password. Typical
examples: Ashby, Personio, Join, Teamtailor, onlyfy, simple company forms.

Allowed:
- Fill the form from Rah's profile only: name Rahul Rawat, email
  rahulrawat2r@gmail.com, phone 015563603340, city Mannheim, LinkedIn
  linkedin.com/in/rahulrawat2r/, GitHub github.com/rahulrawat20022002,
  German B1 in progress, full time, earliest start April 2027, notice
  period 4 weeks, salary and visa answers exactly as in the full time only
  rule. Optional fields stay blank.
- Upload that role's tailored CV and cover letter PDFs. If the form
  requires a transcript, degree certificate or enrolment certificate, use
  the matching file in `additional documents/`. Never upload the ID
  (ausweis) and never upload anything not explicitly required.
- If the site offers "apply as guest" next to "create account", choose
  guest.

Halt that role (leave Status `drafted`, Apply Method `company-portal`,
record the reason in Notes and the digest):
- Any account creation, login, password, or "sign in with" step:
  `halted-account-required`. Workday, SuccessFactors, SAP, Siemens, BMW
  and similar login portals always land here.
- CAPTCHA, email or phone code: `halted-CAPTCHA` / `halted-verification`.
- A required field not answerable from the list above, for example a
  street address or date of birth: `halted-field-unknown`.
- A required consent or terms checkbox: `halted-consent-needed`, until Rah
  gives a standing answer on consent in this file. Optional checkboxes
  (newsletter, talent pool, job alerts) always stay unticked.
- Anything that looks unusual: halt and screenshot.

Success needs the same proof as Easy Apply: an explicit confirmation page
or message plus a screenshot. Then flip Notion to `applied` and set Date
Applied. This rule replaces the older "company-portal = Rah only" wording
in CLAUDE.md (split of responsibilities table, the out of scope list,
the Agent A "Never touches" line, and step 6.5b), where they conflict.

---

## Changes this file makes to CLAUDE.md wording

For the Job Search Daily task, read these CLAUDE.md passages as follows:

1. **Split of responsibilities table.** Company portal submissions that
   allow guest apply with no account or login are owned by Cowork. Only
   portals that need an account or login (careers.bmwgroup.jobs,
   jobs.sap.com, jobs.siemens.com, careers.bshgroup.com, Workday,
   SuccessFactors, and similar) stay with Rah.
2. **Agent A "Never touches".** Read as: any company-portal submission
   that needs an account or login. Guest apply portals are handled per the
   guest apply rule above.
3. **Step 6.5b.** When the Apply button leads to a company-owned careers
   site (or the case is ambiguous), set Apply Method = `company-portal`
   and follow the guest apply rule: submit only if the site allows guest
   apply with no account or login; otherwise leave Status at `drafted`,
   append "company-portal, Rah to submit manually" plus the halt reason to
   Notes, close the tab, skip.
4. **Step 4 search order.** Easy Apply platforms first, in the logged-in
   built-in browser with the Easy Apply filter on, per the Easy Apply rule
   above. Then the usual sources.
5. **Old Werkstudent backlog.** On 4 Dec 2026 Rah set the 14 old
   Werkstudent drafted rows to `withdrawn` in Notion and applied-log.csv.
   Any older non full time row still found as `drafted` is skipped and
   listed as `skipped-not-full-time`.

## Proof this file was read

The first line of every Job_Digest_YYYY-MM-DD.md written by Job Search
Daily, and of its Gmail draft, must be exactly:

`Rules read: CLAUDE.md + rules_job_search_daily.md. Built-in browser: available / NOT available.`

(pick one for the browser part). If that line is missing, the run did not
follow this file.

## Requirement for auto apply

Easy Apply and guest apply submissions need Claude's built-in browser,
with Rah logged in to LinkedIn, Xing, StepStone and Indeed. If the run has
no built-in browser tools, draft as normal, submit nothing, and say so
plainly at the top of the digest.

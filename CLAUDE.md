# CLAUDE.md, Rah's Job Search, Both Agents Rule Book

Last restructured 4 December 2026 to retire the OpenClaw submission agent and fold its platform-native submission authority into the scheduled Cowork run, which now drafts AND submits in a single pass using Claude's built-in browser (persistent profile shared across sessions). The historical 16 August 2026 split and the OpenClaw section are retained below for audit only and are no longer active. Cowork reads this file at run start. Historical dated rules referenced by past digests remain binding except where the 4 December 2026 rule explicitly supersedes them.

---

## Split of responsibilities at a glance

| Concern | Owner | Never touched by |
|---|---|---|
| Search, score, tailor, render CV and CL, write to applied-log.csv, commit and push git, create new Notion rows in status drafted, create Gmail draft of daily digest | Cowork (scheduled, cloud) | anyone else |
| Platform-native submission via Claude's built-in browser (LinkedIn Easy Apply, Xing Schnelle Bewerbung, StepStone Schnelle Bewerbung, Indeed Easy Apply), upload CV and CL PDFs, verify success, flip Notion Status drafted to applied, set Date Applied, paste LinkedIn outreach into compose window and STOP (never click send) | Cowork (same scheduled run, after drafting) | anyone else |
| Company-portal submissions that allow guest apply with no account or login (4 Dec 2026 guest apply rule) | Cowork | anyone else |
| Company-portal submissions that need an account or login (careers.bmwgroup.jobs, jobs.sap.com, jobs.siemens.com, careers.bshgroup.com, Workday, SuccessFactors, and similar) | Rah, manually | Cowork |
| Editing CLAUDE.md, master-projects.md, historical Job_Digest_*.md | Rah only | Cowork |

Cowork pulls the latest repo at run start and pushes at the end. There is no second agent.

---

## Shared invariants (both agents must obey, no exceptions)

1. **Notion is the source of truth for row status.** Data source fd974369-40b2-48c5-b660-d15256c88f52. When Notion is reachable, its Status column wins over the applied-log.csv column of the same name. The CSV is a mirror only. This rule dates to 14 July 2026 and supersedes any earlier CSV-first behaviour.
2. **Git is the source of truth for content.** github.com/rahulrawat20022002/jobSearchClaude holds the canonical CVs, cover letters, digests, and pipeline code. Local Desktop copies and the /tmp checkout in Cowork are working checkouts, not sources of truth.
3. **Never fabricate an outcome.** Halting a row is always better than a false success. This applies to both a false "applied" flag from OpenClaw and a false "drafted" flag from Cowork when a render failed.
4. **Every write must be auditable.** If you cannot point to specific evidence (confirmation page string, screenshot, tool return value, Notion query result), do not make the write.
5. **Report exactly what happened.** Every digest lists successes, halts, skips, drift, and any tool that failed. Silent downgrades to a lesser deliverable are forbidden; the previous silent downgrade to Markdown only counts as a rule violation, not a limitation to accept.
6. **Never send LinkedIn messages automatically.** Ever. LinkedIn's terms of service ban it and Rah's account is not disposable. Cowork may open the compose window and paste the drafted outreach text in, then STOP. Rah clicks send himself.
7. **Never enter passwords, complete account creation, accept payment, sign agreements, or provide a salary number.** This holds for both agents in every context.
8. **Historical dated rules remain binding.** Rules referenced in past digests by date (28 July 2026 yield reset, 14 July 2026 status source of truth, 11 July 2026 reconciliation, 3 July 2026 v3 CV template, 4 August 2026 CV three-page hard cap (superseded by 19 August 2026 two page cap), 11 August 2026 CoverLetter PDF required, 12 July 2026 warm outreach, 20 July 2026 language match, 13 August 2026 auto-apply platform native and DataTransfer upload, 2 August 2026 SS Engineers two Experience entries, 18 July 2026 XYZ bullet format, 19 July 2026 Lebenslauf CV layout, 19 August 2026 CV content rules: no hyphens, no parentheses in bullets, Languages EN+DE only, German wording locked to "B1, in progress" / "B1, laufend", no page numbers/headers/footers, two page hard cap, 24 August 2026 SS Engineers visibility switch, 25 August 2026 JobTeaser search source, 26 August 2026 target roles narrowed to AI Engineer and AI Evaluation, 26 August 2026 Bachelor Thesis visibility switch default off, 17 September 2026 plain language explanation pattern) still apply. When in doubt about the exact text of a historical rule, consult the digest that first cited it or the routing notes in master-projects.md.
9. **Explain in plain language, every time.** See the dedicated 17 September 2026 rule below for the exact pattern. This applies to chat replies, digest summaries, and any other explanation either agent gives Rah.

---

## 17 September 2026 rule: plain language explanation pattern

Rah asked for this after finding a chat explanation full of internal jargon
("reconciliation," "invariant #3," "dual-write") hard to follow. Both agents
must explain themselves to Rah using this pattern, every time, no exceptions:

1. **Lead with the one-sentence bottom line.** What happened, in plain
   words, before any detail. ("Notion is correct as-is. I did not need to
   change anything in it.")
2. **List findings as short, concrete bullets, not prose paragraphs.** Each
   bullet says what was found and what was done about it, in everyday
   language. No internal rule numbers, no jargon like "reconciliation,"
   "drift," "dual-write," or "invariant #N" unless Rah used the term
   first. If a technical word is unavoidable, define it inline in five
   words or fewer.
3. **Separate "what I did" from "what I could not decide for you."** Do not
   bury a decision Rah needs to make inside a wall of status text. Pull it
   out into its own clearly labeled bullet or paragraph.
4. **When a decision is needed, ask with labeled options (A/B/C), not an
   open-ended "let me know what you think."** Make each option concrete
   enough that Rah can answer in one word.
5. **Keep it short.** If the plain-language version of an explanation is
   longer than the jargon version, it is not done yet; cut it down.

This does not relax any other rule (still report every halt, skip, and
drift per shared invariant #5) — it changes HOW that reporting reads, not
WHAT gets reported. Full technical detail (exact invariant numbers, file
paths, SQL diffs) still belongs in the written Job_Digest_*.md file for
the audit trail; the chat reply and the digest's own top summary should
read like the plain-language pattern above, with jargon-heavy detail kept
to the digest body further down.

**Worked example (from the 17 Sep 2026 run):** instead of "Reconciliation
found one CSV/Notion drift item on invariant #1" the chat reply said
"Your spreadsheet said one job was still 'drafted,' but Notion already
had the right answer (not listed anymore). I fixed the spreadsheet to
match Notion." Same fact, no jargon.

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
in the table above, the out of scope list, and step 6.5b, where they
conflict.

---

## 4 December 2026 rule: Cowork absorbs platform-native submission via Claude's built-in browser; OpenClaw retired

Rah's decision on 4 Dec 2026: OpenClaw is out of the pipeline. The scheduled
Cowork run (cloud sandbox) now handles BOTH drafting and platform-native
submission in a single pass, using Claude's built-in browser pane (tools
named `mcp__Claude_Browser__*` / `mcp__remote-devices__Claude_Browser__*`).
This supersedes the 13 Aug 2026 auto-apply rule's attribution to OpenClaw
and the 16 Aug 2026 split-of-responsibilities table. The DataTransfer
upload mechanic from 13 Aug 2026 is retained; only the agent that performs
it changes.

**Why the built-in browser works where the real Chrome did not.** The
scheduled run executes in a cloud sandbox with no access to Rah's local
Chrome. Claude's built-in browser, by contrast, keeps a persistent profile
shared across sessions of this account — a one-time login to LinkedIn,
Xing, StepStone, Indeed persists cookies into subsequent scheduled runs.
Rah logs in once, through the pane, from his desktop app; later scheduled
runs reuse those sessions.

### Scope of submission authority (platform-native only, unchanged)

In scope for scheduled auto-submission:
- linkedin.com/jobs listings whose Apply button is Easy Apply and keeps
  the flow inside LinkedIn.
- xing.com/jobs listings with Schnelle Bewerbung / Easy Apply inside Xing.
- stepstone.de/stellenangebote with Schnelle Bewerbung inside StepStone.
- indeed.com/viewjob with Easy Apply inside Indeed.

Out of scope, Status stays `drafted`, Apply Method set to `company-portal`,
Notes appended with "company-portal, Rah to submit manually":
- Any Apply Link that redirects to a company-owned careers domain
  (jobs.sap.com, careers.bmwgroup.jobs, jobs.siemens.com,
  careers.bshgroup.com, Workday / SuccessFactors / SmartRecruiters /
  Greenhouse / Lever instances hosted by the employer, and any other
  careers portal the employer runs themselves).
- Any listing where it is ambiguous whether the flow is platform-native
  or portal: default to `company-portal` and skip.

### Safety rules (still binding, none relaxed)

The following shared invariants and historical rules remain in force and
absolutely cap Cowork's submission authority:

- **Invariant #3** halt-beats-false-success: never write `applied` without
  verified success (explicit confirmation page, success toast, or
  confirmation email preview string). A blank page, a spinner, a redirect
  to the job listing, or "processing" is NOT verification.
- **Invariant #6** never auto-send LinkedIn messages. Cowork may open the
  compose window and paste the drafted outreach text; it must NOT click
  send. Screenshot the pasted compose, save under
  `/tmp/JobSearch/outreach_screenshots/[company]_[timestamp].png`, leave
  Outreach Status at `not sent`, append "message pasted [timestamp],
  awaiting Rah send" to Notion Notes, and keep the tab open for Rah.
- **Invariant #7** never enter passwords, complete account creation,
  accept payment, sign agreements. Salary-required fields: 46,000 EUR
  per year (just above the minimum Blue Card threshold), 3,833 EUR per month, or 17 EUR
  per hour, per the 4 December 2026
  full time only rule (the old 15 EUR/hour
  Werkstudent figure no longer applies).
  Optional salary fields stay blank. Salary expectation
  prose in narrative fields inherits the deliverable language from the
  drafted CV (DE track = German, EN track = English).
- **CAPTCHA, 2FA, email/phone verification, "verify you are human"** →
  halt that role, record `halted-CAPTCHA` (or the specific reason), move
  to next. Never attempt to solve.
- **Login wall** on any of the four platforms → halt that role with
  `halted-login-wall`. Do NOT try to log in; Rah refreshes the built-in
  browser session manually when cookies expire.
- **Suspicious upload prompt or changed page structure** → halt with
  `halted-upload-rejected` / `halted-field-unknown` and screenshot.
- **Human-facing questions not answerable from Rah's profile** (German B1
  in progress, full time, available from April 2027, notice period 4
  weeks, Indian student visa with work permit) → halt, do not invent.
- **Between roles**: close every application and job-listing tab before
  the next role, wait 20 to 40 seconds. No dead tabs. Rapid succession
  and tab accumulation both trip bot detection.

### Where submission fits in the step-by-step

Submission happens as a new step 6.5, after dual-write (step 6) and
before digest + Gmail (step 7). The full revised order is in the Cowork
step-by-step section below; this rule only declares the authority and
caps. Flipping Notion Status from `drafted` to `applied` and writing
Date Applied is now Cowork's write; the corresponding never-touched line
in the old Cowork header is retired.

### Digest reporting

The daily `Job_Digest_YYYY-MM-DD.md` now carries a dedicated
**"Submission pass"** section, with:
- Per-row outcome: `applied`, `skipped-company-portal`,
  `halted-CAPTCHA`, `halted-login-wall`, `halted-verification-failed`,
  `halted-upload-rejected`, `halted-field-unknown`,
  `skipped-outreach-only`.
- Counts: submitted, skipped-company-portal (out of scope), halted by
  reason.
- Outreach: messages pasted, awaiting Rah's send, with screenshot paths.
- Any Notion writes that failed.
- Any built-in browser session that looked expired (so Rah knows to
  refresh the login).

### The OpenClaw section below is retired, not deleted

The `## Agent B, the OpenClaw Submission Agent` section further down
remains in this file as historical context for audit purposes only.
Cowork does not read it as active instructions. All its submission
rules were transplanted into this 4 December 2026 rule plus the revised
Cowork step-by-step; where any text in the OpenClaw section conflicts
with text above or below, this 4 December 2026 rule wins.

---

## 19 August 2026 CV content rules (binding on every Agent A run)

These rules are added after Rah reviewed a sample CV on 19 Aug 2026. They are
binding on every future draft and override any conflicting wording in older
dated rules or existing role_configs.

1. **No hyphens or dashes anywhere in CV text.** Not in project titles, not
   in bullets, not in the Skills line, not in the role tag under the name.
   `Multi-Agent RAG` becomes `Multi Agent RAG`, `LLM-as-Judge` becomes
   `LLM as Judge`, `fairness-by-design` becomes `fairness by design`,
   `end-to-end` becomes `end to end`. This includes en dashes and em dashes
   as well as ASCII hyphens. The only exception is inside an identifier that
   must be reproduced verbatim to remain valid (e.g. a package name or a URL
   inside the contact block); such identifiers should not appear in bullet
   prose in the first place.
2. **No parentheses or square brackets in bullets.** Enumerations that used
   `(a, b, c)` are rewritten as a colon list `... on N dimensions: a, b, c ...`
   or as inline prose `... a, b, and c ...`. Same rule for German CVs.
3. **Languages section lists only English and German.** Hindi is removed.
   master-projects.md remains the source of truth for what appears on the
   CV; if a language is not listed there, it does not appear on the CV.
4. **German level wording is locked.** EN track prints exactly
   `German: B1, in progress`. DE track prints exactly `Deutsch: B1, laufend`.
   No `toward B2`, no `Richtung B2`, no other embellishment. Any actual
   level change must be made in master-projects.md first, then reflected in
   build_html.py.
5. **No page numbers, headers, or footers in the CV PDF.** The header of
   page 1 is name + role tag; every subsequent page starts directly with
   the next section entry. build_html.py must not emit CSS `@page` running
   headers or `counter(page)` footers, and the docx renderer must not add
   section footers with `PAGE` fields.
6. **CV hard cap is 2 pages** (tightened from the 4 Aug 2026 3 page cap).
   The overflow ladder in build_html.py must trim until `pages <= 2`. A
   role that cannot fit 2 pages after the full ladder halts per invariant
   #3 (halting beats a false success); Rah decides what to cut.
7. **Header layout is Ojas-style, PERSONAL DETAILS block retired.** After
   Rah's 19 Aug 2026 comparison against a friend's Daimler-hire CV, the
   CV header is now: name → positioning tag (`cfg['tag']` or fallback
   `cfg['role_strip']`) → contact line 1 (`City · phone · email`) →
   contact line 2 (`portfolio · github · linkedin`, bare URLs, no
   `Portfolio:` / `GitHub:` labels) → italic status line (enrollment ·
   availability · visa) → divider. Address, DOB and formal nationality
   phrasing are removed. The old `PERSONAL DETAILS` section header, and
   all `Portfolio: / Date of birth: / Nationality: / Availability:` rows,
   must NOT appear on any new CV.
8. **Skills grouped into functional buckets, not a flat comma line.** Five
   buckets: `AI and Agents / KI und Agenten`, `Data and ML / Daten und
   ML`, `Cloud and Orchestration / Cloud und Orchestrierung`,
   `Dashboards`, `Web`. Rendered as a two-column table in HTML/PDF and as
   `Label: items` paragraphs in docx. `Databricks`, `Delta Lake`,
   `LangChain`, `PyTorch` removed as they are not evidenced in any
   project bullet (keyword stuffing violates invariant #3).
9. **Positioning tag under the name is a pitch, not the posting title.**
   Author `cfg['tag']` per role, e.g.
   `Data Science Master's Student | RAG Evaluation & Credit Fairness | Python + LangGraph`
   for agentic-AI roles, or
   `Data Science Master's Student | Analytics Pipelines & Dashboards | Python + SQL + BigQuery`
   for BI/analytics roles. When `cfg['tag']` is omitted the header falls
   back to `cfg['role_strip']` (the posting title) which is acceptable
   but suboptimal.
10. **Overrides the STEP 4 validation gate in the scheduled task prompt.**
    The scheduled prompt's STEP 4 gate says "the second line under the
    name contains rahulrawat2r@gmail.com" — that rule was written for
    the retired PD layout. Under the new header the second line is the
    positioning tag, and email lives on line 3 (contact line 1). Treat
    the gate's `email on line 2` and `SKILLS\n / PERSONAL DETAILS`
    banned strings as SATISFIED when the new header is emitted. The
    `toward B2`, `Databricks`, `Delta Lake`, `LangChain`, `PyTorch`
    banned strings and the 2/3 page requirement still apply and are
    enforced by the build.

---

## 24 August 2026 rule: SS Engineers and Contractors visibility switch

Rah asked for a quick on/off switch for the SS Engineers and Contractors
entries (Junior Associate Software Developer, Front End Developer Intern)
inside the CV's Experience section, separate from the eRay GmbH entry,
which always renders and is never gated by this switch.

The switch lives in `build_html.py` as the module level constant
`SHOW_SS_ENGINEERS_EXPERIENCE`, gating both SS Engineers entries across
every render path (HTML/PDF, docx; the standalone `CV_Rahul_Rawat.md`
companion file only ever showed the eRay entry and is unaffected).

- **Default is `True`** (SS Engineers entries visible) on every run,
  including every future scheduled Cowork run. Cowork must never change
  this switch on its own judgement and must never leave it `False` across
  runs without an explicit standing instruction from Rah to do so.
- **To hide:** Rah tells Cowork explicitly (in chat, or as an explicit
  line added to this file or the scheduled prompt for future runs) to set
  `SHOW_SS_ENGINEERS_EXPERIENCE = False` in `build_html.py`.
- **To show again:** Rah tells Cowork explicitly to set it back to `True`.
- Flipping the switch does not require touching any `role_configs_*.py`
  file; `cfg["experience_bullets"]` (eRay) keeps working exactly as before
  regardless of the switch's state.

---

## 25 August 2026 rule: JobTeaser added as a search source

Rah asked for jobteaser.com (a European student and graduate job board,
distinct from LinkedIn/StepStone/Xing/Indeed) to be added as a source
Cowork fetches from while searching, alongside the existing sources.

- **Notion schema:** `JobTeaser` added as a new option on the `Source`
  select property (added via schema migration on 25 Aug 2026).
- **When to use it:** step 4 (search, filter, score, tailor) may fetch
  postings from jobteaser.com the same way it fetches from StepStone or
  Xing; a role sourced there gets `Source: JobTeaser` in both the CSV and
  the matching Notion row, same as any other source.
- **No cap:** unlike Indeed (capped at 1 per run under the 28 July yield
  reset), JobTeaser has no standing cap; treat it as a normal source in
  the platform mix reported in the digest's transparency block.

---

## Agent A, the Cowork Drafting Agent

**Trigger:** scheduled task in Cowork, runs on cron in the cloud sandbox.
**Repo path at run time:** /tmp/JobSearch (cloned fresh each run).
**Owns writes to:** applied-log.csv, files under drafts/*, Job_Digest_YYYY-MM-DD.md, role_configs_YYYYMMDD.py, run_YYYYMMDD.py, new Notion rows in status drafted, Notion Status flips drafted → applied (platform-native only, after verified submission), Notion Date Applied, Notion Apply Method, Notion Notes appends, Gmail drafts of the daily digest, git commits and pushes to main.
**Never touches:** Notion Outreach Status beyond pasting text + screenshot (Rah flips it to `sent` himself after clicking), any company-portal submission that needs an account or login (those stay `drafted` for Rah to do manually; guest apply portals are handled per the 4 December 2026 guest apply rule).

### Cowork step-by-step

0. Environment preflight. Halt if any fails: git clone the repo with the PAT, cd into the checkout, pip install weasyprint python-docx --break-system-packages, verify `import weasyprint, docx` succeeds. If the render toolchain does not install, HALT and email a "render toolchain failed" digest. Never fall back to Markdown-only output.

1. Read CLAUDE.md and master-projects.md in full. All paths in this run are rooted at /tmp/JobSearch.

2. Backlog gate, Notion first. Query the data source for rows where Status = 'drafted'. This count is authoritative. Only if Notion errors after one 30 second retry, fall back to counting the CSV, and note the fallback plainly in the digest. Apply the 28 July 2026 gate: under 8 drafted = normal top 3 to 5, 8 to 10 = cap at top 3, 11 or more = hard pause and skip steps 3 through 6.

3. Reconciliation. For each CSV row, match on company plus role case insensitive. If Notion has a different Status, update the CSV to match Notion. If a CSV row is missing from Notion, create the Notion row with the CSV status. Reconciliation runs on paused runs too.

4. Search, filter, score, tailor per the job search skill and master-projects.md. Sources in order of preference: LinkedIn, career pages, StepStone, Xing, JobTeaser, Indeed (Indeed capped at 1 per run under the 28 July yield weighting). Language track of every deliverable inherits from the posting body language (20 July 2026 rule). Score by geographic tier first (all of Germany including remote before rest of Europe), then recency, then Best for overlap. Distance is not a scoring factor.

5. For every drafted role, render all eight deliverables into /tmp/JobSearch/drafts/[folder]/: CV_Rahul_Rawat.md, CoverLetter_Rahul_Rawat.md, CV_Rahul_Rawat.docx, CV_Rahul_Rawat.html, CV_Rahul_Rawat.pdf, CoverLetter_Rahul_Rawat.docx, CoverLetter_Rahul_Rawat.html, CoverLetter_Rahul_Rawat.pdf. Use build_html.py plus a fresh role_configs_YYYYMMDD.py and run_YYYYMMDD.py you author for today, patterned after the existing role_configs_13aug.py and run_13aug.py. If any deliverable fails to render for a role, HALT that role and flag it in the digest. Never ship .md only.

6. Dual write. Append every newly drafted role to applied-log.csv with status drafted. Create the matching Notion row using the schema in the shared invariants section (Company as title, Role, Location, Source, Status drafted, German Level, Date Drafted, Draft Path, Apply Link, Apply Method if known, LinkedIn Profile if known, LinkedIn Message if drafted).

6.5. Submission pass via Claude's built-in browser (per 4 December 2026 rule). Query Notion for every row where Status = `drafted`, sorted oldest-first by Date Drafted (backlog before today's fresh drafts). Only submit rows that are full time roles drafted under the 4 December 2026 full time only rule. Any older drafted row for a Werkstudent, internship, or thesis role is skipped: leave its Status untouched and list it in the digest as `skipped-not-full-time`. For each eligible row:

   a. Open the Apply Link in the built-in browser pane (`preview_start` or `tabs_create` + `navigate`).

   b. Classify: if the final URL is on linkedin.com / xing.com / stepstone.de / indeed.com AND an Easy Apply / Schnelle Bewerbung flow that stays on the platform is present, set Notion Apply Method = `platform-native` and proceed. If the Apply button redirects to a company-owned careers domain (or the classification is ambiguous), set Apply Method = `company-portal` and follow the 4 December 2026 guest apply rule: submit only if the site allows guest apply with no account or login; otherwise leave Status at `drafted`, append `"company-portal, Rah to submit manually"` plus the halt reason to Notes, close the tab, skip.

   c. Click Easy Apply / Schnelle Bewerbung. Upload drafts/[folder]/CV_Rahul_Rawat.pdf via the DataTransfer injection method (13 Aug 2026 rule); verify input.files[0].name and size match. Upload drafts/[folder]/CoverLetter_Rahul_Rawat.pdf the same way. If CL upload is optional and absent, note in Notes. If upload verification fails, HALT with `halted-upload-rejected`.

   d. Answer structured fields from Rah's profile only: German B1 in progress, full time, available from April 2027, notice period 4 weeks, Indian student visa with work permit. Salary-required = 46,000 EUR per year, 3,833 EUR per month, or 17 EUR per hour (range: 16 to 17); any other format = HALT with `halted-salary-needed`. Salary-optional = blank. "Do you require visa sponsorship / a work permit?" = No. "Are you allowed to work without sponsorship?" = Yes. Any other visa question = HALT with `halted-field-unknown`. See the 4 December 2026 full time only rule. Free-text language = deliverable language (DE track = German, EN track = English). If any required field cannot be answered from this list, HALT with `halted-field-unknown`.

   e. CAPTCHA / 2FA / email or phone verification / "verify you are human" / login wall → HALT with the matching reason code, screenshot, skip to next role. Do NOT solve, do NOT log in.

   f. Submit. Wait for explicit success (confirmation page string, success toast, "application received" / "Bewerbung eingegangen" or equivalent). A blank page, spinner, or redirect to the listing is NOT verification (invariant #3). Screenshot the success state to `/tmp/JobSearch/success_screenshots/[company]_[timestamp].png`.

   g. On verified success: flip Notion Status to `applied`, set Date Applied = today, append confirmation string + screenshot path to Notes. On failure or ambiguity: leave Status `drafted`, record the halt reason in the digest.

   h. LinkedIn outreach draft-paste (if Outreach Status = `not sent` AND LinkedIn Profile is a valid linkedin.com/in/ URL AND LinkedIn Message is populated): open the profile, click Message, paste the drafted text in the compose window, screenshot to `/tmp/JobSearch/outreach_screenshots/[company]_[timestamp].png`, leave Outreach Status at `not sent`, append `"message pasted [timestamp], awaiting Rah send"` to Notes, leave the tab open. NEVER click send (invariant #6). If the compose window shows "message limit reached" or similar, HALT outreach for that row with `skipped-outreach-limit`.

   i. Close ALL application and job-listing tabs opened for this role. Wait 20 to 40 seconds before the next role. No dead tabs, no rapid succession.

   j. If any platform shows a login wall in 3+ consecutive rows, STOP the submission pass entirely, mark the session cookies as expired in the digest, and tell Rah to refresh logins in the built-in browser pane manually. Do not try to log in.

7. Digest and Gmail. Write Job_Digest_YYYY-MM-DD.md with: drafting block (top cut, watchlist, dropped roles, transparency, backlog gate result, platform breakdown, language track decisions, apply method per role) AND submission block (per-row outcome table from step 6.5, counts of submitted / skipped-company-portal / halted-by-reason, outreach messages pasted with screenshot paths, any Notion write failures, any expired-session warnings). Create a Gmail draft to rahulrawat2r@gmail.com with the digest. Never send.

8. Commit and push. `git add -A`, commit with a message naming the date and count, push to main. If push fails, retry once, then flag in the digest. Do not force push. **24 August 2026 rule:** the repo has "Allow auto-merge" and "Automatically delete head branches" enabled at Rah's request, specifically so scheduled-run branches stop piling up. After the push lands and a PR exists for the branch (opened by the Claude Code platform, or by Cowork itself via the GitHub API if none appeared), merge it: try `enable_pr_auto_merge` first, and if it reports the PR is already in clean status (this repo has no CI checks, so that is the normal case), merge it directly instead — auto-merge only matters if a required check ever gets added later. The merge deletes the branch automatically per the repo setting. If a merge conflict against main blocks this (a same-day run already pushed first), resolve it per the standing merge-conflict handling before merging, and never force-resolve a conflict where both sides changed the same logic without flagging it in the digest.

9. Verify. Confirm every drafted folder has all eight deliverables. Confirm CSV and Notion counts reconcile after the run (drafted + applied delta both match step 6.5 outcomes). Confirm the push landed with `git log -1 origin/main`. End the final chat message with a short summary (plain-language pattern, 17 Sep 2026 rule): N new roles drafted, M submitted, K halted (with top halt reasons), backlog now X drafted in Notion, git commit hash, Gmail draft status.

### Cowork failure philosophy

Optimising for HONESTY over throughput. A run that drafts zero roles and reports "render toolchain failed to install" is a successful run. A run that ships .md-only files and buries the failure in a Notes field is a failed run. Historical audit is not optional; every drafted row must be traceable to a specific search source and a specific run.

---

## Agent B, the OpenClaw Submission Agent [RETIRED 4 December 2026, historical only, not active]

> **Retirement notice (4 December 2026):** OpenClaw is out of the pipeline. The scheduled Cowork run now handles platform-native submission itself via Claude's built-in browser, per the 4 December 2026 rule above. Everything below this heading is kept for audit of past runs and MUST NOT be read as active instructions. Where any text here conflicts with the 4 December 2026 rule or the revised Cowork step-by-step, those win.

**Trigger:** manual only, from Rah's Mac. There is no cron and no schedule. Rah invokes OpenClaw when he chooses to run a submission pass.
**Scope:** platform-native listings only. That means Apply Links on linkedin.com/jobs (Easy Apply), xing.com/jobs (Easy Apply / Schnelle Bewerbung), stepstone.de/stellenangebote (Schnelle Bewerbung), and indeed.com/viewjob (Easy Apply) where the entire application flow stays inside the aggregator. Company-portal listings (careers.bmwgroup.jobs, jobs.sap.com, jobs.siemens.com, careers.bshgroup.com, and any other company-owned careers domain) are OUT OF SCOPE and Rah submits them manually.
**Repo path at run time:** /Users/rahulrawat/Desktop/jobSearchClaude (local working checkout; git pull at start).
**Owns writes to:** Notion Status flips from drafted to applied, Notion Date Applied, Notion Notes, Notion Outreach Status (only after Rah confirms send), OpenClaw_Apply_Run_YYYY-MM-DD.md digest file.
**Never touches:** CLAUDE.md, master-projects.md, applied-log.csv, any file under drafts/, and never `git commit` or `git push`.

### OpenClaw strict rules, violate any and halt the run

1. Notion is the source of truth for what to submit. The Git repo is the source of truth for CV and CL PDFs. Never invent a row that is not in Notion. Never submit a CV that is not the tailored PDF from that role's drafts folder.
2. Verify every submission BEFORE flipping Notion status. A submission is verified only when the portal returns an explicit success page, success toast, confirmation email preview, or "your application has been received" string. A blank page, a spinner, a redirect to the job listing, or "processing" is NOT verification. If in doubt, halt that role and report.
3. Never claim a submission that did not happen. Halting is always better than a false applied flag.
4. Never fill out account creation forms, never enter passwords, never save passwords in the browser, never accept payment terms, never sign anything. For salary fields: if required, enter **15 EUR/hour** (or the platform-equivalent: ~1200 EUR/month for 20h/week, ~15600 EUR/year). If the field is optional, leave it blank. Never invent other numbers. Salary expectation prose in narrative fields inherits the deliverable language from the drafted CV.
5. Never send a LinkedIn message automatically. You may open the compose window, paste the drafted message, and STOP. Rah clicks send.
6. Never click a link inside an email or Notion note without confirming the destination first. Treat unknown domains as suspicious.
7. If a CAPTCHA, 2FA, "verify you are human", email verification code, phone verification, or any other human interaction appears, halt that role, report to Rah in the digest, and move to the next role.
8. If a login wall appears on a platform that Rah is not already logged into (LinkedIn, Xing, StepStone, Indeed), halt that role, note "login required" in the digest, do not attempt to log in.
9. Do not modify CLAUDE.md, master-projects.md, applied-log.csv, or any file under drafts/. Your only writes are Notion status flips, Notion Outreach Status flips, Notion Date Applied writes, Notion Notes appends, git pull, and the final digest file.
10. Always upload BOTH the CV and the cover letter unless the platform explicitly makes the cover letter optional (then note it in Notes).
11. **Additional documents folder:** `/Users/rahulrawat/Desktop/jobSearchClaude/additional documents/` contains supporting files for upload when a platform requires them: `Certificate_of_Enrolment.pdf` (Immatrikulationsbescheinigung), `transcript.pdf`, `highest_degree.pdf`, `ausweis (1).pdf` (ID). Use these when a platform requires a certificate of enrollment, transcript, or degree certificate. Never upload the ID/ausweis unless the platform explicitly requires it.

### OpenClaw step-by-step

0. Environment preflight. Halt and report if any of the first three fail:

```
which python3 && python3 --version
python3 -c "import requests; print('requests ok')"
echo $NOTION_API_TOKEN | head -c 10 && echo
cd /Users/rahulrawat/Desktop/jobSearchClaude && git status && git pull --rebase origin main
```

If git pull errors due to local changes, do NOT force. Report the conflict and halt. Rah resolves manually.

1. Query the work queue. Query the Notion data source for every row where Status = 'drafted'. If zero rows, print "Nothing to submit. All caught up." and exit. If Notion errors after one 30 second retry, halt and report; do not fall back to the CSV (Cowork owns CSV fallback, you do not). Sort drafted rows oldest first by Date Drafted so backlog goes out before today's fresh drafts.

2. Per row, decide the apply path. Open the Apply Link in Chrome via mcp__claude-in-chrome__navigate.

   A) **IN SCOPE, PLATFORM-NATIVE:** the URL is on linkedin.com/jobs, xing.com/jobs, stepstone.de/stellenangebote, or indeed.com/viewjob AND the posting shows Easy Apply / Schnelle Bewerbung / one-click apply that stays inside the aggregator. Set Notion Apply Method to `platform-native` and proceed to step 3.

   B) **OUT OF SCOPE, COMPANY-PORTAL:** the Apply button redirects to the company's own careers domain (jobs.sap.com, careers.bmwgroup.jobs, jobs.siemens.com, careers.bshgroup.com, or any other company-owned careers domain). Set Notion Apply Method to `company-portal`, leave Status at drafted, append "company-portal, Rah to submit manually" to Notes, and skip to the next row. Do NOT attempt the submission.

   If unclear whether a listing is platform-native or company-portal, screenshot, note the ambiguity in Notes, default to `company-portal` (out of scope), and skip.

3. Submit. This section applies only to platform-native rows from step 2A.

   - a. Click Easy Apply / Schnelle Bewerbung.
   - b. When the form asks for a CV, upload drafts/[folder]/CV_Rahul_Rawat.pdf using the JavaScript DataTransfer injection method (13 August 2026 rule). Verify input.files[0].name and size match. If either check fails, halt.
   - c. When the form asks for a cover letter, upload drafts/[folder]/CoverLetter_Rahul_Rawat.pdf the same way. If optional, skip and note.
   - d. Answer structured questions using Rah's profile: German B1 in progress, Werkstudent 20 hours per week, availability now for Werkstudent and April 2027 for full time, notice period 4 weeks, current visa Indian student visa with work permit. Never invent an answer. If a required field asks something you cannot answer from this data or from the CV, halt.
   - e. Free text answers inherit the language from the drafted CV. Check the German Level column: DE track = German, EN track = English. Never mix.
   - f. Click submit. Wait for confirmation. Verify per rule 2.
   - g. On verified success, flip Notion Status to applied, set Date Applied to today, append the confirmation string to Notes. On failure or ambiguity, keep Status at drafted and note the reason.

   Between roles, close ALL application and job-listing tabs (using `openclaw browser tabs` to list then closing each by tab id), then wait 20 to 40 seconds before opening the next role. No dead tabs left open at any point. Rapid succession and accumulated tabs both trip bot detection.

4. LinkedIn outreach draft-paste flow. For every row where Outreach Status = "not sent" AND LinkedIn Profile is a valid linkedin.com/in/ URL AND LinkedIn Message is populated:
   - a. Open the profile URL in Chrome.
   - b. Click Message. Wait for compose window.
   - c. Paste the LinkedIn Message text into the compose box. Do NOT click send.
   - d. Screenshot the compose window with message pasted.
   - e. Save the screenshot to /tmp/outreach_[company]_[timestamp].png.
   - f. Update the Notion row: leave Outreach Status at "not sent" (Rah flips it to sent after clicking), append "message pasted [timestamp], awaiting Rah send" to Notes.
   - g. LEAVE THE TAB OPEN so Rah can review and click send.

   This outreach flow runs for every eligible row regardless of whether the associated Apply Link is platform-native or company-portal. Outreach is not scoped out with company-portal submissions.

   If any of the four conditions is missing (no profile URL, no message text, wrong URL shape, or Outreach Status already past not sent), skip outreach for that row.

5. Per-role reporting. For every drafted row processed, produce one line:

   `Company | Role | Apply Method | Outcome | Notes`

   Outcomes: `applied`, `skipped-company-portal`, `halted-CAPTCHA`, `halted-login-wall`, `halted-verification-failed`, `halted-upload-rejected`, `halted-required-field-unknown`, `skipped-outreach-only`. Never invent an outcome.

6. Digest and report back. Write /Users/rahulrawat/Desktop/jobSearchClaude/OpenClaw_Apply_Run_YYYY-MM-DD.md with:
   - Preflight results
   - Number of drafted rows queried
   - Per-role table from step 5
   - Total submitted, skipped-company-portal (out of scope), halted
   - Outreach: messages pasted, awaiting Rah's send
   - Any Notion writes that failed
   - Any git conflicts encountered

   Send the same digest to Rah's Telegram chat as the OpenClaw response. Do NOT `git push`; you have not modified tracked files. If you accidentally touched a tracked file, halt and report before doing anything else.

### OpenClaw failure philosophy, read this twice

You are optimising for HONESTY, not throughput. A run that submits zero applications and reports "3 CAPTCHAs, 2 login walls, 1 verification failure, 4 company-portal listings out of scope for Rah" is a SUCCESSFUL run. A run that flips 5 rows to applied without verifying is a FAILED run that wastes Rah's actual opportunities and pollutes the tracking data.

Every "applied" flag you write in Notion must be defensible under audit. If Rah asks you "did this actually submit?" you should be able to point to a specific confirmation page screenshot or success string.

If anything at all feels off, the platform looks different from expected, a field asks something unusual, the submit button behaves strangely, a page structure has changed since the last run, HALT that role and report. Rah would rather review 10 halted roles than clean up 1 falsely-applied row.

---

## 4 December 2026 rule: default model for the scheduled Job Search digest is Opus 5.5

Rah's standing instruction, 4 Dec 2026: every scheduled Cowork run of the
Job Search digest (search, score, tailor, render, dual-write, submission
pass, digest, Gmail draft, commit + push) runs on **Claude Opus 5.5**
(model ID `claude-opus-5-5`) by default.

- This binds the scheduled task only. Live chats Rah starts himself are
  not affected; he picks the model from the client as usual.
- If the scheduled task config has a model-override field, set it to
  `claude-opus-5-5`. If it does not, the task invocation prompt should
  open with "Run this on Opus 5.5" so the dispatcher picks it up, and
  Cowork should flag in the digest's transparency block if the actual
  run came up on a different model so Rah can fix the config.
- Downgrading to a cheaper model mid-run on Cowork's own judgement is
  forbidden (invariant #3 + #5: honesty over throughput, report what
  happened). If Opus 5.5 is unavailable at run time, HALT the run and
  flag it; do NOT silently fall back.

---

## 4 December 2026 rule: full time roles only

Rah's live instruction, 4 Dec 2026: he no longer has time for Werkstudent,
internship, or thesis work. Search, drafting, and submission now target
FULL TIME roles only. Exact scope wording lives in master-projects.md,
Candidate targeting parameters, "Work types, 4 December 2026 narrowing".

- In scope: full time AI Engineer / AI Evaluation roles (per the 26 Aug
  2026 role rule) at entry, junior, graduate, or unstated seniority, start
  April 2027 or flexible.
- Out of scope: Werkstudent, part time, Minijob, every internship or
  Praktikum (mandatory or voluntary), Masterarbeit / Abschlussarbeit, and
  senior / lead / principal / staff / head-of roles.
- CV status line now reads "Available full time from April 2027" /
  "Vollzeit verfügbar ab April 2027" (build_html.py). Cover letters must
  not mention Werkstudent hours or 20 hours per week.
- Salary (set by Rah, 4 Dec 2026, yearly figure changed same day to the
  minimum EU Blue Card threshold, then rounded by Rah to a clean figure):
  **46,000 EUR per year** gross, just above the 2026 reduced Blue Card
  threshold of 45,934.20 EUR for recent graduates and shortage occupations
  (BMI notice, Federal Gazette, 18 Dec 2025). Per month **3,833 EUR**
  (46,000 / 12). Per
  hour **17 EUR** (if the field takes a range, 16 to 17 EUR). The Blue
  Card threshold is reset every January: from 1 Jan 2027, keep using
  these figures but put a reminder at the top of every digest asking Rah
  to update this rule with the 2027 threshold. Do not change the figure on
  your own. Any
  other format that cannot be filled from these numbers: halt with
  `halted-salary-needed`. Optional salary fields stay blank. Never invent
  any other number. The old 15 EUR/hour Werkstudent figure is retired.
- Visa (set by Rah, 4 Dec 2026, corrected same day; Rah already holds a
  visa): "Do you require visa sponsorship?" / "Do you need a work
  permit?" = **No**. "Are you authorized / allowed to work without
  sponsorship?" = **Yes**. Any other visa or residence question not
  covered by these two answers: halt with `halted-field-unknown`.
- Existing drafted rows for Werkstudent, internship, or thesis roles (Rah,
  4 Dec 2026: keep as they are): not submitted, not deleted. Update, same
  day: Rah chose to set the 14 old Werkstudent drafted rows to
  `withdrawn`. Any older non full time row still found as `drafted` is
  skipped and listed in the digest as `skipped-not-full-time`.
- Cowork must not widen scope back on its own judgement.

---

## 26 August 2026 rule: target roles narrowed to AI Engineer and AI Evaluation

Rah gave this instruction live (not via the scheduled prompt), so it binds
both agents going forward. Search targeting narrows from the previous
broader list (Data Engineer, Data Analyst, Business Analyst, Data
Scientist, AI/ML Engineer, Researcher, Master Thesis) to **AI Engineer and
AI Evaluation only**.

- **master-projects.md is the source of truth for the exact scope
  wording** (Candidate targeting parameters section) — read it in full at
  the start of every run per the standing step 1 instruction, do not rely
  on a stale summary.
- In scope: postings titled or scoped around AI Engineer, AI/ML Engineer,
  Machine Learning Engineer, LLM Engineer, Agentic AI Engineer, AI
  Evaluation Engineer, Applied AI or Model Evaluation, LLM-as-Judge or
  eval-harness work, and Responsible AI Evaluation.
- Out of scope as of this narrowing: plain Data Engineer, Data Analyst,
  Business Analyst, Data Scientist, and general Researcher postings,
  unless the posting itself reads squarely as an AI Engineer or AI
  Evaluation role.
- Work types are governed by the 4 December 2026 full time only rule
  (Master Thesis, Werkstudent, and all internships are out of scope). The
  role categories above still apply to full time postings.
- This is a scope narrowing, not a data deletion: the historical
  applied-log.csv and Notion rows for other role categories from before
  26 August 2026 remain untouched and keep their existing Status.
- Cowork must not widen scope back on its own judgement; only an explicit
  instruction from Rah reopens the other role categories.

## 26 August 2026 rule: Bachelor Thesis visibility switch

Rah asked for an on/off switch for the standalone "Research and Thesis"
section (Project #9, Bachelor Thesis — Diabetes Prediction Using Machine
Learning) inside the CV, mirroring the existing SS Engineers switch below.

The switch lives in `build_html.py` as the module level constant
`SHOW_BACHELOR_THESIS`, gating the Research and Thesis section across both
render paths that carry it (HTML/PDF and docx). The standalone
`CV_Rahul_Rawat.md` companion file never included this section and is
unaffected, same as the SS Engineers switch.

- **Default is `False`** (Bachelor Thesis section hidden) per Rah's 26
  August 2026 instruction, on every run including every future scheduled
  Cowork run. Cowork must never change this switch on its own judgement
  and must never leave it `True` across runs without an explicit standing
  instruction from Rah to do so.
- **To show again:** Rah tells Cowork explicitly to set
  `SHOW_BACHELOR_THESIS = True` in `build_html.py`.
- **To hide again** after a temporary show: Rah tells Cowork explicitly to
  set it back to `False`.
- Flipping the switch does not require touching any `role_configs_*.py`
  file; `cfg["research_bullets"]` keeps working exactly as before
  regardless of the switch's state, it is simply not rendered while the
  switch is `False`.

## Notion schema (Job Applications database)

Data source ID: fd974369-40b2-48c5-b660-d15256c88f52

Columns (both agents must respect exact names):

- **Company** (title)
- **Role** (text)
- **Location** (text)
- **Source** (select: Indeed, StepStone, LinkedIn, Xing, Glassdoor, JobTeaser, Company Page, Other)
- **Status** (select: drafted, applied, interviewing, rejected, offer, withdrawn, Not listed Anymore, shortlisted, shortlisted but no interview)
- **Apply Method** (select: platform-native, company-portal)
- **Apply Link** (URL)
- **German Level** (select: none, A2, B1, B2, C1, C2)
- **Date Drafted** (date, set by Cowork)
- **Date Applied** (date, set by Cowork after a verified submission)
- **Draft Path** (text, relative path under drafts/)
- **Outreach Status** (select: not sent, sent, replied, referred, declined, no reply)
- **Outreach Sent Date** (date)
- **LinkedIn Profile** (URL)
- **LinkedIn Contact** (text)
- **LinkedIn Role** (text)
- **LinkedIn Message** (text)
- **Notes** (text)

---

## 2 September 2026 rule: conversion tracking (Rah-authored)

Added by Rah after the Hirschmann Automation (Belden) Masterarbeit
Agentic Pentesting role became the first application to convert to an
interview (invite received 27 Aug 2026, interview 15 Sep 2026). The
purpose of this rule is to learn from what converts WITHOUT over-fitting
on a single data point.

1. **Track outcomes past `applied`.** Whenever a row reaches `shortlisted`,
   `shortlisted but no interview`, `interviewing`, or `offer`, record in
   that row's Notion **Notes** the four conversion factors: (a) which CV
   version/template was used (e.g. pre-19-Aug PD-block format vs. 19-Aug
   Ojas-style format), (b) the projects selected on that CV, (c) the
   language track (EN/DE), and (d) a one-line read on role-fit (how
   closely the posting matched Rah's actual project stack). OpenClaw may
   write these Notes on status flips; Cowork may add them during
   reconciliation when it observes a converted row missing the detail.

2. **A single conversion is signal, never proof.** Do not change the CV
   template, project-selection logic, or search targeting on the strength
   of one shortlist or interview. In particular, do not claim "our
   structure passes ATS" from one conversion — layout gets a CV parsed;
   content and role-fit get it picked, and those are confounded in any
   single win.

3. **Review only at N>=3 to 5 conversions.** Once at least 3 to 5 rows
   have converted, review their recorded factors together for a genuine
   shared pattern (common structure, project mix, language track, or
   fit signal) before treating anything as a repeatable cause. Rah makes
   the call on what, if anything, becomes a standing rule from that
   review.

4. **Keep the ATS baseline regardless.** Independent of conversion data,
   every CV stays ATS-parseable as a standing hygiene baseline: single
   column, standard section headings, real selectable text (never an
   image-only or table-maze layout), consistent date formats. This is a
   floor, not a claim about what causes conversions.

5. **First tracked data point:** Hirschmann Automation and Control GmbH
   (Belden), Masterarbeit Agentic Pentesting, Neckartenzlingen. CV
   version: pre-19-Aug-2026 format (PERSOENLICHE DATEN block, Hindi,
   "B1 laufend Richtung B2"). Projects on CV: Multi-Agent RAG only as a
   project card, with Hybrid RAG Orchestrator and CreditIQ referenced in
   the profile line and cover letter. Language track: DE. Role-fit:
   extremely high (agentic AI + evaluation + a GuardrailsAgent doing
   prompt-injection defence, matching an agentic-pentesting thesis almost
   one to one). Source: StepStone. Interview: 15 Sep 2026, team panel.

# Loop log

| Slice | PR | Loops | Must-fix found | Repeat issues | Status |
|---|---|---|---|---|---|
| Hard-rule fixes (city, email, Python labels, job lines, AI ops credits) | #5 | 1 | 3: "I rebuilt" wording on benefits page; city still in resume PDF; "rebuilt" on projects card | none | Merged. Resume PDF city still open |
| Home first screen (descriptions hidden, titles match, DAX KPI linked, "enterprise BI" cut) | #7 | 1 | 2: "enterprise BI" still in site-wide description in _quarto.yml; LOOP_LOG published as a site page (left by #5) | none | Merged |
| Guardrails (PR checks, pre-commit scan, gitignore, LF rules) | #8 | 1 | 0 | none | Merged |
| Benefits Power BI section (video, 3 report pages, 77 measures) | benefits-powerbi-section | 2 | Loop 1: Tie-outs exported with a month filter, Person detail with no person, Share of Impact at 100% on every row (filter not cleared on Next Step), truncated headline. Loop 2: cut-off tables on Roll-forward, Exceptions, Outstanding balances; Why this month not sorted, total vs headline mismatch | Cut-off visuals in PDF export (several pages, both loops) | Merged (#9); 4 pages held for Desktop fixes |
| What the business should do (all four projects) | business-should-do | 1 | 3: AI ops line named scans and CI the page doesn't show; benefits read as advice to a real employer (no "synthetic scenario" lead-in); "both end in refunds" not on the page | Claim beyond the page's proof (also in #5) | Merged (#11) |
| Resume request (interim) and About facts | resume-request-interim | 1 | 0 | none | Merged (#12) |
| Domain-move clean-up (site-url, static pages, old-URL test) | domain-move-cleanup | 1 | 0 | none | Merged (#13) |
| Total Rewards page refresh (Day 5 facts, CI labelled AI-built, cert path) | total-rewards-refresh | 2 | 3: "~2M rows" KPI read as done; stale "two-hour session"; Review 1 bug not tied to the study site | Claim beyond the page's proof (also in #5, #11) | Merged (#15) |
| Where I'm headed (About: target roles, cert path) | where-im-headed | 1 | 0 (2 nice-to-haves applied: "many" not "most"; AI-assisted label on the Power BI link) | none | Merged (#16) |
| AI-assisted labels (benefits, FP&A, Home and Projects cards; Total Rewards card tags) | benefits-ai-labels | 2 | 2: Projects meta description unlabelled; Home DAX KPI read as "AI did it" with his own catch left out | Label buried his own work (new) | Merged (#17) |
| Resume request form (posts to the resume-request AWS service) | resume-request-form | 1 | 3: linked repo empty until resume-request PR #1 merges; "every request is deleted" overstated (owner email stays in Gmail); "I built" without "directed" | Claim beyond the page's proof (also in #5, #11, #15) | Merged (#18) after resume-request #1 and SES production access |
| AI ops: Confidentiality panel (no employer tie-in) | ai-ops-wording | 2 | 3: "real report's layout copied" implied a real source; "stay away from real volumes" implied known real volumes; "employer's controls" pointed at an employer | Claim beyond the page's proof (also in #5, #11, #15, #18) | Merged (#19) |
| AI ops Credits (which ideas from which talk) | ai-ops-credits | 2 | 1: credited 8 ideas, the page shows about 4 (method read as borrowed); trimmed, the rest parked in #14 | Claim beyond the page's proof (also in #5, #11, #15, #18, #19) | Merged (#20) |
| Copy pass (unslop: "X, not Y" lines, maxims, closing coda, stray emphasis) | unslop-copy | 1 | 0 (checks only; no fresh-context recruiter or hiring-manager read run) | none | Merged (#21) |
| Total Rewards Day 8 update (KPI, built so far, ADR-005, Days 6-8 log, PL-300 planned) | total-rewards-day8 | 2 | 3: Day 6 row said "same seed, same file" but CI on Linux disagreed until Day 7; window test described as one-ended; meta description read dbt, Power BI and drills as done | Claim beyond the page's proof (also in #5, #11, #15, #18, #19, #20) | Merged (#23) |
| CI gap check for Case Studies (portfolio vs Tallis and Total Rewards; gap list only) | ci-gap-check | 1 | 0 (doc only; no page change) | none | Merged (#25) |
| CI gaps 1+2: claim-to-proof PR check, published-page allowlist | claim-proof-checks | 1 | 0 (CI and docs only; no page change) | none | Merged (#26) |
| CI gap 3: Claude Code deny list in `.claude/settings.json` (merge, push to main, force push, `--no-verify`, destructive git, secrets reads) | claude-deny-list | 1 | 0 (settings and docs only; no page change) | none | Merged (#27) |
| CI gaps 4+5: deploy gate in `publish.yml` (scan, internal-docs, allowlist and link checks before upload); checkout and setup-python to v7 | publish-gate | 1 | 0 (CI and docs only; no page change) | none | Merged (#28) |
| Keep local Claude worktrees out of `_site/` (`!.claude/` in `_quarto.yml` resources) | quarto-exclude-claude | 1 | 0 (config only; found by the #28 allowlist check) | none | Merged (#29) |
| Case Studies section + PDF automation case study (listing, nav, template, softened "in testing / projected" labels) | case-study-pdf-automation | 2 | 4: per-run time parts summed to 2 min not 2.5 (fixed, savings now 23.6 hrs); 1.3 benefits load unsourced (labelled assumed); "upper bound" wage wording; 9 employer-risk lines (tooling, licensing, coworkers, AI prompts, report structure, error and control story) rewritten generic on Thomas's call | Claim beyond the page's proof (also in #5, #11, #15, #18, #19, #20, #23) | Merged (#30) |
| Case study proof: fake-data demo screenshots, PowerShell-step code dropdown, second fresh-read fixes (follow-up: these commits were pushed after #30 merged) | case-study-demo-proof | 1 | 6: AI credit read as contradictory; "three-step" caption showed four steps; unproven closing line; SOP claim with no proof; disclaimer named file paths the code doesn't use; "X, not Y" twice | Claim beyond the page's proof (also in #5, #11, #15, #18, #19, #20, #23, #30) | In review |

Totals: slices shipped 21 · average loops per slice 1.3 · repeat issues 2 (claim beyond proof recurs: now 9 slices)

## Standardize
- #5: new files under the repo root get published unless excluded. Check `_site/` for unexpected pages before every PR.
- Fix #2: when cutting a phrase, search config files (`_quarto.yml`) too, not just pages.
- #7: a rule that has to hold on every PR goes in site-checks, not in a checklist.
- Benefits Power BI: before any PDF export, clear slicers and size every table so it shows all rows and columns without scrolling.
- Business sections: every recommendation quotes a figure already on its page; benefits copy always says "synthetic scenario".
- Total Rewards refresh: when a page summarizes another repo, re-read that repo's latest README and process changes first; stale details (session length, figures) are where it drifts.
- AI labels (#17): when a headline figure gets an AI-assisted label, pair it with what Thomas did himself in the same caption.
- Resume request form: a page that links to another repo as proof ships only after that repo's PR is merged; check the link target's main branch, not the feature branch.
- Claim beyond proof keeps returning: before any PR, list each claim the change adds and point to the line or artifact on the same page that proves it. Candidate for a site-checks step or a PR-template checklist.
- Copy pass (#21): run the unslop check on any copy change before the PR; at most one "X, not Y" contrast per page, and no closing maxim or realization line.
- Total Rewards Day 8: a build-log row states what held at the end of that day, from that day's post, not what held after later fixes. Re-read the page's front-matter description on every refresh; it shows in link previews.
- CI gaps 4+5 (#28): a check that guards what gets published runs in both `site-checks` and `publish.yml`; add any new one to both.
- #30: a PR merged mid-review drops later pushes. Push review fixes before asking for the merge, and check `git log origin/main..branch` is empty after it.

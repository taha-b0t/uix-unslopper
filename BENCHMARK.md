# Benchmark

Two real briefs, four methods, one rubric. Built 2026-11-28. Every page is a single self-contained HTML file with inline CSS, produced by an independent builder agent that saw only its own method text and the brief. Judging was blind: judges received anonymized folders and never learned which method produced which file.

## The briefs

- **Brief A (clinic):** French landing page for a dental clinic in Marrakech. Facts given: cleaning 300 DH, implants from 4500 DH, booking on WhatsApp, the doctor answers messages herself, open Mon-Sat 9:00-19:00, patients book from their phone in the evening.
- **Brief B (dashboard):** English analytics dashboard for a solo data engineer tracking 14 nightly pipelines. Facts given: runs start 02:00, a failure must show the failing step and a log excerpt, first check at 07:30 with coffee, export is CSV.

## The four methods

1. **No guidance.** A plain build request.
2. **Anti-default only.** Name the default a typical AI would ship, move away from it for project reasons, avoid the generic AI finish, prefer concrete copy. No formal rules, tokens or checklists.
3. **Rule-stack only.** A professional workflow: analyze, generate a design system, apply a priority rule stack (accessibility, touch, performance, responsive, typography and tokens, forms, navigation, charts), finish with a checklist. No anti-default step, no anchors, no auditor.
4. **uix-unslopper.** This skill.

## Scoring

100 points, per `references/rubric.md`. Objective part (40) is the auditor score scaled. Judged part (60) is blind: specificity 20, usability coverage 20, system completeness 10, copy concreteness 10. Any open auditor FAIL caps the total at 59.

## Round 1 results (skill v1, auditor v2 scoring)

The auditor was itself fixed during this round (see below), and all files were re-scored with the corrected auditor before judging.

| Brief | Method | Auditor /100 | Judged /60 | Total /100 |
|---|---|---|---|---|
| A clinic | No guidance | 61 | 39 | 59 (capped, raw 63) |
| A clinic | Anti-default only | 67 | 45 | 59 (capped, raw 72) |
| A clinic | Rule-stack only | 100 | 44 | 84 |
| A clinic | **uix-unslopper v1** | **100** | **58** | **98** |
| B dashboard | No guidance | 7 | 40 | 43 |
| B dashboard | Anti-default only | 87 | 45 | 59 (capped, raw 80) |
| B dashboard | Rule-stack only | 100 | 39 | 79 |
| B dashboard | **uix-unslopper v1** | **100** | **54** | **94** |

Averages: uix-unslopper v1 **96**, rule-stack only 81.5, anti-default only 59 capped (75.8 raw), no guidance 51 (53 raw).

What the evidence showed:

- Anti-default alone produced the most distinctive losing pages: real specificity (45 judged on both briefs, second best), killed by missing basics. No focus styles anywhere, contrast failures on its signature colors, no token system.
- Rule-stack alone produced the most correct losing pages: perfect auditor scores, but generic structure. The dashboard judge called it "the most generic structure" of the four and caught a team word ("before standup") on a solo user's product.
- The baseline dashboard scored 7/100 with the auditor: nine contrast failures and no focus style, under a perfectly normal-looking SaaS design.

## The failure that made v2

The Brief B judge gave all four methods exactly 15/20 on usability, for the same reason: **nobody shipped the unhappy states.** No loading, empty or all-clear state was visible in any page, including this skill's. A method that only designs the happy path is half a method, whatever its score.

Skill v2 therefore adds:

- **Step 7, ship the unhappy states**: empty/first-run, error/failure in full, all-clear, and a loading skeleton for async surfaces, delivered as visible parts of the work.
- **Copy cross-check against the hand anchor**: every label read as the real user, in their place, at their hour. Team words on a solo product are slop.

## Auditor fixes made during the benchmark

The first auditor version had three defects, all found by testing it against the benchmark pages:

1. It resolved only one hop of CSS variables, so a proper three-layer token system read as "0 contrast pairs checked" and passed vacuously. V2 resolves chains of any depth, and treats zero checked pairs as a failed audit.
2. It paired text with the page background when a section's background lived on a parent element or a co-occurring class, inventing failures on honest pages (one baseline page read 0/100). V2 pairs text with the surface it actually sits on, using the stylesheet and a light DOM pass, and checks gradients against their worst stop.
3. It counted text symbols such as checkmarks as emoji. V2 counts pictographs only.

## Round 2 results (skill v2)

Same briefs, fresh builders, current skill. Auditor scores and blind judged scores:

| Brief | Auditor /100 | Judged /60 | Total /100 | Round 1 total |
|---|---|---|---|---|
| A clinic | 100 | 56 | 96 | 98 |
| B dashboard | 100 | 57 | 97 | 94 |

Both v2 pages ship all unhappy states visibly (clinic: open, closed, fully booked, first-visit, loading skeleton, WhatsApp-failed states; dashboard: failure in full, all-clear, empty/first-run, loading skeleton), which is the exact 5-point block every method lost on the dashboard brief in round 1. The dashboard's usability sub-score rose from 15/20 to 20/20. The clinic's round 2 total (96) sits within judge noise of its round 1 total (98, different judge); the version average rose from 96 to 96.5, and v2 is the shipped version because it is the one that covers the states.

## Honest limits

- Two briefs, one builder per method per brief, one judge per brief. This is a strong signal, not a proof about all possible work. The claim made here is narrow: on these briefs, under this rubric, the combined method beat each of its parents alone and beat no guidance, twice, and v2 fixed the one weakness the judges found in v1.
- The auditor checks declared styles, not rendered pixels. A page can pass it and still look wrong; the skill's own screenshot and stranger tests exist for that.
- Judges were AI agents applying a written rubric blind. Their evidence notes are kept with the test files.

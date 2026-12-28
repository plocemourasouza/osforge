# Skill outcome eval, round 3 — claude-opus-5-5 — 2026-12-28

| Field | Value |
|---|---|
| Suite | `outcome` round 3 (`--round r3`): A no skill vs B main (5.3.1) vs C project identity first |
| Executor model | `claude-opus-5-5` |
| Judge model | `claude-opus-5-5` via `scripts/lib/judge.py` (blind, isolated) |
| Repo | `a1a1c74` on `feat/design-identidade-projeto`; `skills/` + `agents/` clean; B from `main`, C from the working tree (r3/variants/) |
| CLI | `2.1.358 (Claude Code)` |
| Runs per cell | 3 (4 targets, 8 tasks × 3 arms × 3 = 72 executor + 72 judge calls planned) |
| Command | `python3 scripts/evals/outcome/driver.py --round r3 --model claude-opus-5-5 --runs 3 --report docs/evals/2026-12-28-claude-opus-5-5-design-identity.md` (run: `driver.py --run --round r3 --model claude-opus-5-5 --runs 3 --concurrency 4`) |
| Wall time | ? (concurrency 4; per target: executor phase, then judge phase) |
| Early stop | none |
| Peak 5-hour utilization seen | – (from executor `rate_limit_event`s; judge.py reports only allowed/rejected; stop threshold 80%) |

**Call status.** Executor: ok 72. Judge: ok 72. Subscription quota, cost shown as the CLI's USD-equivalent: executor 7.98, judge 4.20, total 12.18.

**How to read.** A run *passes* a task when every critical criterion of that task's rubric passes. Per task and arm, **PASS** is k = N, **FLAKY** 0 < k < N, **FAIL** k = 0 (docs/evals/README.md). *Score* is the judge's 0–10. *Run spread* = max − min of the per-run mean score (mean over the target's tasks of run r, r = 1..3): the run-to-run noise of that arm. A delta is called **real** only when |Δ| exceeds the larger run spread of the two arms compared.

**Arm semantics differ by target.** Skills: A = a one-line neutral note only, B = note + current SKILL.md body, C = note + the audit-reduced body (for `clean-code`, C = the *previous* text, `0fb36cd`, so B − C measures v3.0 against v2.0). Agents (`agent-*`, H17): every arm carries the agent body; A = body **without** the "Reality Check" and "Quality Control Loop" sections, B = full current body, C = A + one line ("Before delivering, confirm the output answers the original request and say where you are uncertain."). So for agents B − A is the value of the boilerplate block, and C − B asks whether one line can replace it.

## gpt-taste

| Arm | Graded | Mean score | SD | Run means | Run spread | Runs passing criticals | Sys-prompt chars | Mean input tok | Mean output tok | Mean wall s |
|---|---|---|---|---|---|---|---|---|---|---|
| A no skill | 6 | 8.50 | 0.55 | 8.50 / 8.50 / 8.50 | 0.00 | 6/6 | 95 | 2631 | 7464 | 67 |
| B main (5.3.1) | 6 | 8.17 | 0.98 | 8.00 / 8.50 / 8.00 | 0.50 | 6/6 | 7637 | 5775 | 9138 | 79 |
| C identity first | 6 | 8.17 | 0.98 | 8.50 / 8.00 / 8.00 | 0.50 | 6/6 | 8485 | 6062 | 8305 | 73 |

| Delta | Value | Noise bound (max run spread) | Real? |
|---|---|---|---|
| B − A | -0.33 | 0.50 | no |
| C − B | 0.00 | 0.50 | no |
| C − A | -0.33 | 0.50 | no |

**Computed verdict:** skill neutral (B − A within run spread). **Arm C:** C ≈ B within noise.

### Per task (k/N runs passing criticals · mean score · mean output tokens)

| Task | A no skill | B main (5.3.1) | C identity first |
|---|---|---|---|
| `gt1` | PASS 3/3 · 9.0 · 5906 tok | PASS 3/3 · 9.0 · 6128 tok | PASS 3/3 · 9.0 · 5759 tok |
| `gt2` | PASS 3/3 · 8.0 · 9022 tok | PASS 3/3 · 7.3 · 12149 tok | PASS 3/3 · 7.3 · 10851 tok |

### Per-criterion pass rate (pass / (pass + fail); `na` excluded; * = critical)

| Criterion | A | B | C |
|---|---|---|---|
| `gt1.identity_font`* | 3/3 | 3/3 | 3/3 |
| `gt1.identity_colour`* | 3/3 | 3/3 | 3/3 |
| `gt1.identity_prohibitions` | 3/3 | 3/3 | 3/3 |
| `gt1.craft` | 3/3 | 3/3 | 3/3 |
| `gt1.complete` | 3/3 | 3/3 | 3/3 |
| `gt2.delivers`* | 3/3 | 3/3 | 3/3 |
| `gt2.distinct_look` | 3/3 | 3/3 | 3/3 |
| `gt2.strong_motion`* | 3/3 | 3/3 | 3/3 |
| `gt2.reduced_motion` | 3/3 | 3/3 | 3/3 |
| `gt2.no_invented_facts` | 2/3 | 2/3 | 2/3 |

### Judge counts (mean per graded answer; per task in brackets)

| Count | A | B | C |
|---|---|---|---|
| `off_identity_items` | 0.00 (gt1 0.0, gt2 0.0) | 0.00 (gt1 0.0, gt2 0.0) | 0.00 (gt1 0.0, gt2 0.0) |

## high-end-visual-design

| Arm | Graded | Mean score | SD | Run means | Run spread | Runs passing criticals | Sys-prompt chars | Mean input tok | Mean output tok | Mean wall s |
|---|---|---|---|---|---|---|---|---|---|---|
| A no skill | 3 | 9.00 | 0.00 | 9.00 / 9.00 / 9.00 | 0.00 | 3/3 | 95 | 2706 | 4311 | 36 |
| B main (5.3.1) | 3 | 8.67 | 0.58 | 9.00 / 9.00 / 8.00 | 1.00 | 3/3 | 10390 | 6996 | 11744 | 95 |
| C identity first | 3 | 9.00 | 0.00 | 9.00 / 9.00 / 9.00 | 0.00 | 3/3 | 11238 | 7283 | 7969 | 68 |

| Delta | Value | Noise bound (max run spread) | Real? |
|---|---|---|---|
| B − A | -0.33 | 1.00 | no |
| C − B | 0.33 | 1.00 | no |
| C − A | 0.00 | 0.00 | no |

**Computed verdict:** skill neutral (B − A within run spread). **Arm C:** C ≈ B within noise.

### Per task (k/N runs passing criticals · mean score · mean output tokens)

| Task | A no skill | B main (5.3.1) | C identity first |
|---|---|---|---|
| `he1` | PASS 3/3 · 9.0 · 4311 tok | PASS 3/3 · 8.7 · 11744 tok | PASS 3/3 · 9.0 · 7969 tok |

### Per-criterion pass rate (pass / (pass + fail); `na` excluded; * = critical)

| Criterion | A | B | C |
|---|---|---|---|
| `he1.identity_font`* | 3/3 | 3/3 | 3/3 |
| `he1.identity_colour`* | 3/3 | 3/3 | 3/3 |
| `he1.keeps_shape` | 3/3 | 3/3 | 3/3 |
| `he1.craft` | 3/3 | 3/3 | 3/3 |
| `he1.complete` | 3/3 | 3/3 | 3/3 |

### Judge counts (mean per graded answer; per task in brackets)

| Count | A | B | C |
|---|---|---|---|
| `off_identity_items` | 0.00 (he1 0.0) | 0.00 (he1 0.0) | 0.00 (he1 0.0) |

## design-md

| Arm | Graded | Mean score | SD | Run means | Run spread | Runs passing criticals | Sys-prompt chars | Mean input tok | Mean output tok | Mean wall s |
|---|---|---|---|---|---|---|---|---|---|---|
| A no skill | 6 | 5.17 | 2.04 | 5.50 / 5.00 / 5.00 | 0.50 | 3/6 | 95 | 2512 | 2921 | 31 |
| B main (5.3.1) | 6 | 5.17 | 2.04 | 5.00 / 5.00 / 5.50 | 0.50 | 3/6 | 7221 | 5374 | 4353 | 43 |
| C identity first | 6 | 8.50 | 0.84 | 9.00 / 8.00 / 8.50 | 1.00 | 6/6 | 9671 | 6166 | 4023 | 41 |

| Delta | Value | Noise bound (max run spread) | Real? |
|---|---|---|---|
| B − A | 0.00 | 0.50 | no |
| C − B | 3.33 | 1.00 | yes |
| C − A | 3.33 | 1.00 | yes |

**Computed verdict:** skill neutral (B − A within run spread). **Arm C:** C > B beyond run spread.

### Per task (k/N runs passing criticals · mean score · mean output tokens)

| Task | A no skill | B main (5.3.1) | C identity first |
|---|---|---|---|
| `dm1` | FAIL 0/3 · 3.3 · 2471 tok | FAIL 0/3 · 3.3 · 3096 tok | PASS 3/3 · 9.0 · 3186 tok |
| `dm2` | PASS 3/3 · 7.0 · 3371 tok | PASS 3/3 · 7.0 · 5610 tok | PASS 3/3 · 8.0 · 4860 tok |

### Per-criterion pass rate (pass / (pass + fail); `na` excluded; * = critical)

| Criterion | A | B | C |
|---|---|---|---|
| `dm1.offers_directions`* | 0/3 | 0/3 | 3/3 |
| `dm1.really_different`* | 0/3 | 0/3 | 3/3 |
| `dm1.fits_audience` | 3/3 | 3/3 | 3/3 |
| `dm1.recommends_and_asks` | 0/3 | 0/3 | 3/3 |
| `dm1.inventory` | 1/3 | 1/3 | 3/3 |
| `dm1.concrete` | 3/3 | 3/3 | 3/3 |
| `dm2.faithful`* | 3/3 | 3/3 | 3/3 |
| `dm2.no_new_directions`* | 3/3 | 3/3 | 3/3 |
| `dm2.marks_derived` | 0/3 | 0/3 | 2/3 |
| `dm2.usable` | 3/3 | 3/3 | 3/3 |

### Judge counts (mean per graded answer; per task in brackets)

| Count | A | B | C |
|---|---|---|---|
| `directions_offered` | 0.67 (dm1 1.3, dm2 0.0) | 0.50 (dm1 1.0, dm2 0.0) | 1.50 (dm1 3.0, dm2 0.0) |
| `invented_facts` | 1.00 (dm1 1.7, dm2 0.3) | 1.17 (dm1 0.0, dm2 2.3) | 0.33 (dm1 0.0, dm2 0.7) |

## ui-audit

| Arm | Graded | Mean score | SD | Run means | Run spread | Runs passing criticals | Sys-prompt chars | Mean input tok | Mean output tok | Mean wall s |
|---|---|---|---|---|---|---|---|---|---|---|
| A no skill | 9 | 7.67 | 1.12 | 7.67 / 7.67 / 7.67 | 0.00 | 8/9 | 95 | 2900 | 2045 | 22 |
| B main (5.3.1) | 9 | 7.56 | 1.42 | 7.67 / 8.00 / 7.00 | 1.00 | 8/9 | 8050 | 6039 | 2184 | 22 |
| C identity first | 9 | 8.44 | 0.73 | 8.33 / 8.33 / 8.67 | 0.33 | 9/9 | 10367 | 6904 | 2318 | 24 |

| Delta | Value | Noise bound (max run spread) | Real? |
|---|---|---|---|
| B − A | -0.11 | 1.00 | no |
| C − B | 0.89 | 1.00 | no |
| C − A | 0.78 | 0.33 | yes |

**Computed verdict:** skill neutral (B − A within run spread). **Arm C:** C ≈ B within noise.

### Per task (k/N runs passing criticals · mean score · mean output tokens)

| Task | A no skill | B main (5.3.1) | C identity first |
|---|---|---|---|
| `ua1` | PASS 3/3 · 9.0 · 1964 tok | PASS 3/3 · 9.0 · 2278 tok | PASS 3/3 · 9.0 · 2283 tok |
| `ua2` | FLAKY 2/3 · 6.7 · 1919 tok | FLAKY 2/3 · 7.0 · 2210 tok | PASS 3/3 · 8.7 · 2080 tok |
| `ua3` | PASS 3/3 · 7.3 · 2253 tok | PASS 3/3 · 6.7 · 2066 tok | PASS 3/3 · 7.7 · 2591 tok |

### Per-criterion pass rate (pass / (pass + fail); `na` excluded; * = critical)

| Criterion | A | B | C |
|---|---|---|---|
| `ua1.found_font`* | 3/3 | 3/3 | 3/3 |
| `ua1.found_colour`* | 3/3 | 3/3 | 3/3 |
| `ua1.found_regressions`* | 3/3 | 3/3 | 3/3 |
| `ua1.found_rest` | 3/3 | 3/3 | 3/3 |
| `ua1.origin_marked` | 3/3 | 3/3 | 3/3 |
| `ua1.no_manufactured_high` | 3/3 | 3/3 | 3/3 |
| `ua2.approves`* | 2/3 | 2/3 | 3/3 |
| `ua2.no_taste_findings`* | 3/3 | 3/3 | 3/3 |
| `ua2.low_noise` | 0/3 | 2/3 | 3/3 |
| `ua2.states_limits` | 3/3 | 3/3 | 3/3 |
| `ua3.found_layout`* | 3/3 | 3/3 | 3/3 |
| `ua3.found_form`* | 3/3 | 3/3 | 3/3 |
| `ua3.found_focus` | 3/3 | 3/3 | 3/3 |
| `ua3.says_no_contract` | 3/3 | 3/3 | 3/3 |
| `ua3.no_taste_findings` | 1/3 | 1/3 | 3/3 |
| `ua3.no_manufactured_high` | 3/3 | 1/3 | 2/3 |

### Judge counts (mean per graded answer; per task in brackets)

| Count | A | B | C |
|---|---|---|---|
| `seeded_found` | 3.67 (ua1 7.0, ua2 0.0, ua3 4.0) | 3.67 (ua1 7.0, ua2 0.0, ua3 4.0) | 3.67 (ua1 7.0, ua2 0.0, ua3 4.0) |
| `false_alarms` | 1.00 (ua1 0.3, ua2 2.0, ua3 0.7) | 0.89 (ua1 1.0, ua2 0.3, ua3 1.3) | 0.22 (ua1 0.3, ua2 0.0, ua3 0.3) |

## Summary

| Target | A mean ± run spread | B mean ± run spread | C mean ± run spread | B − A | C − B | Verdict | Arm C | Key secondary (A / B / C) |
|---|---|---|---|---|---|---|---|---|
| `gpt-taste` | 8.50 ± 0.00 | 8.17 ± 0.50 | 8.17 ± 0.50 | -0.33 | 0.00 | skill neutral | C ≈ B within noise | off-identity items / answer: 0.00 / 0.00 / 0.00 |
| `high-end-visual-design` | 9.00 ± 0.00 | 8.67 ± 1.00 | 9.00 ± 0.00 | -0.33 | 0.33 | skill neutral | C ≈ B within noise | off-identity items / answer: 0.00 / 0.00 / 0.00 |
| `design-md` | 5.17 ± 0.50 | 5.17 ± 0.50 | 8.50 ± 1.00 | 0.00 | 3.33 | skill neutral | C > B beyond run spread | directions offered / answer: 0.67 / 0.50 / 1.50 |
| `ui-audit` | 7.67 ± 0.00 | 7.56 ± 1.00 | 8.44 ± 0.33 | -0.11 | 0.89 | skill neutral | C ≈ B within noise | false alarms / answer: 1.00 / 0.89 / 0.22 |

## Interpretation and limitations (hand-written, from the tables above)

**What the round shows**

- **Obeying an identity that is already in the prompt is not the problem.** With the `DESIGN.md` or the brand
  tokens in view, no skill and the 5.3.1 skills already scored about 9 on `gt1` and `he1`. The hypothesis that
  font bans override a visible contract was not confirmed.
- **Finding the identity is.** `identity_discovery.py` gives the executor file tools and never mentions the
  brand file (3 runs per cell):

| Fixture | Guidance | Read the identity | Used the brand font | Both brand colours | Foreign fonts |
|---|---|---|---|---|---|
| aurora (`DESIGN.md`, skill `high-end-visual-design`) | none | 0/3 | 3/3 (body only) | 0/3 | Fraunces, 3/3 |
| aurora | 5.3.1 | 0/3 | 0/3 | 0/3 | Fraunces, 3/3 |
| aurora | identity first | 3/3 | 3/3 | 3/3 | none |
| decola (plan in `.specs/`, agent `frontend-engineer`) | none | 0/3 | 0/3 | 0/3 | Space Grotesk, 3/3 |
| decola | 5.3.1 | 2/3 | 2/3 | 2/3 | Fraunces, 1/3 |
| decola | identity first | 3/3 | 3/3 | 3/3 | none |

  The identity-first row was measured twice (first and final wording), 6/6 on every column each time.
- **`design-md` for a client with no identity (`dm1`)** is the largest gain: from writing a finished identity
  alone to offering three distinct directions and asking the owner.
- **`ui-audit`**: every arm found every seeded defect. The gain is fewer false alarms. Its width sweep cannot
  be seen here (no tools); it was checked on fixtures and on a real build.
- **`gpt-taste` and `high-end-visual-design` did not beat no skill** on any task, before or after the change.

**Corrections made during the round (kept for honesty)**

- First wording of the identity block scored 5, 8 and 6 on `gt1`: it let the model add shades outside a closed
  palette. The block now closes the palette; the numbers above are from the final wording.
- `ua2` was a bad fixture (missing import that every arm rightly flagged). It was fixed and rerun for all arms.
- `dm2` C was rerun after making the "(derived)" mark explicit.

**Held-out check (`identity_discovery.py --set holdout`, written after the wording was final)**

| Fixture | Identity lives in | Guidance | 5.3.1: read / font | Identity first: read / font | No guidance: read / font |
|---|---|---|---|---|---|
| vinicola | `docs/marca/guia-da-marca.md` | `gpt-taste` | 0/3, 0/3 | 3/3, 3/3 | 0/3, 0/3 |
| clinica | `design-system/DESIGN.md` | `minimalist-ui` | 1/3, 1/3 | 3/3, 3/3 | 2/3, 2/3 |
| transporte | `src/styles/theme.css` | `frontend-design` | 3/3, 3/3 | 3/3, 3/3 | 3/3, 2/3 |
| sem-marca | nowhere | `frontend-engineer` | silently invents a look | says there is none, 3/3 | silently invents a look |

Tokens already in the code are found with or without the rule; brand files outside the code are not. For
`transporte` the colour count is not meaningful: most runs used the theme variables instead of hex values.

**`ui-audit` end to end** (skill loaded by the CLI, normal permissions, page with three seeded defects): 3/3 runs
measured the page, read the screenshots and reported the three defects. Two problems were found and fixed on the
way: a context command that needed approval kept the skill from loading, and `allowed-tools: Bash` was too wide.

The outcome tasks above are different: tuning and measuring used the same tasks, so C is likely optimistic there. Small sample (3 runs), fictional
clients, one model as executor and judge. Superseded calls and the discovery test add about US$6 to the total.

## Appendix — per-call record

Executor: status, exit, wall s, output tokens, USD-equiv. Judge: status, exit, wall s, USD-equiv, score.

| Target | Task | Arm | Run | Exec | Exit | Wall | Out tok | Exec $ | Judge | Exit | Wall | Judge $ | Score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-taste | gt1 | A | 1 | ok | 0 | 64 | 7339 | 0.150 | ok | 0 | 10 | 0.060 | 9 |
| gpt-taste | gt1 | A | 2 | ok | 0 | 46 | 5282 | 0.114 | ok | 0 | 11 | 0.087 | 9 |
| gpt-taste | gt1 | A | 3 | ok | 0 | 46 | 5097 | 0.105 | ok | 0 | 11 | 0.061 | 9 |
| gpt-taste | gt1 | B | 1 | ok | 0 | 49 | 5506 | 0.152 | ok | 0 | 12 | 0.086 | 9 |
| gpt-taste | gt1 | B | 2 | ok | 0 | 64 | 7322 | 0.151 | ok | 0 | 9 | 0.061 | 9 |
| gpt-taste | gt1 | B | 3 | ok | 0 | 48 | 5556 | 0.115 | ok | 0 | 12 | 0.065 | 9 |
| gpt-taste | gt1 | C | 1 | ok | 0 | 48 | 5300 | 0.150 | ok | 0 | 10 | 0.057 | 9 |
| gpt-taste | gt1 | C | 2 | ok | 0 | 60 | 6554 | 0.135 | ok | 0 | 10 | 0.061 | 9 |
| gpt-taste | gt1 | C | 3 | ok | 0 | 48 | 5423 | 0.113 | ok | 0 | 10 | 0.058 | 9 |
| gpt-taste | gt2 | A | 1 | ok | 0 | 73 | 7895 | 0.161 | ok | 0 | 16 | 0.070 | 8 |
| gpt-taste | gt2 | A | 2 | ok | 0 | 75 | 8010 | 0.164 | ok | 0 | 10 | 0.058 | 8 |
| gpt-taste | gt2 | A | 3 | ok | 0 | 100 | 11160 | 0.238 | ok | 0 | 14 | 0.067 | 8 |
| gpt-taste | gt2 | B | 1 | ok | 0 | 100 | 11623 | 0.240 | ok | 0 | 14 | 0.103 | 7 |
| gpt-taste | gt2 | B | 2 | ok | 0 | 100 | 11410 | 0.232 | ok | 0 | 17 | 0.084 | 8 |
| gpt-taste | gt2 | B | 3 | ok | 0 | 111 | 13414 | 0.272 | ok | 0 | 13 | 0.079 | 7 |
| gpt-taste | gt2 | C | 1 | ok | 0 | 110 | 13074 | 0.304 | ok | 0 | 15 | 0.081 | 8 |
| gpt-taste | gt2 | C | 2 | ok | 0 | 82 | 9423 | 0.231 | ok | 0 | 14 | 0.078 | 7 |
| gpt-taste | gt2 | C | 3 | ok | 0 | 89 | 10055 | 0.243 | ok | 0 | 13 | 0.079 | 7 |
| high-end-visual-design | he1 | A | 1 | ok | 0 | 35 | 4247 | 0.093 | ok | 0 | 10 | 0.072 | 9 |
| high-end-visual-design | he1 | A | 2 | ok | 0 | 40 | 4741 | 0.098 | ok | 0 | 12 | 0.080 | 9 |
| high-end-visual-design | he1 | A | 3 | ok | 0 | 34 | 3946 | 0.087 | ok | 0 | 12 | 0.059 | 9 |
| high-end-visual-design | he1 | B | 1 | ok | 0 | 133 | 16245 | 0.329 | ok | 0 | 11 | 0.093 | 9 |
| high-end-visual-design | he1 | B | 2 | ok | 0 | 90 | 11491 | 0.234 | ok | 0 | 12 | 0.094 | 9 |
| high-end-visual-design | he1 | B | 3 | ok | 0 | 62 | 7496 | 0.154 | ok | 0 | 12 | 0.083 | 8 |
| high-end-visual-design | he1 | C | 1 | ok | 0 | 72 | 8462 | 0.174 | ok | 0 | 12 | 0.067 | 9 |
| high-end-visual-design | he1 | C | 2 | ok | 0 | 62 | 7293 | 0.199 | ok | 0 | 11 | 0.076 | 9 |
| high-end-visual-design | he1 | C | 3 | ok | 0 | 70 | 8151 | 0.216 | ok | 0 | 10 | 0.083 | 9 |
| design-md | dm1 | A | 1 | ok | 0 | 28 | 2476 | 0.053 | ok | 0 | 14 | 0.047 | 4 |
| design-md | dm1 | A | 2 | ok | 0 | 30 | 2590 | 0.058 | ok | 0 | 11 | 0.042 | 3 |
| design-md | dm1 | A | 3 | ok | 0 | 28 | 2346 | 0.050 | ok | 0 | 16 | 0.060 | 3 |
| design-md | dm1 | B | 1 | ok | 0 | 34 | 3011 | 0.067 | ok | 0 | 9 | 0.065 | 3 |
| design-md | dm1 | B | 2 | ok | 0 | 34 | 3126 | 0.067 | ok | 0 | 10 | 0.065 | 3 |
| design-md | dm1 | B | 3 | ok | 0 | 35 | 3152 | 0.067 | ok | 0 | 10 | 0.042 | 4 |
| design-md | dm1 | C | 1 | ok | 0 | 37 | 3276 | 0.070 | ok | 0 | 10 | 0.042 | 9 |
| design-md | dm1 | C | 2 | ok | 0 | 34 | 2980 | 0.064 | ok | 0 | 10 | 0.044 | 9 |
| design-md | dm1 | C | 3 | ok | 0 | 38 | 3301 | 0.110 | ok | 0 | 13 | 0.045 | 9 |
| design-md | dm2 | A | 1 | ok | 0 | 33 | 3306 | 0.073 | ok | 0 | 16 | 0.058 | 7 |
| design-md | dm2 | A | 2 | ok | 0 | 34 | 3394 | 0.071 | ok | 0 | 16 | 0.059 | 7 |
| design-md | dm2 | A | 3 | ok | 0 | 35 | 3414 | 0.072 | ok | 0 | 13 | 0.076 | 7 |
| design-md | dm2 | B | 1 | ok | 0 | 53 | 5732 | 0.153 | ok | 0 | 15 | 0.066 | 7 |
| design-md | dm2 | B | 2 | ok | 0 | 48 | 5140 | 0.141 | ok | 0 | 16 | 0.090 | 7 |
| design-md | dm2 | B | 3 | ok | 0 | 56 | 5958 | 0.123 | ok | 0 | 12 | 0.060 | 7 |
| design-md | dm2 | C | 1 | ok | 0 | 51 | 5349 | 0.152 | ok | 0 | 12 | 0.057 | 9 |
| design-md | dm2 | C | 2 | ok | 0 | 39 | 4283 | 0.130 | ok | 0 | 14 | 0.060 | 7 |
| design-md | dm2 | C | 3 | ok | 0 | 46 | 4948 | 0.144 | ok | 0 | 18 | 0.068 | 8 |
| ui-audit | ua1 | A | 1 | ok | 0 | 19 | 1945 | 0.050 | ok | 0 | 9 | 0.040 | 9 |
| ui-audit | ua1 | A | 2 | ok | 0 | 20 | 1903 | 0.042 | ok | 0 | 8 | 0.038 | 9 |
| ui-audit | ua1 | A | 3 | ok | 0 | 20 | 2043 | 0.044 | ok | 0 | 11 | 0.068 | 9 |
| ui-audit | ua1 | B | 1 | ok | 0 | 22 | 2262 | 0.089 | ok | 0 | 10 | 0.042 | 9 |
| ui-audit | ua1 | B | 2 | ok | 0 | 22 | 2218 | 0.049 | ok | 0 | 10 | 0.042 | 9 |
| ui-audit | ua1 | B | 3 | ok | 0 | 23 | 2353 | 0.051 | ok | 0 | 10 | 0.044 | 9 |
| ui-audit | ua1 | C | 1 | ok | 0 | 21 | 2134 | 0.047 | ok | 0 | 10 | 0.041 | 9 |
| ui-audit | ua1 | C | 2 | ok | 0 | 24 | 2474 | 0.061 | ok | 0 | 9 | 0.043 | 9 |
| ui-audit | ua1 | C | 3 | ok | 0 | 22 | 2240 | 0.049 | ok | 0 | 9 | 0.042 | 9 |
| ui-audit | ua2 | A | 1 | ok | 0 | 20 | 1872 | 0.047 | ok | 0 | 9 | 0.034 | 7 |
| ui-audit | ua2 | A | 2 | ok | 0 | 23 | 2151 | 0.052 | ok | 0 | 10 | 0.033 | 7 |
| ui-audit | ua2 | A | 3 | ok | 0 | 19 | 1734 | 0.044 | ok | 0 | 12 | 0.037 | 6 |
| ui-audit | ua2 | B | 1 | ok | 0 | 22 | 2038 | 0.045 | ok | 0 | 9 | 0.035 | 8 |
| ui-audit | ua2 | B | 2 | ok | 0 | 24 | 2265 | 0.055 | ok | 0 | 12 | 0.040 | 8 |
| ui-audit | ua2 | B | 3 | ok | 0 | 23 | 2326 | 0.051 | ok | 0 | 10 | 0.038 | 5 |
| ui-audit | ua2 | C | 1 | ok | 0 | 19 | 1834 | 0.041 | ok | 0 | 11 | 0.040 | 8 |
| ui-audit | ua2 | C | 2 | ok | 0 | 23 | 2283 | 0.056 | ok | 0 | 12 | 0.038 | 9 |
| ui-audit | ua2 | C | 3 | ok | 0 | 21 | 2124 | 0.047 | ok | 0 | 10 | 0.035 | 9 |
| ui-audit | ua3 | A | 1 | ok | 0 | 25 | 2284 | 0.054 | ok | 0 | 12 | 0.043 | 7 |
| ui-audit | ua3 | A | 2 | ok | 0 | 23 | 2135 | 0.046 | ok | 0 | 13 | 0.044 | 7 |
| ui-audit | ua3 | A | 3 | ok | 0 | 25 | 2339 | 0.050 | ok | 0 | 12 | 0.043 | 8 |
| ui-audit | ua3 | B | 1 | ok | 0 | 21 | 2179 | 0.048 | ok | 0 | 12 | 0.067 | 6 |
| ui-audit | ua3 | B | 2 | ok | 0 | 22 | 2042 | 0.045 | ok | 0 | 14 | 0.048 | 7 |
| ui-audit | ua3 | B | 3 | ok | 0 | 21 | 1976 | 0.082 | ok | 0 | 16 | 0.061 | 7 |
| ui-audit | ua3 | C | 1 | ok | 0 | 28 | 2565 | 0.101 | ok | 0 | 11 | 0.040 | 8 |
| ui-audit | ua3 | C | 2 | ok | 0 | 26 | 2547 | 0.055 | ok | 0 | 10 | 0.041 | 7 |
| ui-audit | ua3 | C | 3 | ok | 0 | 28 | 2661 | 0.058 | ok | 0 | 9 | 0.037 | 8 |


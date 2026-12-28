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

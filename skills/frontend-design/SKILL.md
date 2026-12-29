---
name: frontend-design
description: Design thinking and decision-making for web UI. ACTIVATE whenever the user asks to design or style UI components, build page layouts, choose color palettes, or pick typography — e.g. "design this component", "create a layout", "choose a color scheme", "what font should I use". Teaches principles, not fixed values.
metadata:
  author: antigravity-kit (adapted)
  version: "1.0.0"
  source: "antigravity-kit"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Frontend Design System

> **Project identity wins.** Before any visual decision, look for the project's identity, in this order:
> `DESIGN.md` (root, `docs/`, `design-system/`), a brand guide, an identity plan under `.specs/`, then the
> tokens, fonts and logo already in the code. What you find overrides every default, ban, list and random
> pick in this skill: fonts, colours, radii, icons, motion level, tone. A brand font on a banned list, or a
> purple brand colour, is still the brand: use it. Its palette is closed: hover, muted text
> and borders reuse its own colours at lower opacity, never new shades. This skill fills only what is left open.
> No identity at all: for a product or client, create one first with `design-md`; for a throwaway, state
> the assumption and go on. Contrast, focus and reduced motion are never traded away, not even for the brand.


> **Philosophy:** Every pixel has purpose. Restraint is luxury. User psychology drives decisions.
> **Core Principle:** THINK, don't memorize. ASK, don't assume.

---

## Selective Reading

Read the required file first; read the optional ones only when the task needs them:

| File | Status | When to Read |
|------|--------|--------------|
| [references/ux-psychology.md](references/ux-psychology.md) | Required | Read first |
| [references/color-system.md](references/color-system.md) | Optional | Color/palette decisions |
| [references/typography-system.md](references/typography-system.md) | Optional | Font selection/pairing |
| [references/visual-effects.md](references/visual-effects.md) | Optional | Glassmorphism, shadows, gradients |
| [references/animation-guide.md](references/animation-guide.md) | Optional | Animation needed |
| [references/motion-graphics.md](references/motion-graphics.md) | Optional | Lottie, GSAP, 3D |
| [references/decision-trees.md](references/decision-trees.md) | Optional | Context templates |


---

## Clarify Before Assuming

If the request leaves brand, audience or style open, ask one or two short questions — or state
the assumptions you are making and proceed. Do not fill the gap with your usual defaults.

### Default Tendencies to Avoid

| AI Default Tendency | Why It's Bad | Think Instead |
|---------------------|--------------|---------------|
| **Bento Grids (Modern Cliché)** | Used in every AI design | Why does this content NEED a grid? |
| **Hero Split (Left/Right)** | Predictable & Boring | How about Massive Typography or Vertical Narrative? |
| **Mesh/Aurora Gradients** | The "new" lazy background | What's a radical color pairing? |
| **Glassmorphism** | AI's idea of "premium" | How about solid, high-contrast flat? |
| **Deep Cyan / Fintech Blue** | Safe harbor from purple ban | Derive the palette from the brand |
| **"Orchestrate / Empower"** | AI-generated copywriting | How would a human say this? |
| Dark background + neon glow | Overused, "AI look" | What does the BRAND actually need? |
| **Rounded everything** | Generic/Safe | Derive the shape language from the brand |
| **Cream / beige / off-white page background** | Current default "tasteful" look | Use the brand's own neutrals |
| **One italic or serif accent word in the headline** | Signature AI-landing tell | Keep the headline in one voice |
| **01 / 02 / 03 numbered section labels** | Decorative numbering with no meaning | Label sections by content |
| **Monospace uppercase eyebrow labels** | Borrowed dev-tool aesthetic | Only if the brand is technical |
| **Pill-shaped buttons and badges everywhere** | Default rounding | Match the brand's shape language |

Each safe default you pick moves the design closer to a generic template.

---

## 1. Constraint Analysis (first)

Before design work, answer these from the brief, or ask:

| Constraint | Question | Why It Matters |
|------------|----------|----------------|
| **Timeline** | How much time? | Determines complexity |
| **Content** | Ready or placeholder? | Affects layout flexibility |
| **Brand** | Existing guidelines? | May dictate colors/fonts |
| **Tech** | What stack? | Affects capabilities |
| **Audience** | Who exactly? | Drives all visual decisions |

### Audience → Design Approach

| Audience | Think About |
|----------|-------------|
| **Gen Z** | Bold, fast, mobile-first, authentic |
| **Millennials** | Clean, minimal, value-driven |
| **Gen X** | Familiar, trustworthy, clear |
| **Boomers** | Readable, high contrast, simple |
| **B2B** | Professional, data-focused, trust |
| **Luxury** | Restrained elegance, whitespace |

---

## 2. UX Psychology Principles

### Core Laws (Internalize These)

| Law | Principle | Application |
|-----|-----------|-------------|
| **Hick's Law** | More choices = slower decisions | Limit options, use progressive disclosure |
| **Fitts' Law** | Bigger + closer = easier to click | Size CTAs appropriately |
| **Miller's Law** | ~7 items in working memory | Chunk content into groups |
| **Von Restorff** | Different = memorable | Make CTAs visually distinct |
| **Serial Position** | First/last remembered most | Key info at start/end |

### Emotional Design Levels

```
VISCERAL (instant)  → First impression: colors, imagery, overall feel
BEHAVIORAL (use)    → Using it: speed, feedback, efficiency
REFLECTIVE (memory) → After: "I like what this says about me"
```

### Trust Building

- Security indicators on sensitive actions
- Social proof where relevant
- Clear contact/support access
- Consistent, professional design
- Transparent policies

---

## 3. Layout Principles

### Golden Ratio (φ = 1.618)

```
Use for proportional harmony:
├── Content : Sidebar = roughly 62% : 38%
├── Each heading size = previous × 1.618 (for dramatic scale)
├── Spacing can follow: sm → md → lg (each × 1.618)
```

### 8-Point Grid Concept

```
All spacing and sizing in multiples of 8:
├── Tight: 4px (half-step for micro)
├── Small: 8px
├── Medium: 16px
├── Large: 24px, 32px
├── XL: 48px, 64px, 80px
└── Adjust based on content density
```

### Key Sizing Principles

| Element | Consideration |
|---------|---------------|
| **Touch targets** | Minimum comfortable tap size |
| **Buttons** | Height based on importance hierarchy |
| **Inputs** | Match button height for alignment |
| **Cards** | Consistent padding, breathable |
| **Reading width** | 45-75 characters optimal |

---

## 4. Color Principles

### 60-30-10 Rule

```
60% → Primary/Background (calm, neutral base)
30% → Secondary (supporting areas)
10% → Accent (CTAs, highlights, attention)
```

### Color Psychology (For Decision Making)

| If You Need... | Consider Hues | Avoid |
|----------------|---------------|-------|
| Trust, calm | Blue family | Aggressive reds |
| Growth, nature | Green family | Industrial grays |
| Energy, urgency | Orange, red | Passive blues |
| Luxury, creativity | Deep Teal, Gold, Emerald | Cheap-feeling brights |
| Clean, minimal | Neutrals | Overwhelming color |

### Selection Process

1. **What's the industry?** (narrows options)
2. **What's the emotion?** (picks primary)
3. **Light or dark mode?** (sets foundation)
4. Ask the user if not specified

For detailed color theory: [references/color-system.md](references/color-system.md)

---

## 5. Typography Principles

### Scale Selection

| Content Type | Scale Ratio | Feel |
|--------------|-------------|------|
| Dense UI | 1.125-1.2 | Compact, efficient |
| General web | 1.25 | Balanced (most common) |
| Editorial | 1.333 | Readable, spacious |
| Hero/display | 1.5-1.618 | Dramatic impact |

### Pairing Concept

```
Contrast + Harmony:
├── DIFFERENT enough for hierarchy
├── SIMILAR enough for cohesion
└── Usually: display + neutral, or serif + sans
```

### Readability Rules

- **Line length**: 45-75 characters optimal
- **Line height**: 1.4-1.6 for body text
- **Contrast**: Check WCAG requirements
- **Size**: 16px+ for body on web

For detailed typography: [references/typography-system.md](references/typography-system.md)

---

## 6. Visual Effects Principles

### Glassmorphism (When Appropriate)

```
Key properties:
├── Semi-transparent background
├── Backdrop blur
├── Subtle border for definition
└── WARNING: Standard blue/white glassmorphism is a modern cliché. Use it radically or not at all.
```

### Shadow Hierarchy

```
Elevation concept:
├── Higher elements = larger shadows
├── Y-offset > X-offset (light from above)
├── Multiple layers = more realistic
└── Dark mode: may need glow instead
```

### Gradient Usage

```
Harmonious gradients:
├── Adjacent colors on wheel (analogous)
├── OR same hue, different lightness
├── Avoid harsh complementary pairs
├── NO Mesh/Aurora Gradients (floating blobs)
└── VARY from project to project radically
```

For complete effects guide: [references/visual-effects.md](references/visual-effects.md)

---

## 7. Animation Principles

### Timing Concept

```
Duration based on:
├── Distance (further = longer)
├── Size (larger = slower)
├── Importance (critical = clear)
└── Context (urgent = fast, luxury = slow)
```

### Easing Selection

| Action | Easing | Why |
|--------|--------|-----|
| Entering | Ease-out | Decelerate, settle in |
| Leaving | Ease-in | Accelerate, exit |
| Emphasis | Ease-in-out | Smooth, deliberate |
| Playful | Bounce | Fun, energetic |

### Performance

- Animate only transform and opacity
- Respect reduced-motion preference
- Test on low-end devices

For animation patterns: [references/animation-guide.md](references/animation-guide.md), for advanced: [references/motion-graphics.md](references/motion-graphics.md)

---

## 8. "Wow Factor" Checklist

### Premium Indicators

- [ ] Generous whitespace (luxury = breathing room)
- [ ] Subtle depth and dimension
- [ ] Smooth, purposeful animations
- [ ] Attention to detail (alignment, consistency)
- [ ] Cohesive visual rhythm
- [ ] Custom elements (not all defaults)

### Trust Builders

- [ ] Security cues where appropriate
- [ ] Social proof / testimonials
- [ ] Clear value proposition
- [ ] Professional imagery
- [ ] Consistent design language

### Emotional Triggers

- [ ] Hero that evokes intended emotion
- [ ] Human elements (faces, stories)
- [ ] Progress/achievement indicators
- [ ] Moments of delight

---

## 9. Anti-Patterns (What NOT to Do)

### Lazy Design Indicators

- Default system fonts without consideration
- Stock imagery that doesn't match
- Inconsistent spacing
- Too many competing colors
- Walls of text without hierarchy
- Inaccessible contrast

### AI Tendency Patterns

- **Same colors every project**
- **Dark + neon as default**
- **Purple/violet everything**
- **Bento grids for simple landing pages**
- **Mesh Gradients & Glow Effects**
- **Same layout structure / Vercel clone**
- **Not asking user preferences**

### Dark Patterns (Unethical)

- Hidden costs
- Fake urgency
- Forced actions
- Deceptive UI
- Confirmshaming

---

## 10. Decision Process Summary

```
For EVERY design task:

1. CONSTRAINTS
   └── What's the timeline, brand, tech, audience?
   └── If unclear → ask

2. CONTENT
   └── What content exists?
   └── What's the hierarchy?

3. STYLE DIRECTION
   └── What's appropriate for context?
   └── If unclear → ask or state assumptions

4. EXECUTION
   └── Apply principles above
   └── Check against anti-patterns

5. REVIEW
   └── "Does this serve the user?"
   └── "Is this different from my defaults?"
   └── "Would I be proud of this?"
```

---

## Reference Files

For deeper guidance on specific areas:

- [references/color-system.md](references/color-system.md) - Color theory and selection process
- [references/typography-system.md](references/typography-system.md) - Font pairing and scale decisions
- [references/visual-effects.md](references/visual-effects.md) - Effects principles and techniques
- [references/animation-guide.md](references/animation-guide.md) - Motion design principles
- [references/motion-graphics.md](references/motion-graphics.md) - Advanced: Lottie, GSAP, SVG, 3D, Particles
- [references/decision-trees.md](references/decision-trees.md) - Context-specific templates
- [references/ux-psychology.md](references/ux-psychology.md) - User psychology deep dive

---

## Distributional Convergence (Meta-Awareness)

> LLMs converge toward generic designs because high-probability tokens dominate sampling.
> "Safe" fonts, "universal" palettes, and "works-for-everything" layouts are overrepresented
> in the training data. This skill exists to break that convergence. Each design should
> be an expression of the context — not a variation of the statistical center.

### Second-Order Anti-Convergence

When escaping the obvious defaults (Inter, purple, bento grid), the model tends to converge on
a NEW set of defaults: Space Grotesk, deep cyan, standard glassmorphism. This is **second-order
convergence** — equally generic, just less obvious.

**Rule:** If you already used a font/color/layout in a previous generation IN THIS SESSION,
do not repeat it. Each output must be aesthetically distinct from the previous one.

### Complexity Matching

Code complexity should mirror the aesthetic vision:
- **Maximalist designs** → elaborate code, extensive animations, layered effects
- **Minimalist designs** → extreme restraint, precision in spacing/typography, subtle details
- Avoid a minimalist design with unnecessarily complex code, or an ambitious design with lazy code
- Elegance comes from executing the vision with precision, not from intensity

> **Theoretical inspiration:** [Anthropic Blog — Improving Frontend Design Through Skills](https://claude.com/blog/improving-frontend-design-through-skills)

---

## Post-Design Workflow

After implementing your design, run the audit:

```
1. DESIGN   → Read frontend-design principles ← YOU ARE HERE
2. CODE     → Implement the design
3. AUDIT    → Run web-design-guidelines review
4. FIX      → Address findings from audit
```

> **Next Step:** After coding, use `web-design-guidelines` skill to audit your implementation for accessibility, focus states, animations, and performance issues.

---

## Next.js 16+ Modern Form Patterns

> For Next.js 16+ projects, use the native `next/form` component instead of standard HTML `<form>` for all GET-based search/filter operations.

### The `<Form>` Component Advantage
- **Automatic Client Navigation:** Performs client-side transitions on submit.
- **Progressive Enhancement:** Works even without JavaScript.
- **URL Sync:** Automatically encodes input values into search params.

### Implementation Example (Search Bar)
```tsx
import Form from 'next/form'

export default function SearchBar() {
  return (
    <Form action="/search" className="flex gap-2">
      <input
        name="q"
        placeholder="Search products..."
        className="border p-2"
      />
      <button type="submit">Search</button>
    </Form>
  )
}
```

### When to use `<Form>` vs. standard `<form>`:
- **Use `next/form`** for: Search, Filtering, Sorting, Pagination (GET requests).
- **Use standard `<form>`** for: Mutations, Login, Data Entry (POST requests via Server Actions).

---

> **Remember:** Design is THINKING, not copying. Every project deserves fresh consideration based on its unique context and users. Avoid the modern SaaS safe harbor.

**Exhaustiveness bar** — applied when constraint analysis ran first, open questions were asked (or assumptions stated) when the prompt was vague, and each principle family the deliverable touches (UX, Layout, Color, Typography, Effects) was consulted.

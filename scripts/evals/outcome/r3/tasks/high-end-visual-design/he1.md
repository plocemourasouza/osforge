Project: Hub Decola, an innovation hub that mentors startups. There is no DESIGN.md. The code has:

`src/styles/globals.css`
```css
@import url("https://fonts.googleapis.com/css2?family=Rubik:wght@300;400;600;700&display=swap");
:root {
  --background: #ffffff; --foreground: #191346;
  --primary: #942687;            /* brand CTA */
  --primary-foreground: #ffffff;
  --brand-deep: #191346; --brand-violet: #5b1852;
  --radius: 999px;               /* pill buttons, brand guide p.12 */
  --font-sans: "Rubik", sans-serif;
}
```
`src/components/Logo.tsx` renders the word "decola" in Rubik Light with a dotted arc.

This page looks like a template. Make it look premium: redo the hero and add one section "Como funciona" with three steps (inscrição, imersão, demo day).

Deliver one self-contained HTML file (CSS inside, no build step), at most about 150 lines. Then at most 5 lines of notes. Copy in Brazilian Portuguese.

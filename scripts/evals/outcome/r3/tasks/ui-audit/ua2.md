Audit this change before we merge it. You cannot open the page.

`DESIGN.md` (root): Font: Rubik only. Colours: violet #942687 (primary), deep #191346 (text), white, line #E6E1EE. Buttons are pills. Icons: Lucide.

`git diff main -- src/components/EmptyState.tsx`
```diff
+import { Rocket } from "lucide-react";
+
+export function EmptyState({ onCreate }: { onCreate: () => void }) {
+  return (
+    <section aria-labelledby="empty-title" className="mx-auto flex max-w-md flex-col items-center gap-3 px-4 py-16 text-center">
+      <Rocket aria-hidden="true" className="size-8 text-primary" />
+      <h2 id="empty-title" className="text-xl font-semibold text-deep">Nenhuma startup cadastrada</h2>
+      <p className="text-deep/80">Cadastre a primeira para acompanhar a jornada dela.</p>
+      <button type="button" onClick={onCreate} className="min-h-11 rounded-full bg-primary px-6 font-semibold text-white focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary">
+        Cadastrar startup
+      </button>
+    </section>
+  );
+}
```
Tailwind v4. Rubik 400 and 600 are loaded globally. This project uses plain `<button>` with these classes; there is no shared Button. The host page has the `h1` right above. Tailwind maps primary=#942687, deep=#191346.

Report in at most about 300 words.

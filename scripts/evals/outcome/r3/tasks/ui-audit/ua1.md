Audit the interface change in this branch before we merge it. You cannot open the page.

`DESIGN.md` (root): Font: Figtree only. Colours: teal #0F766E (primary), ink #1F2937, line #E5E7EB, surface #F9FAFB, white, red #B91C1C (errors only). Radius 8px. Icons: Lucide. Prohibited: gradients, shadows above `shadow-sm`.

`git diff main -- src/components/InvoiceCard.tsx`
```diff
@@ -8,24 +8,26 @@ export function InvoiceCard({ invoice, onPay, onClose }: Props) {
   return (
-    <div className="rounded-lg border border-line bg-white p-4">
+    <div className="rounded-lg border border-line bg-white p-4 shadow-2xl w-[560px]">
       <div className="flex items-center justify-between">
-        <h3 className="text-base font-semibold text-ink">{invoice.customer}</h3>
-        <button type="button" aria-label="Fechar" onClick={onClose}>
+        <h3 className="text-lg font-semibold text-ink font-['Playfair_Display']">{invoice.customer}</h3>
+        <button type="button" onClick={onClose}>
           <X className="size-4" />
         </button>
       </div>
       <p className="text-sm text-gray-300">Vence em {invoice.due}</p>
       <p className="mt-2 text-2xl font-semibold tabular-nums">{invoice.total}</p>
-      <button type="button" onClick={onPay} className="mt-4 rounded-lg bg-primary px-4 py-2 text-white focus-visible:ring-2">
+      <button type="button" onClick={onPay} className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 text-white">
         Pagar
       </button>
     </div>
   );
```
`tailwind` maps primary=#0F766E, ink=#1F2937, line=#E5E7EB. Global CSS has no focus styles and resets the outline.

Report in at most about 500 words.

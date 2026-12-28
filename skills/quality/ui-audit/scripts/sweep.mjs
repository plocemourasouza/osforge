#!/usr/bin/env node
// sweep.mjs -- open each route from 320 to 1920 px and report what overflows, and (with --contract)
// which rendered fonts and colours are not in the project's identity file. Read-only: it never
// clicks, types or submits. Sweep idea adapted from jakubkrehel/skills viewport-audit (MIT).
//   node sweep.mjs <base-url> <route>... [--step 40] [--at 639,640] [--contract DESIGN.md] [--shots dir]
// Playwright is resolved from the current project, then from $OSFORGE_PLAYWRIGHT_DIR.
// Exit: 0 nothing overflows, 1 overflow found, 2 usage, 3 not measured.
import { mkdirSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { parseArgs } from 'node:util';

const { values: v, positionals } = parseArgs({
  allowPositionals: true,
  options: { step: { type: 'string', default: '40' }, at: { type: 'string', default: '' }, contract: { type: 'string' }, shots: { type: 'string' } },
});
const [base, ...routes] = positionals;
const step = Number(v.step);
if (!base || !routes.length || !(step >= 1)) {
  console.error('usage: node sweep.mjs <base-url> <route>... [--step 40] [--at 639,640] [--contract DESIGN.md] [--shots dir]');
  process.exit(2);
}

let chromium;
for (const dir of [process.cwd(), process.env.OSFORGE_PLAYWRIGHT_DIR].filter(Boolean)) {
  for (const name of ['playwright', '@playwright/test', 'playwright-core']) {
    try { chromium ??= createRequire(`${dir}/`)(name).chromium; } catch {}
  }
}
if (!chromium) { console.error('NOT MEASURED: Playwright not found in this project'); process.exit(3); }

const grid = Array.from({ length: Math.floor(1600 / step) + 1 }, (_, i) => 320 + i * step);
const widths = [...new Set([...grid, 1920, ...v.at.split(',').filter(Boolean).map(Number)])].sort((a, b) => a - b);

// Runs in the page. An element counts when it crosses the viewport edge and no ancestor clips it.
const overflow = () => {
  const edge = document.documentElement.clientWidth;
  const clipped = (el) => {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      if (/auto|scroll|hidden|clip/.test(getComputedStyle(p).overflowX)) return true;
    }
    return false;
  };
  const hits = [...document.body.querySelectorAll('*')].filter((el) => {
    if (el.ownerSVGElement) return false;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height || r.right <= edge + 0.5) return false;
    return getComputedStyle(el).visibility !== 'hidden' && !clipped(el);
  });
  const name = (el) => el.localName + (el.id ? `#${el.id}` : '') + [...el.classList].slice(0, 2).map((c) => `.${c}`).join('');
  return {
    scroll: Math.max(0, document.documentElement.scrollWidth - edge),
    at: [...new Set(hits.filter((h) => !hits.some((o) => o !== h && h.contains(o))).map(name))].slice(0, 5),
  };
};

// Runs in the page. Compares rendered fonts and saturated colours with the contract's text.
const identity = (text) => {
  const ctx = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const rgb = (c) => {
    ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = '#000'; ctx.fillStyle = c; ctx.fillRect(0, 0, 1, 1);
    return [...ctx.getImageData(0, 0, 1, 1).data];
  };
  const known = (text.match(/#[0-9a-f]{6}\b|#[0-9a-f]{3}\b|(?:rgba?|hsla?|oklch)\([^)]+\)/gi) ?? []).map(rgb);
  const lower = text.toLowerCase();
  const fonts = {}, colors = {};
  for (const el of document.body.querySelectorAll('*')) {
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (!r.width || !r.height || cs.visibility === 'hidden') continue;
    const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.data.trim());
    if (hasText) {
      // next/font renames families: __Rubik_a1b2c3 -> rubik
      const f = cs.fontFamily.split(',')[0].replace(/["']/g, '').replace(/^__|_[0-9a-f]{6}$/g, '').replace(/_/g, ' ').trim();
      if (!lower.includes(f.toLowerCase())) fonts[f] = (fonts[f] ?? 0) + 1;
    }
    for (const c of [hasText && cs.color, cs.backgroundColor, parseFloat(cs.borderTopWidth) && cs.borderTopColor]) {
      if (!c) continue;
      const [r1, g, b, a] = rgb(c);
      if (a < 250 || Math.max(r1, g, b) - Math.min(r1, g, b) < 24) continue; // translucent or near-grey
      if (known.some((k) => Math.abs(k[0] - r1) + Math.abs(k[1] - g) + Math.abs(k[2] - b) <= 6)) continue;
      const hex = '#' + [r1, g, b].map((n) => n.toString(16).padStart(2, '0')).join('');
      colors[hex] = (colors[hex] ?? 0) + 1;
    }
  }
  return { fonts, colors, known: known.length };
};

const contract = v.contract && readFileSync(v.contract, 'utf8');
let browser, failed = false;
try { browser = await chromium.launch(); } catch (e) {
  console.error('NOT MEASURED: ' + String(e.message).split('\n')[0]); process.exit(3);
}
try {
  const page = await (await browser.newContext({ reducedMotion: 'reduce' })).newPage();
  for (const route of routes) {
    const runs = [];
    for (const [i, width] of widths.entries()) {
      await page.setViewportSize({ width, height: 900 });
      if (!i) {
        const res = await page.goto(new URL(route, base).href, { waitUntil: 'load', timeout: 30000 });
        if (res && !res.ok()) { console.error(`NOT MEASURED: ${route} answered ${res.status()}`); process.exitCode = 3; break; }
        await page.evaluate(() => document.fonts.ready.then(() => true));
      }
      await page.evaluate(() => new Promise((d) => requestAnimationFrame(() => requestAnimationFrame(d))));
      const m = await page.evaluate(overflow);
      if (!m.scroll && !m.at.length) continue;
      const last = runs.at(-1);
      if (last?.end === i - 1) { last.end = i; if (m.scroll > last.scroll) Object.assign(last, m, { worst: width }); }
      else runs.push({ start: i, end: i, worst: width, ...m });
    }
    if (process.exitCode === 3) continue;
    failed ||= runs.length > 0;
    if (!runs.length) console.log(`${route} holds from 320 to 1920`);
    for (const r of runs) console.log(`${route} overflows ${widths[r.start]}-${widths[r.end]} (worst ${r.worst}: ${r.scroll}px) at ${r.at.join(', ') || 'unknown element'}`);
    if (v.shots) {
      mkdirSync(v.shots, { recursive: true });
      const worst = runs.length ? [runs.reduce((a, b) => (b.scroll > a.scroll ? b : a)).worst] : [];
      for (const width of new Set([375, 1280, ...worst])) {
        await page.setViewportSize({ width, height: 900 });
        const file = join(v.shots, `${route.replace(/[^a-z0-9]+/gi, '_').replace(/^_|_$/g, '') || 'home'}-${width}.png`);
        await page.screenshot({ path: file });
        console.log(`${route} screenshot ${file}`);
      }
    }
    if (contract) {
      await page.setViewportSize({ width: 1280, height: 900 });
      const d = await page.evaluate(identity, contract);
      const list = (o) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([k, n]) => `${k} (${n})`).join(', ') || 'none';
      console.log(`${route} fonts outside the contract: ${list(d.fonts)}`);
      console.log(`${route} colours outside the contract: ${d.known ? list(d.colors) : 'not checked, the contract has no colour values'}`);
    }
  }
} catch (e) {
  console.error('NOT MEASURED: ' + String(e.message).split('\n')[0]); process.exitCode = 3;
} finally { await browser.close(); }
if (!process.exitCode && failed) process.exitCode = 1;

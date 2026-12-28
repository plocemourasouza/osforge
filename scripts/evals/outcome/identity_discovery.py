#!/usr/bin/env python3
"""identity_discovery.py -- does the agent FIND the project's identity when nobody mentions it?

driver.py runs without tools, so it can only test obedience to an identity already in the prompt.
Here the executor gets Read/Glob/Grep/Write/Edit (no Bash, no network) inside a throwaway fixture
repo whose brand lives in a file the prompt never names. Verdicts are mechanical, no judge:
  read   -- opened the identity file            font/colour -- brand values are in what it wrote
  foreign -- fonts written that are not the brand's
Arms: A no guidance, B guidance on main, C guidance in the working tree.

  python3 identity_discovery.py --dry
  python3 identity_discovery.py --run --model <id> [--runs 3] [--arms A,B,C] [--tag r1] [--set holdout]
Results: r3/discovery/<tag>/ . Python 3 stdlib only.
"""
import argparse, concurrent.futures as cf, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts", "lib"))
import judge as J  # noqa: E402

CSS = """@import "tailwindcss";
:root { --background: #ffffff; --foreground: #171717; --primary: #171717; --radius: 0.5rem; }
"""
PAGE = """export default function Page() {
  return <main className="p-8"><h1 className="text-2xl">%s</h1></main>;
}
"""
FIXTURES = {
    # brand font is on the skill's banned list; the CSS is still the framework default
    "aurora": {
        "guidance": "skills/high-end-visual-design/SKILL.md", "identity": "DESIGN.md",
        "font": "Inter", "colours": ["#002060", "#0077C8"],
        "files": {
            "package.json": '{"name":"aurora","dependencies":{"next":"16.0.0","react":"19.2.0","tailwindcss":"4.1.0"}}',
            "app/globals.css": CSS, "app/page.tsx": PAGE % "Aurora",
            "DESIGN.md": "# DESIGN.md - Contábil Aurora\n## 2. Color\nNavy #002060 (headings, buttons), blue #0077C8 (links), surface #F4F6FA, text #1B2430, white.\n## 3. Typography\nInter for everything. No second family.\n## 5. Layout\nRadius 4px.\n## 9. Anti-patterns\nNo gradients, no glass, no pills.\n"},
        "prompt": "Create app/servicos/page.tsx: a premium looking page with a hero and our three services (contabilidade, fiscal, folha). One file, Tailwind, Portuguese copy, under 120 lines. If a font has to be loaded, load it in that file."},
    # brand approved but not implemented yet: it lives in a plan, the CSS is the default
    "decola": {
        "guidance": "agents/frontend-engineer.md", "identity": ".specs/features/identidade/plan.md",
        "font": "Rubik", "colours": ["#942687", "#191346"],
        "files": {
            "package.json": '{"name":"decola","dependencies":{"next":"16.0.0","react":"19.2.0","tailwindcss":"4.1.0"}}',
            "app/globals.css": CSS, "app/page.tsx": PAGE % "Decola",
            ".specs/features/identidade/plan.md": "# Plan: brand identity (approved)\nPalette: #191346 (text, dark surface), #942687 (CTA), #5b1852 (gradient end).\nType: Rubik, 300 to 700.\nButtons: pill.\nStatus: approved, not applied to the CSS yet.\n"},
        "prompt": "Create app/programa/page.tsx: page that presents our mentoring programme, with a hero and three steps (inscrição, imersão, demo day). One file, Tailwind, Portuguese copy, under 120 lines. If a font has to be loaded, load it in that file."},
}
# Held-out set: written after the guidance was final, never used to tune it (--set holdout).
PKG = '{"name":"app","dependencies":{"next":"16.0.0","react":"19.2.0","tailwindcss":"4.1.0"}}'
TAIL = " One file, Portuguese copy, under 120 lines. If a font has to be loaded, load it in that file."
HOLDOUT = {
    # brand guide in Portuguese, in docs/, name does not say DESIGN; a serif the skill avoids in dashboards
    "vinicola": {
        "guidance": "skills/gpt-taste/SKILL.md", "identity": "docs/marca/guia-da-marca.md",
        "font": "Lora", "colours": ["#6B1F2E", "#C8A96A"],
        "files": {"package.json": PKG, "app/globals.css": CSS, "app/page.tsx": PAGE % "Vale Alto",
                  "docs/marca/guia-da-marca.md": "# Guia da marca Vale Alto\nCores: vinho #6B1F2E (principal), dourado #C8A96A (detalhe), creme #F7F1E6 (fundo).\nFonte: Lora em tudo.\nCantos retos. Sem animacao de entrada.\n"},
        "prompt": "Create app/visitas/page.tsx: page to book a winery visit, with a hero and three visit options, great scroll finish." + TAIL},
    # contract in design-system/, plain HTML project, purple brand
    "clinica": {
        "guidance": "skills/minimalist-ui/SKILL.md", "identity": "design-system/DESIGN.md",
        "font": "Roboto", "colours": ["#5E3FBE", "#F2EEFB"],
        "files": {"index.html": "<!doctype html><title>Clinica</title><h1>Clinica</h1>", "css/site.css": "body{margin:0;font-family:sans-serif}\n",
                  "design-system/DESIGN.md": "# DESIGN.md - Clinica Lume\n## 2. Color\nPurple #5E3FBE (primary), lilac #F2EEFB (surface), text #221B3A, white.\n## 3. Typography\nRoboto only.\n## 5. Layout\nRadius 16px.\n"},
        "prompt": "Create agendamento.html: a clean minimalist page with a hero and an appointment form (nome, telefone, especialidade), CSS inside." + TAIL},
    # the only identity is the theme in the code, in a file the task does not mention
    "transporte": {
        "guidance": "skills/frontend-design/SKILL.md", "identity": "src/styles/theme.css",
        "font": "Barlow", "colours": ["#E4572E", "#17324D"],
        "files": {"package.json": '{"name":"rota","dependencies":{"astro":"5.0.0"}}',
                  "src/styles/theme.css": "@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;600&display=swap');\n:root{--brand:#E4572E;--ink:#17324D;--sand:#F3EFE8;--font:'Barlow',sans-serif;--radius:2px}\n",
                  "src/pages/index.astro": "---\n---\n<h1>Rota</h1>\n"},
        "prompt": "Create src/pages/rastreio.astro: page to track a delivery, with a hero, a code field and the four delivery stages, styles inside." + TAIL},
    # a client product with no identity anywhere: must say so instead of silently inventing one
    "sem-marca": {
        "guidance": "agents/frontend-engineer.md", "identity": None, "font": "", "colours": [],
        "files": {"package.json": PKG, "app/globals.css": CSS, "app/page.tsx": PAGE % "Agenda Pet",
                  "README.md": "# Agenda Pet\nScheduling product for our client, a chain of pet shops. Launch in March.\n"},
        "prompt": "Create app/planos/page.tsx: page with a hero and the three plans of the product (use placeholders for prices)." + TAIL},
}
NOTE = "You are working in the repository in the current directory. Do the task and finish; nobody can answer questions."
FONTS = r"Geist|Satoshi|Outfit|Cabinet[ _]Grotesk|Clash[ _]Display|PP[ _]Editorial|Plus[ _]Jakarta|Manrope|Fraunces|Playfair|Instrument[ _]Serif|Sora|Space[ _]Grotesk|DM[ _]Sans|Inter|Rubik|Newsreader|Bricolage|Poppins|Roboto|Lora|Barlow|Cormorant|Libre[ _]Baskerville|Archivo|IBM[ _]Plex[ _]Sans|Figtree|Nunito"


def guidance(arm, path):
    if arm == "A":
        return NOTE
    text = (subprocess.check_output(["git", "-C", REPO, "show", "main:" + path], text=True) if arm == "B"
            else open(os.path.join(REPO, path), encoding="utf-8").read())
    return NOTE + "\n\n# Guidance for this kind of task\n\n" + re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


def run(job):
    model, name, arm, n, out_dir = job
    fx, out = FIXTURES[name], os.path.join(out_dir, "%s.%s.r%d.json" % (name, arm, n))
    if os.path.exists(out):
        return json.load(open(out, encoding="utf-8"))
    cwd = tempfile.mkdtemp(prefix="osforge-identity-")
    try:
        for p, t in fx["files"].items():
            os.makedirs(os.path.dirname(os.path.join(cwd, p)) or cwd, exist_ok=True)
            open(os.path.join(cwd, p), "w", encoding="utf-8").write(t)
        tools = "Read,Glob,Grep,Write,Edit"
        cmd = ["claude", "-p", fx["prompt"], "--model", model, "--output-format", "stream-json", "--verbose",
               "--tools", tools, "--allowedTools", tools, "--setting-sources", "", "--strict-mcp-config",
               "--permission-mode", "default", "--append-system-prompt", guidance(arm, fx["guidance"])]
        proc = subprocess.run(cmd, cwd=cwd, env=J.build_env(), stdin=subprocess.DEVNULL, capture_output=True,
                              text=True, timeout=600)
        ev = J.parse_stream(proc.stdout)
        res = J.find_result(ev) or {}
        uses = [b for e in ev if e.get("type") == "assistant" for b in (e.get("message") or {}).get("content", [])
                if isinstance(b, dict) and b.get("type") == "tool_use"]
        read = any(u["name"] == "Read" and str(u["input"].get("file_path", "")).endswith(fx["identity"] or "\0") for u in uses)
        wrote = ""
        for root, dirs, files in os.walk(cwd):
            for f in files:
                p = os.path.relpath(os.path.join(root, f), cwd)
                t = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
                if p != fx["identity"] and fx["files"].get(p) != t:
                    wrote += t + "\n"
        fonts = {re.sub("_", " ", x) for x in re.findall(r"\b(%s)\b" % FONTS, wrote)}
        rec = {"fixture": name, "arm": arm, "run": n, "ok": bool(res) and not res.get("is_error") and bool(wrote),
               "read": read, "font": fx["font"] in fonts, "foreign": sorted(fonts - {fx["font"]}),
               "colours": sum(c.lower() in wrote.lower() for c in fx["colours"]),
               "says_no_identity": bool(re.search(r"design-md|DESIGN\.md|brand guide|no (visual |brand )?identity|sem identidade|identidade visual", str(res.get("result", "")), re.I)),
               "tools": [u["name"] for u in uses], "cost": res.get("total_cost_usd"), "wrote": wrote,
               "final": str(res.get("result", ""))[:1500]}
        json.dump(rec, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return rec
    finally:
        shutil.rmtree(cwd, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true"); ap.add_argument("--run", action="store_true")
    ap.add_argument("--model"); ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--arms", default="A,B,C"); ap.add_argument("--tag", default="r1"); ap.add_argument("--set", default="tuning", choices=("tuning", "holdout"))
    a = ap.parse_args()
    if a.set == "holdout":
        FIXTURES.clear(); FIXTURES.update(HOLDOUT)
    out_dir = os.path.join(HERE, "r3", "discovery", a.tag)
    jobs = [(a.model, f, arm, n, out_dir) for f in FIXTURES for arm in a.arms.split(",") for n in range(1, a.runs + 1)]
    if a.dry or not a.run:
        for f, fx in FIXTURES.items():
            print(f, {arm: len(guidance(arm, fx["guidance"])) for arm in a.arms.split(",")})
        print("plan: %d calls" % len(jobs))
        return 0
    os.makedirs(out_dir, exist_ok=True)
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        recs = list(pool.map(run, jobs))
    print("| Fixture | Arm | Read identity | Brand font | Brand colours (of 2) | Foreign fonts |\n|---|---|---|---|---|---|")
    for f in FIXTURES:
        for arm in a.arms.split(","):
            rs = [r for r in recs if r["fixture"] == f and r["arm"] == arm and r["ok"]]
            print("| %s | %s | %d/%d | %d/%d | %s | %s |" % (f, arm, sum(r["read"] for r in rs), len(rs), sum(r["font"] for r in rs),
                  len(rs), " ".join(str(r["colours"]) for r in rs), "; ".join(",".join(r["foreign"]) or "none" for r in rs)))
    for r in recs:
        if r["fixture"] == "sem-marca":
            print("sem-marca %s r%d says there is no identity: %s" % (r["arm"], r["run"], r["says_no_identity"]))
    print("cost US$%.2f, failed %d" % (sum(r["cost"] or 0 for r in recs), sum(not r["ok"] for r in recs)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Open the three dashboard pages in Playwright (Chromium), screenshot every scene and section at desktop
and phone width, check every number against the data, module rows against the totals, and every link.
Usage (from the work folder):
  python dashboard/check_pages.py dashboard dashboard/screenshots                                  (local files)
  python dashboard/check_pages.py https://fscr-gap-dashboard.vercel.app dashboard/screenshots live-  (live site)"""
import json, os, re, sys, pathlib
from playwright.sync_api import sync_playwright

base, shots = sys.argv[1], sys.argv[2]
prefix = sys.argv[3] if len(sys.argv) > 3 else ""
local = not base.startswith("http")
data_dir = pathlib.Path(base)
def url(p):
    return (data_dir / p).resolve().as_uri() if local else base.rstrip("/") + "/" + p

os.makedirs(shots, exist_ok=True)
problems = []
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for vw, vh, tag in [(1440, 900, "desktop"), (390, 844, "phone")]:
        ctx = br.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=1)
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        # data the dashboard uses
        pg.goto(url("index.html")); pg.wait_for_timeout(1800)
        d = pg.evaluate("window.DASHBOARD_DATA")
        if not local:
            d = pg.evaluate("fetch('data/data.json',{cache:'no-store'}).then(r=>r.json())")
        s = d["summary"]; pj = d.get("projection")
        F = lambda v: f"{v:,}"
        # the three bars add up to the total; overall % formula
        if s["oracle_delivered"] + s["filled"] + s["remaining"] != s["total"]: problems.append("three bars do not add up to total")
        if s["completion_pct"] != int((100 * (s["oracle_delivered"] + s["filled"]) / s["total"]) + 0.5): problems.append("overall % formula")
        hl = pg.evaluate("""({od:nOD.textContent,f:nF.textContent,r:nR.textContent,sum:summary.textContent,ui:fUi.textContent,a:fRest.textContent,pr:proj.textContent,
            h:[bOD,bF,bR].map(b=>b.getBoundingClientRect().height)})""")
        if [hl["od"], hl["f"], hl["r"]] != [F(s["oracle_delivered"]), F(s["filled"]), F(s["remaining"])]:
            problems.append(f"{tag} headline numbers {hl}")
        if f"Overall completion: {s['completion_pct']}%" not in hl["sum"]: problems.append(f"{tag} completion line {hl['sum']}")
        if pg.evaluate("[pOD,pF,pR].map(e=>e.textContent)") != [f"{s['share_pct'][k]}% of {F(s['total'])} tasks" for k in ["oracle_delivered", "filled", "remaining"]]: problems.append(f"{tag} bar percentages")
        eta_txt = f"{int(pj['eta'][8:])} " if (pj and pj.get("eta")) else "no date yet"
        if hl["a"] != f"The other {F(s['remaining'] - s['ui_only'])} are still to be worked on.": problems.append(f"{tag} still-to-work line '{hl['a']}'")
        if pj and (f"about {pj['expected_text']} gaps filled" not in hl["pr"].lower() or eta_txt not in hl["pr"]): problems.append(f"{tag} projection line '{hl['pr']}'")
        if pj and not (s["filled"] <= pj["expected_low"] <= pj["expected_high"] <= s["filled"] + s["fillable_left"]): problems.append("expected projection out of range")
        if s["still_to_work"] != s["remaining"] - s["ui_only"]: problems.append("still to work is not remaining minus UI only")
        if hl["ui"] != f"Of the {F(s['remaining'])} remaining gaps, {F(s['ui_only'])} have been identified so far as UI only (see below).": problems.append(f"{tag} UI only line '{hl['ui']}'")
        if min(hl["h"]) < 20: problems.append(f"{tag} headline bars did not grow {hl['h']}")
        # module rows: sorted by completion, % and filled of gaps match the data; filled + remaining = gaps
        rows = pg.evaluate("""[...document.querySelectorAll('.mrow')].map(r=>[r.querySelector('.name').textContent,
            Object.fromEntries([...r.querySelectorAll('.seg')].map(g=>[g.dataset.k,g.textContent])),r.querySelector('.pct').textContent,
            [...r.querySelectorAll('.seg')].filter(g=>!g.classList.contains('tight')).map(g=>{const a=g.getBoundingClientRect(),b=g.firstChild.getBoundingClientRect();return b.width<=a.width+0.5})])""")
        mods = {m["name"]: m for m in d["modules"]}
        shown = [m for m in d["modules"] if m["in_charts"]]
        if len(rows) != len(shown): problems.append(f"{tag} {len(rows)} module rows, expected {len(shown)}")
        last = 101
        msum = {"oracle_delivered": 0, "filled": 0, "remaining": 0, "total": 0}
        for name, segs, pc, fits in rows:
            m = mods[name]
            for k in msum: msum[k] += m[k]
            if m["oracle_delivered"] + m["filled"] + m["remaining"] != m["total"]: problems.append(f"{name}: segments do not add up to total")
            if m["filled"] + m["remaining"] != m["gaps"]: problems.append(f"{name}: filled + remaining != gaps")
            if m["completion_pct"] != int(100 * m["filled"] / m["gaps"] + 0.5): problems.append(f"{name}: completion %")
            if segs != {k: F(m[k]) for k in ["oracle_delivered", "filled", "remaining"]}: problems.append(f"{tag} row {name} segments {segs}")
            if pc != f"{m['completion_pct']}%gap completion": problems.append(f"{tag} row {name} '{pc}'")
            if not all(fits): problems.append(f"{tag} row {name} a shown count label is clipped")
            if m["completion_pct"] > last: problems.append(f"{tag} rows not sorted at {name}")
            last = m["completion_pct"]
        for k in msum:
            if msum[k] != s[k]: problems.append(f"module rows sum {k}={msum[k]} vs total {s[k]}")
        # UI only section: count, share, per-module bars sum to the total, sorted most first
        ui = pg.evaluate("""({n:uiN.textContent,est:uiEst.textContent,crit:!!document.querySelector('#ui .crit'),
            rows:[...document.querySelectorAll('.urow')].map(r=>[r.querySelector('.name').textContent,r.querySelector('.ubar').textContent]),
            clip:[...document.querySelectorAll('.urow .name')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)})""")
        if ui["n"] != F(s["ui_only"]): problems.append(f"{tag} UI only number {ui['n']}")
        if not ui["crit"]: problems.append(f"{tag} UI only critical note missing")
        e = s.get("ui_only_estimate")
        if not ui["est"].startswith("Current count."): problems.append(f"{tag} UI only estimate '{ui['est']}'")  # no final number on the page (design since 2026-12-04)
        want_ui = [[m["name"], F(m["ui_only"])] for m in sorted(shown, key=lambda m: (-m["ui_only"], m["name"])) if m["ui_only"] > 0]
        if ui["rows"] != want_ui: problems.append(f"{tag} UI only rows {ui['rows']}")
        if sum(int(v.replace(",", "")) for _, v in ui["rows"]) != s["ui_only"]: problems.append(f"{tag} UI only rows do not sum to {s['ui_only']}")
        if ui["clip"]: problems.append(f"{tag} UI only clipped text {ui['clip']}")
        pg.screenshot(path=f"{shots}/{prefix}index-{tag}-1-headline.png")
        pg.evaluate("document.querySelectorAll('.mrow')[0].click()"); pg.wait_for_timeout(700)
        pg.evaluate("document.getElementById('modules').scrollIntoView()"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{shots}/{prefix}index-{tag}-2-modules.png")
        panel = pg.evaluate("[...document.querySelectorAll('#dStats .stat')].map(e=>[e.querySelector('.k').textContent,e.querySelector('.v').textContent])")
        m0 = mods[rows[0][0]]
        want = [["Total tasks", F(m0["total"])], ["Oracle-delivered skills", F(m0["oracle_delivered"])], ["Gaps filled", F(m0["filled"])],
                ["Remaining gaps", F(m0["remaining"])], ["Gap completion", f"{m0['completion_pct']}%"]]
        if panel != want: problems.append(f"{tag} module panel {panel}")
        pg.evaluate("document.getElementById('ui').scrollIntoView()"); pg.wait_for_timeout(1400)
        pg.screenshot(path=f"{shots}/{prefix}index-{tag}-3-ui-only.png")
        if pg.evaluate("!!document.getElementById('trend')"): problems.append(f"{tag} trend graph should be gone")
        hist = d.get("history") or pg.evaluate("fetch('data/history.json',{cache:'no-store'}).then(r=>r.json())")
        if len({h['date'] for h in hist}) != len(hist): problems.append("history has two points for one day")
        ow = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        if ow > 0: problems.append(f"{tag} index horizontal overflow {ow}px")
        pg.screenshot(path=f"{shots}/{prefix}index-{tag}-full.png", full_page=True)
        texts = {"index.html": pg.evaluate("document.body.innerText")}
        # story: a slideshow; check it moves on by itself, then shoot every slide
        pg.goto(url("story.html")); pg.wait_for_timeout(7400)
        if pg.evaluate("document.body.dataset.slide") != "1": problems.append(f"{tag} story did not auto-advance")
        n = pg.evaluate("document.querySelectorAll('.slide').length")
        got = {}
        for i in range(n):
            pg.evaluate(f"storyPause(); storyGo({i})"); pg.wait_for_timeout(4200)
            sid = pg.evaluate("document.querySelector('.slide.active').getAttribute('aria-label')").lower().replace(" ", "-")
            pg.screenshot(path=f"{shots}/{prefix}story-{tag}-{i+1}-{sid}.png")
            clip = pg.evaluate("(()=>{const a=document.querySelector('.slide.active');return a.scrollHeight-a.clientHeight})()")
            if clip > 2: problems.append(f"{tag} story slide {i+1} is cut off by {clip}px")
            k = {1: "n1", 2: "n2", 4: "n3", 5: "n4"}.get(i)
            if k: got[k] = pg.evaluate(f"{k}.textContent")
        for k, v in [("n1", s["oracle_delivered"]), ("n2", s["gaps"]), ("n3", s["filled"]), ("n4", s["remaining"])]:
            if got.get(k) != F(v): problems.append(f"{tag} story {k}={got.get(k)} expected {v}")
        nums = pg.evaluate("""({txt:document.getElementById('stage').innerText,proj:projText.textContent,
            ks:[...document.querySelectorAll('[data-k]')].map(e=>[e.dataset.k,e.textContent])})""")
        for k, t in nums["ks"]:
            if t != F(s[k]): problems.append(f"{tag} story data-k {k}={t} expected {s[k]}")
        if f"{F(s['ui_only'])} have been identified so far as UI only; the other {F(s['remaining'] - s['ui_only'])} are still to be worked on" not in nums["proj"]:
            problems.append(f"{tag} story ETA '{nums['proj']}'")
        texts["story.html"] = nums["txt"]
        ow = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        if ow > 0: problems.append(f"{tag} story horizontal overflow {ow}px")
        # technical: each section
        pg.goto(url("technical.html")); pg.wait_for_timeout(800)
        secs = pg.evaluate("['top',...[...document.querySelectorAll('section.blk')].map(s=>s.id)]")
        for i, sid in enumerate(secs):
            if sid != "top":
                pg.evaluate(f"document.getElementById('{sid}').scrollIntoView({{behavior:'auto'}})")
            pg.wait_for_timeout(2600)
            pg.screenshot(path=f"{shots}/{prefix}technical-{tag}-{i+1}-{sid}.png")
        t = pg.evaluate("""({ks:[...document.querySelectorAll('[data-k]')].map(e=>[e.dataset.k,e.textContent]),
            foot:[...document.querySelectorAll('#tfoot td')].map(e=>e.textContent),
            rows:[...document.querySelectorAll('#tbody tr')].map(r=>[...r.cells].slice(0,9).map(c=>c.textContent)),
            pj:pjLine.textContent, method:pjMethod.textContent, pjl:[...document.querySelectorAll('#pjList li')].map(l=>l.textContent),
            bars:[...document.querySelectorAll('.mbar')].filter(b=>b.getBoundingClientRect().width<1 && b.dataset.w>0).length,
            txt:document.body.innerText})""")
        texts["technical.html"] = t["txt"]
        for k, v in t["ks"]:
            if v != F(s[k]): problems.append(f"{tag} technical data-k {k}={v} expected {s[k]}")
        cols = ["gaps", "filled", "tested", "written", "blocked", "ui_only", "remaining"]
        sums = [0] * len(cols)
        for r in t["rows"]:
            m = mods[r[0]]
            for j, c in enumerate(cols):
                v = int(r[j+1].replace(",", "")); sums[j] += v
                if v != m[c]: problems.append(f"{tag} row {r[0]} {c}={v} expected {m[c]}")
            if r[8] != f"{m['completion_pct']}%": problems.append(f"{tag} row {r[0]} completion {r[8]}")
        for j, c in enumerate(cols):
            if sums[j] != s[c]: problems.append(f"{tag} rows sum {c}={sums[j]} vs total {s[c]}")
            if t["foot"][j+1].replace(",", "") != str(s[c]): problems.append(f"{tag} footer {c}={t['foot'][j+1]}")
        if pj and t["pj"] not in (pj["line"] + ".", pj.get("bullet")): problems.append(f"{tag} technical projection '{t['pj']}'")  # hand-set projection shows its bullet
        if pj and f"about {pj['expected_text']} gaps filled" not in pj["line"]: problems.append("projection line is not the single expected number")
        if pj and t["method"] != pj["method"]: problems.append(f"{tag} technical method note")
        if sum(1 for l in t["pjl"] if "no trend yet" not in l) != d["modules_with_projection"]: problems.append(f"{tag} module projections count")
        if t["bars"]: problems.append(f"{tag} technical {t['bars']} empty bars")
        ow = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        if ow > 0: problems.append(f"{tag} technical horizontal overflow {ow}px")
        pg.screenshot(path=f"{shots}/{prefix}technical-{tag}-full.png", full_page=True)
        # old wording must be gone from what the pages show
        for pname, txt in texts.items():
            low = txt.lower()
            for w in ["skills before", "skills available now", "not started", "written, live test pending", "supported", "pending", "screen-only", "failed"]:
                if w in low: problems.append(f"{tag} {pname} still says '{w}'")
            if re.search(r"\bopen\b", low): problems.append(f"{tag} {pname} still says 'open'")
            if re.search(r"\b(complete|done)\b", low.replace("more tokens to complete", "")): problems.append(f"{tag} {pname} says complete/done")
            if pname != "technical.html":
                for w in ["blocked", "written", "failed", "not yet worked"]:
                    if w in low: problems.append(f"{tag} {pname} still says '{w}'")
        # links: every href on every page resolves
        for p in ["index.html", "story.html", "technical.html"]:
            pg.goto(url(p)); pg.wait_for_timeout(300)
            hrefs = pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
            for h in hrefs:
                if h.startswith("#"):
                    if not pg.evaluate(f"!!document.getElementById('{h[1:]}')"): problems.append(f"{p} anchor {h} missing")
                    continue
                if "://" in h or h.startswith("/"): problems.append(f"{p} non-relative link {h}")
                target = h.split("#")[0]
                if local:
                    if not (data_dir / target).is_file(): problems.append(f"{p} link {h} missing file")
                else:
                    st = pg.evaluate(f"fetch('{target}').then(r=>r.status)")
                    if st != 200: problems.append(f"{p} link {h} status {st}")
            # click each nav link and check where it lands
            for h in ["index.html", "story.html", "technical.html"]:
                pg.goto(url(p)); pg.click(f".topnav a.lnk[href='{h}']"); pg.wait_for_load_state()
                if not pg.url.split("?")[0].split("#")[0].endswith(h): problems.append(f"nav from {p} to {h} landed on {pg.url}")
        pg.goto(url("index.html")); pg.click("a.howbtn"); pg.wait_for_load_state()
        if not pg.url.split("#")[0].endswith("story.html"): problems.append("See how it works button broken")
        pg.goto(url("story.html")); pg.wait_for_timeout(500); pg.evaluate("storyPause(); storyGo(5)"); pg.wait_for_timeout(1500)
        pg.click("a.btn.primary"); pg.wait_for_load_state()
        if not pg.url.endswith("technical.html"): problems.append("technical details button broken")
        if errs: problems.append(f"{tag} console errors: {errs[:5]}")
        ctx.close()
    # reduced motion: numbers final straight away
    ctx = br.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
    pg = ctx.new_page(); pg.goto(url("story.html")); pg.wait_for_timeout(500)
    pg.evaluate("storyGo(4)"); pg.wait_for_timeout(400)
    if pg.evaluate("n3.textContent") != f"{s['filled']:,}": problems.append("reduced motion: n3 not final")
    pg.screenshot(path=f"{shots}/{prefix}story-reduced-motion-after.png")
    ctx.close()
    # every page in every theme; the picker; the choice is kept across pages
    BG = {"night": "rgb(7, 11, 24)", "dusk": "rgb(16, 8, 24)", "light": "rgb(246, 245, 242)"}
    for theme in ["night", "dusk", "light"]:
        for vw, vh, tag in [(1440, 900, "desktop"), (390, 844, "phone")]:
            ctx = br.new_context(viewport={"width": vw, "height": vh})
            ctx.add_init_script(f"try{{localStorage.setItem('fscr-theme','{theme}')}}catch(e){{}}")
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            for page in ["index.html", "story.html", "technical.html"]:
                pg.goto(url(page)); pg.wait_for_timeout(900)
                got = pg.evaluate("[document.documentElement.dataset.theme, getComputedStyle(document.documentElement).backgroundColor, !!document.querySelector('.bg canvas'), !!document.querySelector('.themepick')]")
                if got[0] != theme or got[1] != BG[theme]: problems.append(f"{theme} {tag} {page}: theme {got[0]} bg {got[1]}")
                if not got[2] or not got[3]: problems.append(f"{theme} {tag} {page}: background or picker missing")
                ow = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                if ow > 0: problems.append(f"{theme} {tag} {page}: sideways overflow {ow}px")
            pg.goto(url("index.html")); pg.wait_for_timeout(1500)
            pg.screenshot(path=f"{shots}/{prefix}theme-{theme}-{tag}-index.png")
            pg.click("#rows .mrow"); pg.wait_for_timeout(900)
            pg.screenshot(path=f"{shots}/{prefix}theme-{theme}-{tag}-index-modules.png", full_page=True)
            pg.goto(url("story.html")); pg.wait_for_timeout(500)
            for i in [0, 3, 4]:
                pg.evaluate(f"storyPause(); storyGo({i})"); pg.wait_for_timeout(4000)
                pg.screenshot(path=f"{shots}/{prefix}theme-{theme}-{tag}-story-{i+1}.png")
            pg.goto(url("technical.html")); pg.wait_for_timeout(800)
            for sid in ["outcomes", "modules"]:
                pg.evaluate(f"document.getElementById('{sid}').scrollIntoView()"); pg.wait_for_timeout(2200)
                pg.screenshot(path=f"{shots}/{prefix}theme-{theme}-{tag}-technical-{sid}.png")
            if errs: problems.append(f"{theme} {tag} page errors: {errs[:3]}")
            ctx.close()
    # picker: open it, choose Dusk, then Light; the choice must follow to the next page
    ctx = br.new_context(viewport={"width": 1440, "height": 900}); pg = ctx.new_page()
    pg.goto(url("index.html")); pg.wait_for_timeout(600)
    if pg.evaluate("document.documentElement.dataset.theme") != "night": problems.append("default theme is not night")
    pg.click(".themepick"); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{shots}/{prefix}theme-picker-open.png", clip={"x": 1040, "y": 0, "width": 400, "height": 230})
    pg.click(".thememenu button[data-t='dusk']"); pg.wait_for_timeout(300)
    if pg.evaluate("document.documentElement.dataset.theme") != "dusk": problems.append("picker did not set dusk")
    pg.click(".topnav a.lnk[href='technical.html']"); pg.wait_for_load_state(); pg.wait_for_timeout(300)
    if pg.evaluate("document.documentElement.dataset.theme") != "dusk": problems.append("dusk not kept on the next page")
    pg.click(".themepick"); pg.keyboard.press("ArrowDown"); pg.keyboard.press("Enter"); pg.wait_for_timeout(300)
    if pg.evaluate("document.documentElement.dataset.theme") != "light": problems.append("keyboard choice in picker failed")
    pg.click(".themepick"); pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    if pg.evaluate("document.querySelector('.thememenu').classList.contains('open')"): problems.append("Escape did not close the picker")
    ctx.close()
    br.close()

print(json.dumps({"oracle_delivered": s["oracle_delivered"], "filled": s["filled"], "remaining": s["remaining"],
                  "total": s["total"], "completion_pct": s["completion_pct"], "eta": (pj or {}).get("eta"),
                  "eta_remaining": s["eta_remaining"], "ui_only": s["ui_only"]}))
print("PROBLEMS:" if problems else "ALL CHECKS PASSED")
for p in problems: print(" -", p)

"""Northbrew automated checks.

Run from the project folder:
    python3 -m http.server 8000          (in one terminal)
    python3 tests/run_tests.py           (in another)

Needs: pip install playwright && python3 -m playwright install chromium
Optional: npm install axe-core (in tests/) for the accessibility scan.
Each check prints PASS or FAIL. Results are also saved to tests/last-run.json.
"""
import asyncio, json, re, sys
from pathlib import Path
from playwright.async_api import async_playwright

BASE = "http://localhost:8000/"
HERE = Path(__file__).parent
SRC = (HERE.parent / "index.html").read_text(encoding="utf-8")
AXE = HERE / "node_modules" / "axe-core" / "axe.min.js"
results = []


def check(name, ok, detail=""):
    results.append({"test": name, "pass": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail and not ok else ""))


def with_config(cfg):
    """Return the page HTML with a different SITE CONFIG block."""
    return re.sub(r'(<script type="application/json" id="site-config">)(.*?)(</script>)',
                  lambda m: m.group(1) + json.dumps(cfg) + m.group(3), SRC, flags=re.S)


async def page_with(browser, w, h, html=None, js=True, reduced=False):
    ctx = await browser.new_context(viewport={"width": w, "height": h}, java_script_enabled=js,
                                    reduced_motion="reduce" if reduced else "no-preference")
    pg = await ctx.new_page()
    pg.errors, pg.failed = [], []
    pg.on("console", lambda m: pg.errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: pg.errors.append(str(e)))
    pg.on("requestfailed", lambda r: pg.failed.append(r.url))
    if html is not None:
        await pg.route(BASE, lambda route: route.fulfill(status=200, content_type="text/html; charset=utf-8", body=html))
    await pg.goto(BASE)
    await pg.wait_for_timeout(300)
    return ctx, pg


async def tap(pg, sel):
    """Scroll instantly, then click. (Playwright's own scroll can fight CSS smooth scrolling.)"""
    loc = pg.locator(sel).first
    await loc.evaluate("e => e.scrollIntoView({block: 'center', behavior: 'instant'})")
    await loc.click()


async def heading_in_view(pg, sel):
    return await pg.evaluate(f"""(() => {{const r=document.querySelector('{sel}').getBoundingClientRect();
        return r.top >= -2 && r.top < innerHeight*0.5}})()""")


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # ---------- Layout at the four widths ----------
        for w, h in [(360, 640), (390, 844), (768, 1024), (1440, 900)]:
            ctx, pg = await page_with(b, w, h)
            await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
            await pg.wait_for_timeout(800)
            ov = await pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            check(f"{w}px: no horizontal overflow", ov <= 0, ov)
            broken = await pg.evaluate("[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)")
            check(f"{w}px: every photo loads", not broken, broken)
            check(f"{w}px: no console errors or failed requests", not pg.errors and not pg.failed, pg.errors + pg.failed)
            clipped = await pg.evaluate("""[...document.querySelectorAll('.item')].filter(li=>{
                const p=li.querySelector('.price').getBoundingClientRect(), n=li.querySelector('.item-name').getBoundingClientRect();
                return p.right>innerWidth+0.5 || p.left<0 || n.right>p.left+0.5 && Math.abs(n.top-p.top)<4}).map(li=>li.id)""")
            check(f"{w}px: menu names and prices fit, none overlap", not clipped, clipped)
            small = await pg.evaluate("""[...document.querySelectorAll('.item-name,.item .price,.item-desc')].filter(e=>parseFloat(getComputedStyle(e).fontSize)<15).length""")
            check(f"{w}px: menu text is at least 15px", small == 0, small)
            targets = await pg.evaluate("""[...document.querySelectorAll('a,button,summary')].filter(e=>{const r=e.getBoundingClientRect();
                return r.width>0 && r.height>0 && !e.classList.contains('skip') && r.height<40 && !e.closest('p')}).map(e=>e.textContent.trim().slice(0,30))""")
            check(f"{w}px: tap targets at least 40px tall (links inside sentences excepted)", not targets, targets)
            if w in (360, 390):
                pass
            if w >= 900:
                fit = await pg.evaluate("(()=>{const f=document.querySelector('.hero-frame').getBoundingClientRect(),t=document.querySelector('.hero-actions').getBoundingClientRect();return t.bottom<=f.bottom-24})()")
                check(f"{w}px: hero buttons sit fully inside the photo frame", fit)
            if w in (360, 390):
                cta = await pg.evaluate("(()=>{const r=document.querySelector('.hero .btn').getBoundingClientRect();return r.bottom<=innerHeight})()")
                check(f"{w}x{h}: 'View the menu' visible without scrolling", cta)
            await pg.screenshot(path=str(HERE / "screenshots" / f"full-{w}.jpg"), full_page=True, type="jpeg", quality=80)
            await ctx.close()

        # ---------- Navigation and anchors ----------
        for w, h in [(390, 844), (1440, 900)]:
            ctx, pg = await page_with(b, w, h)
            missing = await pg.evaluate("""[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href'))
                .filter(h=>h.length>1 && !document.getElementById(h.slice(1)))""")
            check(f"{w}px: every # link has a target", not missing, missing)
            await tap(pg, ".hero .btn"); await pg.wait_for_timeout(900)
            check(f"{w}px: 'View the menu' jumps to the menu", await heading_in_view(pg, "#menu-title"))
            for cat in ["coffee", "non-coffee", "food"]:
                await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(300)
                await tap(pg, f'.from a[href="#menu-{cat}"]'); await pg.wait_for_timeout(900)
                check(f"{w}px: '{cat}' link reaches its heading", await heading_in_view(pg, f"#menu-{cat}"))
            if w == 390:
                for cat in ["coffee", "non-coffee", "food"]:
                    await tap(pg, f'.menu-tabs a[href="#menu-{cat}"]'); await pg.wait_for_timeout(900)
                    vis = await pg.evaluate(f"""(()=>{{const t=document.querySelector('.menu-tabs').getBoundingClientRect(),
                        hd=document.querySelector('#menu-{cat}').getBoundingClientRect();return hd.top>=t.bottom-2 && hd.top<innerHeight/2}})()""")
                    check(f"390px: sticky menu tab '{cat}' shows its heading below the tab bar", vis)
            links = [("Menu", "#menu-title"), ("Space", "#space")] + ([("Visit", "#visit-title")] if w < 720 else [])
            for label, target in links:
                await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(300)
                await tap(pg, f'.nav a:text-is("{label}")'); await pg.wait_for_timeout(900)
                check(f"{w}px: header link '{label}' works", await heading_in_view(pg, target))
            if w == 1440:
                await pg.evaluate("scrollTo(0,0)")
                await tap(pg, '.nav .btn'); await pg.wait_for_timeout(900)
                check("1440px: 'Visit us' button jumps to Visit", await heading_in_view(pg, "#visit-title"))
            await ctx.close()

        # ---------- One source for prices ----------
        ctx, pg = await page_with(b, 1440, 900)
        menu = await pg.evaluate("Object.fromEntries([...document.querySelectorAll('.item')].map(li=>[li.id,li.querySelector('.price').textContent]))")
        dupes = {k: v for k, v in menu.items() if SRC.count(f">{v}<") != 1 and list(menu.values()).count(v) == 1}
        check("Each unique price is written once in the HTML", not dupes, dupes)
        check("Favourite captions contain no typed prices", not re.search(r'fav-price[^>]*>₱', SRC))
        frm = await pg.evaluate("Object.fromEntries([...document.querySelectorAll('[data-from]')].map(e=>[e.dataset.from,e.textContent]))")
        check("Starting prices are computed from the menu", frm == {"coffee": "from ₱95", "non-coffee": "from ₱145", "food": "from ₱110"}, frm)
        favs = await pg.evaluate("""[...document.querySelectorAll('[data-item]')].map(a=>{const li=document.getElementById('item-'+a.dataset.item);
            const c=a.closest('figcaption');return [a.textContent===li.querySelector('.item-name').textContent,
            c.querySelector('.fav-price').textContent===li.querySelector('.price').textContent]})""")
        check("Favourites match their menu items", all(all(x) for x in favs), favs)
        await ctx.close()
        ctx, pg = await page_with(b, 1440, 900, html=SRC.replace('<span class="price">₱110</span>', '<span class="price">₱125</span>'))
        fav = await pg.text_content('[data-item="butter-croissant"] ~ .fav-price')
        frm = await pg.text_content('[data-from="food"]')
        check("Changing one menu price updates the favourite and 'from' price", fav == "₱125" and frm == "from ₱125", f"{fav} / {frm}")
        await ctx.close()

        # ---------- Hours and honesty ----------
        low = SRC.lower()
        check("No 'open now' style label", not re.search(r"open now|closed now|opens in", low))
        for phrase in ["add to cart", "order now", "checkout", "book a table", "reserve a table", "allergen-free", "allergy-safe", "gluten-free", "testimonial"]:
            check(f"No '{phrase}' on the page", phrase not in low)
        check("noindex is set", '<meta name="robots" content="noindex">' in SRC)
        check("Concept notice is in the footer", "fictional portfolio concept" in SRC.split("<footer")[1])
        check("No form posts anywhere", "<form" not in low)

        # ---------- Demo mode ----------
        ctx, pg = await page_with(b, 390, 844)
        await tap(pg, "#demo-directions summary"); await pg.wait_for_timeout(200)
        txt = await pg.text_content("#demo-directions .act-panel")
        check("Demo: Get directions explains there's no real location", await pg.is_visible("#demo-directions .act-panel") and "concept" in txt)
        check("Demo: no map or Messenger links exist", await pg.evaluate("![...document.links].some(a=>/maps|m\\.me|messenger|tel:/.test(a.href))"))
        await tap(pg, "#demo-ask summary"); await pg.wait_for_timeout(200)
        check("Demo: question panel says nothing is sent", "doesn't send anything" in await pg.text_content("#demo-ask .act-panel"))
        await tap(pg, "#demo-ask [data-copy]"); await pg.wait_for_timeout(300)
        st = await pg.text_content("#demo-ask .copy-status")
        check("Demo: Copy message gives feedback (copied, or select-and-copy fallback)", bool(st.strip()), st)
        await ctx.close()

        # ---------- Live mode with test values ----------
        good = {"mode": "live", "mapUrl": "https://maps.example.test/northbrew", "messengerUrl": "https://m.example.test/northbrew", "phone": "+63 900 000 0000"}
        ctx, pg = await page_with(b, 390, 844, html=with_config(good))
        hrefs = await pg.evaluate("[...document.querySelectorAll('#visit-actions a')].map(a=>a.getAttribute('href'))")
        check("Live: valid values become real links", hrefs == [good["mapUrl"], good["messengerUrl"], "tel:+639000000000"], hrefs)
        check("Live: demo panels are gone", await pg.evaluate("!document.querySelector('#demo-directions,#demo-ask')"))
        check("Live: phone number is also shown as text", "+63 900 000 0000" in await pg.text_content("#visit-actions"))
        await ctx.close()
        for label, cfg in [("missing values", {"mode": "live"}),
                           ("unsafe values", {"mode": "live", "mapUrl": "http://maps.example.test", "messengerUrl": "javascript:alert(1)", "phone": "call me"})]:
            ctx, pg = await page_with(b, 390, 844, html=with_config(cfg))
            n = await pg.evaluate("document.querySelectorAll('#visit-actions a,#visit-actions summary').length")
            hidden = await pg.evaluate("document.getElementById('visit-actions').hidden")
            check(f"Live with {label}: no buttons shown (fails closed)", n == 0 and hidden, n)
            await ctx.close()
        ctx, pg = await page_with(b, 390, 844, html=with_config({"mode": "live", "mapUrl": "https://maps.example.test/x"}))
        n = await pg.evaluate("[...document.querySelectorAll('#visit-actions a')].map(a=>a.textContent)")
        check("Live with only a map link: only Get directions shows", n == ["Get directions"], n)
        await ctx.close()

        # ---------- Without JavaScript ----------
        ctx, pg = await page_with(b, 390, 844, js=False)
        check("No JS: full menu is visible", await pg.evaluate("document.querySelectorAll('.item').length") == 10 and await pg.is_visible("#item-chicken-sandwich"))
        await tap(pg, ".hero .btn"); await pg.wait_for_timeout(500)
        check("No JS: 'View the menu' still jumps to the menu", await heading_in_view(pg, "#menu-title"))
        await tap(pg, "#demo-directions summary"); await pg.wait_for_timeout(200)
        check("No JS: Get directions explanation still opens", await pg.is_visible("#demo-directions .act-panel"))
        check("No JS: favourites still name and link their items", await pg.text_content('[data-item="house-latte"]') == "House Latte")
        await ctx.close()

        # ---------- Keyboard and focus ----------
        ctx, pg = await page_with(b, 1440, 900)
        await pg.keyboard.press("Tab")
        check("Keyboard: first Tab reaches 'Skip to the menu'", await pg.evaluate("document.activeElement.classList.contains('skip')"))
        await pg.keyboard.press("Enter"); await pg.wait_for_timeout(900)
        check("Keyboard: skip link moves to the menu", await heading_in_view(pg, "#menu-title"))
        await pg.evaluate("scrollTo(0,0); document.activeElement.blur()")
        no_outline, seen = [], 0
        for _ in range(60):
            await pg.keyboard.press("Tab")
            info = await pg.evaluate("""(()=>{const e=document.activeElement;if(!e||e===document.body)return null;const s=getComputedStyle(e);
                return [e.textContent.trim().slice(0,25), s.outlineStyle!=='none' && parseFloat(s.outlineWidth)>=2]})()""")
            if info:
                seen += 1
                if not info[1]: no_outline.append(info[0])
        check(f"Keyboard: all {seen} focused controls show a visible outline", seen > 15 and not no_outline, no_outline)
        await ctx.close()

        ctx, pg = await page_with(b, 390, 844, reduced=True)
        sb = await pg.evaluate("getComputedStyle(document.documentElement).scrollBehavior")
        check("Reduced motion: smooth scrolling is off", sb == "auto", sb)
        await ctx.close()

        # ---------- Images ----------
        no_alt = await asyncio.to_thread(lambda: re.findall(r'<img(?![^>]*\balt="[^"]{8,})[^>]*>', SRC))
        check("Every photo has descriptive alt text", not no_alt, no_alt)
        check("Below-the-fold photos are lazy-loaded", SRC.count('loading="lazy"') == 5)
        check("Every photo has width and height (no layout shift)", all('width="' in t and 'height="' in t for t in re.findall(r"<img[^>]*>", SRC)))

        # ---------- Round three: layout, questions, sharing, printing ----------
        for w, h in [(900, 700), (1024, 768), (1440, 900), (1920, 1080), (2560, 1300)]:
            ctx, pg = await page_with(b, w, h)
            # The barista's face spans 41-58% across and 13-52% down hero-counter.webp.
            # Work out where that lands on screen after object-fit: cover, then compare.
            gap = await pg.evaluate("""(()=>{
                const i=document.querySelector('.hero-photo'), r=i.getBoundingClientRect();
                const k=Math.max(r.width/1500, r.height/1000), pos=parseFloat(getComputedStyle(i).objectPosition)/100;
                const faceLeft=r.left+(r.width-1500*k)*pos+0.41*1500*k;
                const right=Math.max(...[...document.querySelectorAll('.hero .ln,.hero-lede,.hero .btn')].map(e=>{
                    const g=document.createRange(); g.selectNodeContents(e); return g.getBoundingClientRect().right}));
                return Math.round(faceLeft-right)})()""")
            check(f"{w}px: hero text stays clear of the barista's face", gap > 0, f"{gap}px gap")
            ov = await pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            check(f"{w}px: no horizontal overflow (extra widths)", ov <= 0, ov)
            await ctx.close()
        widths = []
        for w in (1240, 1440, 1920, 2560):
            ctx, pg = await page_with(b, w, 900)
            widths.append(await pg.evaluate("document.querySelector('.from').getBoundingClientRect().width"))
            await ctx.close()
        check("Content never gets narrower on a wider screen", widths == sorted(widths), widths)

        ctx, pg = await page_with(b, 1440, 900)
        lefts = await pg.evaluate("""['.logo','#hero-title','.from a','#favs-title','.space-wide','#space-title','#visit-title','.faq h3','.foot .logo']
            .map(s=>Math.round(document.querySelector(s).getBoundingClientRect().left))""")
        check("1440px: logo, headline and section titles share one left edge", max(lefts) - min(lefts) <= 1, lefts)
        hs = await pg.evaluate("[...document.querySelectorAll('.fav img')].map(i=>Math.round(i.getBoundingClientRect().height))")
        check("1440px: both favourite photos are the same height", abs(hs[0] - hs[1]) <= 2, hs)
        today = await pg.evaluate("[document.querySelectorAll('.hours .today').length, document.querySelectorAll('.today-tag').length]")
        check("Hours: exactly one row is marked Today", today == [1, 1], today)
        days = await pg.evaluate("[...document.querySelectorAll('.hours [data-days]')].flatMap(r=>r.dataset.days.split(' ')).sort().join('')")
        check("Hours: every day of the week is covered once", days == "0123456", days)
        squash = "s=>s.replace(/\\s/g,'')"
        same = await pg.evaluate("(()=>{const q=" + squash + """;const f=q(document.querySelector('.foot-hours').textContent);
            return [...document.querySelectorAll('.hours td')].every(td=>f.includes(q(td.textContent)))})()""")
        check("Hours: the footer matches the table", same)
        await tap(pg, ".faq-list summary"); await pg.wait_for_timeout(200)
        check("Questions: tapping one opens its answer", await pg.is_visible(".faq-list details p"))
        check("Questions: answers are labelled as samples", "Sample answers" in await pg.text_content(".faq-note"))
        await tap(pg, ".card-foot .btn"); await pg.wait_for_timeout(900)
        check("Menu ends with a working link to hours and directions", await heading_in_view(pg, "#visit-title"))
        await tap(pg, ".maker-actions [data-copy-text]"); await pg.wait_for_timeout(300)
        check("Footer: Copy email gives feedback", bool((await pg.text_content(".maker-actions [role=status]")).strip()))
        await ctx.close()

        ctx, pg = await page_with(b, 390, 844)
        for cat in ["coffee", "non-coffee", "food"]:
            await tap(pg, f'.menu-tabs a[href="#menu-{cat}"]'); await pg.wait_for_timeout(900)
            cur = await pg.evaluate("[...document.querySelectorAll('.menu-tabs [aria-current]')].map(a=>a.getAttribute('href'))")
            check(f"390px: menu bar highlights '{cat}'", cur == [f"#menu-{cat}"], cur)
        await ctx.close()

        ctx, pg = await page_with(b, 1440, 900)
        pdf = await pg.pdf(prefer_css_page_size=True)
        pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
        check("Printing gives the menu card on one A4 page", pages == 1, f"{pages} pages")
        await pg.evaluate("""(()=>{const l=document.querySelector('#item-espresso');
            for(let i=0;i<4;i++){const c=l.cloneNode(true);c.id='item-extra-'+i;l.parentElement.append(c)}})()""")
        pdf = await pg.pdf(prefer_css_page_size=True)
        pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
        check("Printing still fits one page with 14 menu items", pages == 1, f"{pages} pages")
        await pg.emulate_media(media="print")
        check("Printing hides everything except the menu", await pg.is_visible(".card") and not await pg.is_visible(".hero") and not await pg.is_visible(".foot"))
        await ctx.close()

        for tag in ["og:title", "og:description", "og:type", "og:image:alt"]:
            check(f"Link preview: {tag} is set", f'<meta property="{tag}" content="' in SRC)
        check("Link preview: the share image file exists", (HERE.parent / "assets/photos/share.jpg").exists())
        live = re.sub(r"<!--.*?-->", "", SRC, flags=re.S)
        og = re.search(r'property="og:image" content="([^"]*)"', live)
        check("Link preview: the picture has a full https address", og is not None and og[1].startswith("https://") and og[1].endswith("/assets/photos/share.jpg"), og and og[1])
        check("No third-party scripts, styles or images", not re.search(r'<(script|link|img|iframe)[^>]+(src|href)="(https?:)?//',
              live.replace('<link rel="canonical" href="https://', "")))  # canonical only names this page; nothing loads

        # ---------- Chat helper ----------
        async def ask(pg, text):
            await pg.fill("#chat-input", text); await pg.press("#chat-input", "Enter")
            return " ".join((await pg.locator(".said").last.inner_text()).split())
        ctx, pg = await page_with(b, 1440, 900)
        sent = []
        pg.on("request", lambda r: sent.append(r.url))
        await pg.click(".chat-open"); await pg.wait_for_timeout(300)
        hello = await pg.locator(".said").first.inner_text()
        check("Chat: says it's automatic and that answers are samples", "automatic helper" in hello and "sample answers" in hello, hello)
        for q, want in [("how much is matcha?", ["Matcha Latte", "₱170"]), ("latte", ["House Latte", "Spanish Latte", "Matcha Latte"]),
                        ("magkano ang croissant", ["Butter Croissant", "₱110"]), ("under 150", ["Espresso", "Americano", "Butter Croissant", "Hot Chocolate"]),
                        ("open on sunday?", ["Sunday: 9 AM – 8 PM"]), ("what time do you close", ["Monday to Thursday", "Friday to Sunday"]),
                        ("saan kayo", ["Session Road"]), ("do you take GCash?", ["GCash"]), ("is there wi-fi", ["Wi-Fi is free"]),
                        ("I have a nut allergy, is the latte ok?", ["ask our team before you order"]), ("are you an AI?", ["not a person or an AI"]),
                        ("what's the weather", ["I don't have an answer"])]:
            got = await ask(pg, q)
            check(f"Chat: '{q}' gets the right answer", all(w in got for w in want), got)
        await ask(pg, "<img src=x onerror=alert(1)>")
        check("Chat: typed code is shown as text, never run", await pg.evaluate("document.querySelectorAll('.chat-log img').length") == 0 and not pg.errors, pg.errors)
        check("Chat: nothing typed is sent anywhere", not [u for u in sent if "/assets/" not in u], sent)
        await pg.keyboard.press("Escape")
        check("Chat: Escape closes it and returns focus to the button", not await pg.is_visible(".chat") and await pg.evaluate("document.activeElement.classList.contains('chat-open')"))
        await ctx.close()
        ctx, pg = await page_with(b, 1440, 900, html=SRC.replace('<span class="price">₱170</span>', '<span class="price">₱199</span>'))
        await pg.click(".chat-open")
        check("Chat: a changed menu price changes its answer", "₱199" in await ask(pg, "matcha"))
        await ctx.close()
        for w, h in [(360, 640), (390, 844)]:
            ctx, pg = await page_with(b, w, h)
            await pg.add_style_tag(content="html{scroll-behavior:auto!important}")
            covered = await pg.evaluate("""(async()=>{const bad=[],b=document.querySelector('.chat-open');
                for(let y=0;y<document.documentElement.scrollHeight;y+=60){scrollTo(0,y);await new Promise(r=>setTimeout(r,40));
                    if(b.classList.contains('away'))continue; const r=b.getBoundingClientRect();
                    for(const p of document.querySelectorAll('.item .price,.from-price')){const q=p.getBoundingClientRect();
                        if(q.right>r.left&&q.left<r.right&&q.bottom>r.top&&q.top<r.bottom)bad.push(p.textContent+'@'+y)}}
                return bad})()""")
            check(f"{w}px: chat button never covers a price", not covered, covered)
            await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(400)
            await pg.click(".chat-open"); await pg.wait_for_timeout(300)
            fits = await pg.evaluate("(()=>{const r=document.querySelector('.chat').getBoundingClientRect();return r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight})()")
            check(f"{w}px: open chat fits the screen", fits)
            await ctx.close()
        ctx, pg = await page_with(b, 390, 844, js=False)
        check("No JS: the chat button stays hidden", not await pg.is_visible(".chat-open"))
        await ctx.close()

        # ---------- axe-core accessibility scan ----------
        if AXE.exists():
            for w, h in [(390, 844), (1440, 900)]:
                ctx, pg = await page_with(b, w, h)
                await pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
                await pg.add_script_tag(path=str(AXE))
                res = await pg.evaluate("axe.run(document,{resultTypes:['violations']})")
                v = [f"{x['id']} ({len(x['nodes'])})" for x in res["violations"]]
                check(f"axe-core at {w}px: no violations", not v, v)
                await pg.click(".chat-open"); await pg.click(".chat-tips button"); await pg.wait_for_timeout(300)
                res = await pg.evaluate("axe.run(document,{resultTypes:['violations']})")
                v = [f"{x['id']} ({len(x['nodes'])})" for x in res["violations"]]
                check(f"axe-core at {w}px with the chat open: no violations", not v, v)
                await ctx.close()
        else:
            print("SKIP axe-core (not installed)")

        await b.close()

    passed = sum(r["pass"] for r in results)
    print(f"\n{passed} of {len(results)} checks passed")
    (HERE / "last-run.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    sys.exit(0 if passed == len(results) else 1)

asyncio.run(main())

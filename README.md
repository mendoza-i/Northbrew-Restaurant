# Northbrew Café — website concept

Project 02 of the Baguio local business web development portfolio.
A fictional specialty café in Baguio City. It's a portfolio concept, not a real business.

**The problem it solves:** Café customers ask the same things over and over: what's on the menu, how much it costs, when the café is open, and where it is. Many local cafés answer with menu photos on Facebook, which are hard to read on a phone. This site puts a readable, typeset menu with peso prices, the hours and directions on one fast page. An owner can share it in their Facebook bio or on a table QR code.

## Run it

```bash
cd northbrew
python3 -m http.server 8000
```

Then open http://localhost:8000. This is the exact command used for every test below.

Open the page through a server, not by double-clicking `index.html`. Some browsers block local photos when a page is opened as a file.

## Files

```
index.html          the whole site: HTML, CSS, JavaScript and the embedded fonts
assets/photos/      the photo files (WebP)
licenses/           font licences (SIL Open Font License)
tests/run_tests.py  87 automated checks (Playwright)
README.md  TESTS.md  ASSETS.md
```

`index.html` is split into labelled sections. Search for `============` to jump between them:
SITE CONFIG → HEADER → HERO → HOUSE FAVOURITES → MENU → THE SPACE → VISIT → FOOTER → script.

## The visitor journey

1. The first screen shows the café's photo, a short headline, **View the menu** and **Find us**. Right under the photo are three links with the starting price of each category ("Coffee from ₱95").
2. **View the menu**, or one of the category links, jumps straight to the right heading. On phones, a category bar stays at the top while the visitor scrolls the menu.
3. **The menu** is set like a printed menu card on a dark counter: centred title, three columns on desktop, dotted lines between each name and its price, 18 px text.
4. House favourites and The space show the food and the room.
5. **Visit** has the hours table, the area, **Get directions** and **Ask a question**.
6. **One footer** holds everything else, in the same colours: the café's links and hours, then your line ("Own a café or restaurant? … Email Ian"), then the concept notice.

## Change things yourself

### A price, name or description

Find the item in the **MENU** section:

```html
<li class="item" id="item-butter-croissant"><span class="item-name">Butter Croissant</span><span class="price">₱110</span><span class="item-desc">Flaky, all-butter, baked each morning.</span></li>
```

Change `₱110` to `₱125` and save. That's the only place the price is written. The script reads it and updates two other spots for you:

- the favourite's caption under the croissant photo
- "Food from ₱…", which is the cheapest item in the category

Check it: run `python3 tests/run_tests.py`. The test "Changing one menu price updates the favourite and 'from' price" proves the chain still works.

### Add a menu item

Copy a whole `<li class="item" …>…</li>` line into the right category and give it a new, unique `id` that starts with `item-` (for example `id="item-ube-latte"`). Keep the price in the form `₱180`.

### Change which items are favourites

In **HOUSE FAVOURITES**, change `data-item="butter-croissant"` to another item's id, without the `item-` part. Also change `href="#item-…"` to match, and swap the photo.

### Opening hours

Change the times in the **HOURS** table in the Visit section, and the two short lines in the footer.

### A photo

Put the new file in `assets/photos/`. In `index.html`, change the `src`, the `width` and `height` (the image's real pixel size, which stops the page from jumping while it loads), and the `alt` text, which describes what is actually in the photo. Write the source and licence in ASSETS.md.

Recommended sizes are listed in ASSETS.md. For the hero, also replace `hero-counter-800.webp` (an 800 px wide copy for phones), or delete the `srcset` and `sizes` attributes. The interior photo has a desktop version (`space-interior.webp`, wide) and a phone crop (`space-interior-phone.webp`), chosen by the `<picture>` element.

### Colours and fonts

The colours are at the top of the first `<style>` block (`--oat`, `--ink`, `--terra`, and so on). Change one value and the whole site follows.

## Demo mode and live mode

At the top of `index.html`:

```html
<script type="application/json" id="site-config">
{ "mode": "demo", "mapUrl": "", "messengerUrl": "", "phone": "" }
</script>
```

- **Demo** (now): **Get directions** opens a note that the café is a concept. **Ask about a group or diet** opens a message the visitor can copy, with a note that nothing is sent. Both work without JavaScript, because they use the HTML `<details>` element.
- **Live** (for a real client): set `"mode": "live"` and fill in only the values the owner has confirmed. For example:

```json
{ "mode": "live",
  "mapUrl": "https://maps.app.goo.gl/…",
  "messengerUrl": "https://m.me/theirpage",
  "phone": "+63 912 345 6789" }
```

Each button appears only if its value is valid: map and Messenger links must start with `https://`, and the phone must be digits, spaces or a leading `+`. Anything empty or invalid stays hidden. This is called **failing closed**: a visitor never sees a button that leads nowhere. The phone number is also shown as text, because `tel:` links don't work on every desktop.

Before a paid launch, tap every live button on a real phone with the owner present.

**Limitation:** with JavaScript turned off, live mode still shows the demo panels, because the switch happens in JavaScript. Very few visitors browse without JavaScript. For a real client, you can delete the two `<details>` blocks and write the real links straight into the HTML.

## Why it's built this way

- **The menu is HTML, not JavaScript data.** Google, screen readers and people with JavaScript off all see the full menu. Only the extras (starting prices, favourite prices, Copy buttons, live mode) need the script.
- **The price is parsed from the text.** `Number("₱1,250".replace(/[^0-9.]/g, ""))` gives `1250`. There's no hidden `data-price` attribute to keep in sync. Pine Haven needed a test to catch duplicate prices; here the duplicates don't exist.
- **One file, with photos beside it.** Fonts are embedded (about 80 KB) so the page never shows a fallback font flash and has no third-party requests. The photos stay separate files: embedding about 500 KB of images would make the HTML slow to load and painful to edit.
- **The peso sign.** Instrument Sans has no ₱ glyph, so a 700-byte font named `Peso` (just that character, cut from Inter) is listed first in the font stack, with `unicode-range: U+20B1`. Without it, every price would mix two fonts.
- **No hamburger menu on phones.** On a café site, a button called "Menu" is ambiguous. Three plain links fit on a 360 px screen. On desktop, "Visit" becomes the dark **Visit us** button, so there's only one way to it in the header.
- **The hero frame grows with its text.** It uses `min-height`, not a fixed `height`. In the first version, a tall browser window pushed **View the menu** out of the frame. A test now checks that the buttons sit inside the photo at 1440 px.
- **Photos at their natural shape.** The interior photo is 1900×710. Cropping it to a square and stretching it made it blurry, so desktop now shows it wide, and phones get a separate sharp crop.
- **Fonts.** Gloock for the name and headings (a heavy, warm serif that reads like a café sign) and Instrument Sans for everything else.

## Deploy (only after you approve)

Cloudflare Pages, free tier:

1. Pages → Create project → Direct upload.
2. Upload `index.html`, `assets/` and `licenses/`. Don't upload `tests/`.
3. Open the `*.pages.dev` link on your phone and test every button.

Keep the `noindex` tag for the portfolio demo. Remove it only for an approved real client site.

**Rollback:** Cloudflare Pages keeps every deployment. Open Deployments, pick the previous one and choose "Rollback to this deployment". Locally, keep each delivered version as a zip, or in git.

## Run the tests

```bash
pip install playwright && python3 -m playwright install chromium
cd tests && npm install axe-core && cd ..
python3 -m http.server 8000 &
python3 tests/run_tests.py
```

## Limitations

- **Photos.** They're free template stock photos, not a real café's. See ASSETS.md before you use them for anything other than this concept.
- **Testing.** Everything was tested in Chromium emulation only. Real phones, Safari, Firefox and screen readers haven't been tested yet.
- **Clipboard in the preview.** In the claude.ai preview, Copy may be blocked by the frame. The page then selects the text and says how to copy it.
- **Directions.** No real map is embedded. Live mode links to the owner's verified Google Maps page.

## Case study (portfolio)

**Northbrew — café and restaurant website concept**
Hospitality · Mobile-first web design · Front-end development

- **Problem:** Local café menus often live in Facebook photo posts. They're hard to read on a phone, prices are missing or out of date, and hours are buried. Customers end up messaging the café with the same questions.
- **Solution:** A one-page café site built around a typeset menu with peso prices, starting prices on the first screen, hours, directions and a simple contact path. It's shareable as one link or QR code.
- **How it's built:** semantic HTML, CSS and vanilla JavaScript in one file. Each price lives in one place, the contact buttons are configurable and fail closed, and the page works without JavaScript.
- **Verified:** 87 automated checks at 360, 390, 768 and 1440 px, axe-core with no violations, and Lighthouse mobile at Performance 99, Accessibility 100 and Best Practices 100.
- **Honest note:** This is a concept for a fictional business. No client, customers or results are claimed.

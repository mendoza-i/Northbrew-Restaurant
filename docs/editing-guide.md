# Editing guide

How to change the site, switch it to live mode and put it online. The project overview is in the [README](../README.md).

## Change things yourself

### A price, name or description

Find the item in the **MENU** section:

```html
<li class="item" id="item-butter-croissant"><span class="item-name">Butter Croissant</span><span class="price">₱110</span><span class="item-desc">Baked each morning.</span></li>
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

Change the times in the **HOURS** table in the Visit section, and the two short lines in the footer. The test "Hours: the footer matches the table" fails if you forget one.

Each row has a `data-days` list that tells the script which row to mark "Today": `0` is Sunday, `1` is Monday, up to `6` for Saturday. If you split a row, split its days too. "Today" uses Philippine time.

### The questions and answers

Search for **QUESTIONS**. Each one is a single `<details>` line: the question sits inside `<summary>`, the answer inside `<p>`. For a real café, confirm every answer with the owner, then delete the `faq-note` line that says they're samples.

### The printed menu

Open the page and press **Ctrl+P** (Cmd+P on a Mac). Only the menu card prints, on one A4 page. It holds up to 14 items. With more, it runs onto a second page.

### The link preview (Facebook and Messenger)

Search for **LINK PREVIEW** near the top of `index.html`. The address `https://northbrewrestaurant.vercel.app/` appears in three lines there. If the site moves, or you reuse it for a client, change all three.

After uploading, paste your link into Facebook's Sharing Debugger to check it. The picture is `assets/photos/share.jpg`, 1200×630. Make a new one for each client.

### The chat helper

The round button opens a small chat. **It isn't artificial intelligence.** It looks for words it knows, then reads the answer from the menu, hours table and questions on the page. So when you change a price, the chat changes too.

To teach it a new answer, add a question in the **QUESTIONS** section and list the words people might use:

```html
<details data-words="parking park car sasakyan"><summary>Is there parking?</summary><p>The answer goes here.</p></details>
```

- Write the words in lower case, without hyphens or accents.
- Allergy questions always get "ask our team", because a wrong answer could hurt someone. Keep that rule.
- To remove the chat, delete the CHAT HELPER block, script part 8 and the `clearPrices` lines in part 6.

**Upgrading to real AI later:** that needs a small server function (Vercel has these) to hold the AI service's secret key, plus a spending limit, and it costs money per message. Never put the key in `index.html`: anyone can read it there.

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

- **Demo** (now): **Get directions** opens a note that the café is a concept. **Ask a question** opens a message the visitor can copy, with a note that nothing is sent. Both work without JavaScript, because they use the HTML `<details>` element.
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
- **The price is parsed from the text.** `Number("₱1,250".replace(/[^0-9.]/g, ""))` gives `1250`. There's no hidden `data-price` attribute to keep in sync.
- **One file, with photos beside it.** Fonts are embedded (about 80 KB) so the page never shows a fallback font flash and has no third-party requests. The photos stay separate files: embedding about 500 KB of images would make the HTML slow to load and painful to edit.
- **The peso sign.** Instrument Sans has no ₱ glyph, so a 700-byte font named `Peso` (just that character, cut from Inter) is listed first in the font stack, with `unicode-range: U+20B1`. Without it, every price would mix two fonts.
- **No hamburger menu on phones.** On a café site, a button called "Menu" is ambiguous. Three plain links fit on a 360 px screen. On desktop, "Visit" becomes an outlined **Visit us** button. It's outlined so that **View the menu** stays the one main action.
- **The photo fades into the background.** On desktop the headline used to cover the barista's face. Now the photo sits on the right and a CSS `mask-image` fades its left side into the brown. A test works out where her face lands at five screen widths and fails if any text reaches it.
- **The hero grows with its text.** It uses `min-height`, not a fixed `height`, so a button can never be cut off. The height uses `svh`, which allows for a phone browser's address bar.
- **Photos at their natural shape.** The interior photo is 1900×710. Cropping it to a square and stretching it made it blurry, so desktop now shows it wide, and phones get a separate sharp crop.
- **Fonts.** Gloock for the name and headings (a heavy, warm serif that reads like a café sign) and Instrument Sans for everything else.

## Deploy

The live copy is on Vercel: https://northbrewrestaurant.vercel.app/. If the Vercel project is connected to the GitHub repo, each push updates it. The steps below are for Cloudflare Pages, as an alternative.

Cloudflare Pages, free tier:

1. Pages → Create project → Direct upload.
2. Upload `index.html`, `assets/` and `licenses/`. Don't upload `tests/` or `docs/`.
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

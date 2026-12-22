# Tests

Run on 23 December 2026: headless Chromium through Playwright, served with `python3 -m http.server 8000`.
**Everything below is emulation. Nothing has been checked on a real phone yet.**

## Summary

| Check | Result |
|---|---|
| Automated checks (`tests/run_tests.py`) | **144 of 144 pass** |
| axe-core 4 (390 px and 1440 px, with every panel open, then again with the chat open) | No violations |
| Lighthouse 12, mobile profile, two runs | Performance 99 · Accessibility 100 · Best Practices 100 · SEO 66 |
| Lighthouse metrics | FCP 1.3 s · LCP 1.8–2.0 s · TBT 0 ms · CLS 0 |

**SEO 66 is expected.** The only failing SEO audit is "Page is blocked from indexing", which is the `noindex` tag a fictional demo needs.

## Bugs that testing caught and fixed

1. **Tap targets.** The favourite names and the "Hours and directions" link were under 40 px tall. They're now 44 px.
2. **Accessibility rule.** axe-core flagged the "End of the Northbrew concept" line as outside any landmark. The owners block is now an `<aside>`.
3. **Desktop headline.** "Slow mornings." broke over two lines at 1440 px. The text column is wider now, and that line doesn't wrap.
4. **Image weight.** Lighthouse showed the photos were bigger than needed on phones. I added 800 px and 600 px versions (`srcset`) and shrank the two detail photos. LCP went from 2.7 s to 2.1 s.
5. **Missing favicon.** It caused a 404 console error. I added an inline SVG icon.
6. **Test-only issue.** Playwright's click couldn't wait for the page to settle while CSS smooth scrolling was on. The test now scrolls instantly before clicking. Real taps were never affected.

## Second round (after your review)

Changes: Gloock wordmark and headings; the menu as a printed card; a shorter hero with two buttons; one Visit link in the header; a sharp wide interior photo; the owners section merged into the footer; less text and more space.

7. **Hero button cut off at large window sizes.** The frame had a fixed height, and tall text pushed **View the menu** out of it. The frame now uses `min-height`. New check: "1440px: hero buttons sit fully inside the photo frame".
8. **Space link test.** The section now opens with the wide photo, so the test checks the section's top edge instead of its heading.

All 87 checks passed at that point. The visual review at 1600×920 (your window size), 1440, 768, 390 and 360 px was done from screenshots.

## Third round (23 December 2026)

Changes: new hero, aligned photos, questions and answers, "Today" in the hours, current category on phones, one-page printed menu, link preview. Details are in docs/audit.md.

The first 87 checks are all still here. 33 were added, and three were adjusted: screenshots now save as JPG, the keyboard check covers 60 Tab presses because there are more controls, and the accessibility scan opens every panel first.

9. **Content width.** The new check "Content never gets narrower on a wider screen" failed on its first run (1116 px, then 1096 px). The side padding is now capped, and the check passes.
10. **Printing.** The menu first spilled onto a second page. It's now one A4 page and holds up to 14 items, with checks for both.

## Fourth round (23 December 2026)

Changes: chat helper, and the link preview switched on with the live address. 24 checks were added.

11. **Chat button over a price.** On phones it covered "from ₱110". Those prices now sit beside their names, and the button hides while menu prices pass under it. A check scrolls the whole page to confirm.
12. **A wrong test, not a wrong page.** "No third-party scripts, styles or images" flagged the page's own canonical link, which loads nothing. The check now ignores only that link.
13. **One check replaced.** "No placeholder address is live" became "The picture has a full https address", now that the real address is known.

## Not run

| Check | Status |
|---|---|
| Real Android or iPhone | **Not run.** Open the preview on your phone: tap View the menu, each category, Get directions and Copy message. |
| Safari and Firefox | Not run |
| Screen reader (TalkBack or VoiceOver) | Not run. axe-core is automated and doesn't replace this. |
| Live contact links against a real business | Not run, on purpose. Tested only with fake `.example.test` values. |
| Clipboard inside the claude.ai preview | Depends on the frame. The fallback (select the text and explain) is tested. |

## Every automated check (last run)

| Result | Check |
|---|---|
| Pass | 360px: no horizontal overflow |
| Pass | 360px: every photo loads |
| Pass | 360px: no console errors or failed requests |
| Pass | 360px: menu names and prices fit, none overlap |
| Pass | 360px: menu text is at least 15px |
| Pass | 360px: tap targets at least 40px tall (links inside sentences excepted) |
| Pass | 360x640: 'View the menu' visible without scrolling |
| Pass | 390px: no horizontal overflow |
| Pass | 390px: every photo loads |
| Pass | 390px: no console errors or failed requests |
| Pass | 390px: menu names and prices fit, none overlap |
| Pass | 390px: menu text is at least 15px |
| Pass | 390px: tap targets at least 40px tall (links inside sentences excepted) |
| Pass | 390x844: 'View the menu' visible without scrolling |
| Pass | 768px: no horizontal overflow |
| Pass | 768px: every photo loads |
| Pass | 768px: no console errors or failed requests |
| Pass | 768px: menu names and prices fit, none overlap |
| Pass | 768px: menu text is at least 15px |
| Pass | 768px: tap targets at least 40px tall (links inside sentences excepted) |
| Pass | 1440px: no horizontal overflow |
| Pass | 1440px: every photo loads |
| Pass | 1440px: no console errors or failed requests |
| Pass | 1440px: menu names and prices fit, none overlap |
| Pass | 1440px: menu text is at least 15px |
| Pass | 1440px: tap targets at least 40px tall (links inside sentences excepted) |
| Pass | 1440px: hero buttons sit fully inside the photo frame |
| Pass | 390px: every # link has a target |
| Pass | 390px: 'View the menu' jumps to the menu |
| Pass | 390px: 'coffee' link reaches its heading |
| Pass | 390px: 'non-coffee' link reaches its heading |
| Pass | 390px: 'food' link reaches its heading |
| Pass | 390px: sticky menu tab 'coffee' shows its heading below the tab bar |
| Pass | 390px: sticky menu tab 'non-coffee' shows its heading below the tab bar |
| Pass | 390px: sticky menu tab 'food' shows its heading below the tab bar |
| Pass | 390px: header link 'Menu' works |
| Pass | 390px: header link 'Space' works |
| Pass | 390px: header link 'Visit' works |
| Pass | 1440px: every # link has a target |
| Pass | 1440px: 'View the menu' jumps to the menu |
| Pass | 1440px: 'coffee' link reaches its heading |
| Pass | 1440px: 'non-coffee' link reaches its heading |
| Pass | 1440px: 'food' link reaches its heading |
| Pass | 1440px: header link 'Menu' works |
| Pass | 1440px: header link 'Space' works |
| Pass | 1440px: 'Visit us' button jumps to Visit |
| Pass | Each unique price is written once in the HTML |
| Pass | Favourite captions contain no typed prices |
| Pass | Starting prices are computed from the menu |
| Pass | Favourites match their menu items |
| Pass | Changing one menu price updates the favourite and 'from' price |
| Pass | No 'open now' style label |
| Pass | No 'add to cart' on the page |
| Pass | No 'order now' on the page |
| Pass | No 'checkout' on the page |
| Pass | No 'book a table' on the page |
| Pass | No 'reserve a table' on the page |
| Pass | No 'allergen-free' on the page |
| Pass | No 'allergy-safe' on the page |
| Pass | No 'gluten-free' on the page |
| Pass | No 'testimonial' on the page |
| Pass | noindex is set |
| Pass | Concept notice is in the footer |
| Pass | No form posts anywhere |
| Pass | Demo: Get directions explains there's no real location |
| Pass | Demo: no map or Messenger links exist |
| Pass | Demo: question panel says nothing is sent |
| Pass | Demo: Copy message gives feedback (copied, or select-and-copy fallback) |
| Pass | Live: valid values become real links |
| Pass | Live: demo panels are gone |
| Pass | Live: phone number is also shown as text |
| Pass | Live with missing values: no buttons shown (fails closed) |
| Pass | Live with unsafe values: no buttons shown (fails closed) |
| Pass | Live with only a map link: only Get directions shows |
| Pass | No JS: full menu is visible |
| Pass | No JS: 'View the menu' still jumps to the menu |
| Pass | No JS: Get directions explanation still opens |
| Pass | No JS: favourites still name and link their items |
| Pass | Keyboard: first Tab reaches 'Skip to the menu' |
| Pass | Keyboard: skip link moves to the menu |
| Pass | Keyboard: all 58 focused controls show a visible outline |
| Pass | Reduced motion: smooth scrolling is off |
| Pass | Every photo has descriptive alt text |
| Pass | Below-the-fold photos are lazy-loaded |
| Pass | Every photo has width and height (no layout shift) |
| Pass | 900px: hero text stays clear of the barista's face |
| Pass | 900px: no horizontal overflow (extra widths) |
| Pass | 1024px: hero text stays clear of the barista's face |
| Pass | 1024px: no horizontal overflow (extra widths) |
| Pass | 1440px: hero text stays clear of the barista's face |
| Pass | 1440px: no horizontal overflow (extra widths) |
| Pass | 1920px: hero text stays clear of the barista's face |
| Pass | 1920px: no horizontal overflow (extra widths) |
| Pass | 2560px: hero text stays clear of the barista's face |
| Pass | 2560px: no horizontal overflow (extra widths) |
| Pass | Content never gets narrower on a wider screen |
| Pass | 1440px: logo, headline and section titles share one left edge |
| Pass | 1440px: both favourite photos are the same height |
| Pass | Hours: exactly one row is marked Today |
| Pass | Hours: every day of the week is covered once |
| Pass | Hours: the footer matches the table |
| Pass | Questions: tapping one opens its answer |
| Pass | Questions: answers are labelled as samples |
| Pass | Menu ends with a working link to hours and directions |
| Pass | Footer: Copy email gives feedback |
| Pass | 390px: menu bar highlights 'coffee' |
| Pass | 390px: menu bar highlights 'non-coffee' |
| Pass | 390px: menu bar highlights 'food' |
| Pass | Printing gives the menu card on one A4 page |
| Pass | Printing still fits one page with 14 menu items |
| Pass | Printing hides everything except the menu |
| Pass | Link preview: og:title is set |
| Pass | Link preview: og:description is set |
| Pass | Link preview: og:type is set |
| Pass | Link preview: og:image:alt is set |
| Pass | Link preview: the share image file exists |
| Pass | Link preview: the picture has a full https address |
| Pass | No third-party scripts, styles or images |
| Pass | Chat: says it's automatic and that answers are samples |
| Pass | Chat: 'how much is matcha?' gets the right answer |
| Pass | Chat: 'latte' gets the right answer |
| Pass | Chat: 'magkano ang croissant' gets the right answer |
| Pass | Chat: 'under 150' gets the right answer |
| Pass | Chat: 'open on sunday?' gets the right answer |
| Pass | Chat: 'what time do you close' gets the right answer |
| Pass | Chat: 'saan kayo' gets the right answer |
| Pass | Chat: 'do you take GCash?' gets the right answer |
| Pass | Chat: 'is there wi-fi' gets the right answer |
| Pass | Chat: 'I have a nut allergy, is the latte ok?' gets the right answer |
| Pass | Chat: 'are you an AI?' gets the right answer |
| Pass | Chat: 'what's the weather' gets the right answer |
| Pass | Chat: typed code is shown as text, never run |
| Pass | Chat: nothing typed is sent anywhere |
| Pass | Chat: Escape closes it and returns focus to the button |
| Pass | Chat: a changed menu price changes its answer |
| Pass | 360px: chat button never covers a price |
| Pass | 360px: open chat fits the screen |
| Pass | 390px: chat button never covers a price |
| Pass | 390px: open chat fits the screen |
| Pass | No JS: the chat button stays hidden |
| Pass | axe-core at 390px: no violations |
| Pass | axe-core at 390px with the chat open: no violations |
| Pass | axe-core at 1440px: no violations |
| Pass | axe-core at 1440px with the chat open: no violations |

To reproduce: see "Run the tests" in docs/editing-guide.md. Full-page screenshots are in `tests/screenshots/`.

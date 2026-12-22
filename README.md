# Northbrew Café: a menu website for cafés and restaurants

**Your customers want to know four things: what's on the menu, how much it costs, when you're open and where you are.** This site answers all four on one page that's easy to read on a phone.

![Northbrew homepage on a laptop: the headline "Good coffee. Slow mornings." beside a smiling barista](docs/images/desktop.jpg)

> Northbrew is a **fictional café** made to show what I can build. The menu, prices, hours and answers are samples. No client or results are claimed.

**[See the live site](https://northbrewrestaurant.vercel.app/)**

## The problem

Many local cafés keep their menu as photos on Facebook. Customers have to pinch and zoom, the prices may be out of date, and the hours are buried. So they send a message and wait, or they go somewhere else.

## What your café gets

| For your customers | For you |
|---|---|
| A clear menu with peso prices, no zooming | Change a price in one place, and it updates across the page |
| "Coffee from ₱95" on the first screen | One link for your Facebook bio, Messenger or a table QR code |
| Opening hours, with today's row marked | The menu also prints as a one-page A4 card with the same prices |
| Directions, Messenger and call buttons | A button appears only when its details are filled in, so none lead nowhere |
| Quick answers: payment, Wi-Fi, groups, pets | Fewer repeat questions to answer by message |
| A chat helper that answers "magkano ang latte?" day or night | No monthly fee, and it always quotes the price on your menu |

![Three phone screens: the homepage, the menu with prices, and the chat helper answering a price question](docs/images/phone.jpg)

## Want one for your café or restaurant?

I'm **Ian Mendoza**, a web developer in Baguio. To start, I need:

1. Your current menu and prices
2. Your opening hours and Google Maps location
3. Your Messenger link or phone number
4. A few photos of your food and your space

**Email me: [ianmendoza590@gmail.com](mailto:ianmendoza590@gmail.com?subject=Website%20for%20my%20caf%C3%A9)**

---

## For developers

Plain HTML, CSS and JavaScript in one file. No framework, no build step and no third-party requests.

```bash
python3 -m http.server 8000      # then open http://localhost:8000
```

| Checked on 23 December 2026 | Result |
|---|---|
| Automated browser checks | 144 of 144 pass |
| Accessibility scan (axe-core) | No violations |
| Lighthouse, mobile | Performance 99, Accessibility 100, Best Practices 100 |

Tested in desktop Chromium only. Real phones, Safari, Firefox and screen readers haven't been tested yet. Lighthouse SEO is 66 on purpose: this demo is hidden from Google with a `noindex` tag, which comes off for a real client.

| Read this | For |
|---|---|
| [docs/editing-guide.md](docs/editing-guide.md) | Changing prices, hours, photos and answers, and going live |
| [docs/design-system.md](docs/design-system.md) | Colours, type, spacing and components |
| [docs/audit.md](docs/audit.md) | What the last review found and fixed |
| [docs/polish.md](docs/polish.md) | The 17-point design check |
| [docs/feature-map.md](docs/feature-map.md) | What each feature should do, and what isn't built |
| [TESTS.md](TESTS.md) · [ASSETS.md](ASSETS.md) | Test results · photo and font licences |

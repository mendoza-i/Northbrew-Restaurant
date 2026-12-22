# Design system

**The idea:** a printed café menu card resting on a dark wooden counter. Everything else stays quiet so the menu stands out.

The values are CSS custom properties at the top of `index.html`. Change one and the whole page follows.

## Colour

| Name | Hex | Used for | Contrast |
|---|---|---|---|
| `--oat` / `--cream` | `#F3ECDF` | Page background, text on brown | |
| `--paper` | `#FBF8F2` | Menu card, Visit section | |
| `--ink` | `#2B1D18` | Text, main buttons, hero, menu band, footer | 13.8:1 on oat |
| `--ink-2` | `#5E4A40` | Descriptions and small labels | 7.1:1 on oat |
| `--cream-2` | `#CDBBA6` | Quiet text on brown | 8.7:1 on ink |
| `--terra` | `#A4492F` | "Today" and the focus ring, nothing else | 5.5:1 on paper |

WCAG AA asks for 4.5:1 for normal text. Every text pair above passes.

`--focus` is terracotta on light areas and cream on brown ones, because terracotta on brown is only 2.8:1.

## Type

- **Gloock** for the name, headings and dish names in House favourites.
- **Instrument Sans** (400 and 500) for everything else. Body text is 17px, menu items are 18px, and nothing is smaller than 15px.
- Headings use `clamp()`, so they scale with the screen.

## Layout and spacing

- **One left edge.** The logo, headline and section titles all start on the same line.
- Content is at most 1116px wide. Desktop uses three equal columns with 32px gaps.
- `--space` (72 to 128px) is the gap above and below each section.

## Components

| Component | Rule |
|---|---|
| Button | Solid for the main action, outlined (`.line`) for the second one. At least 44px tall. |
| Corners | `--r-photo` 3px for photos, `--r-control` 8px for buttons and panels |
| Name and price row | Name on the left, price on the right. Used for categories, favourites and the menu. |
| Menu card | Double border, dotted lines, tinted brown shadow |
| Chat helper | Brown header, paper body, and prices set like the menu card. On phones the button hides while menu prices pass under it. |
| Question row | Native `<details>`, so it works without JavaScript |

Movement only answers the visitor: buttons press in, arrows turn and the chat slides open, in 140 to 200ms. All of it stops when the visitor has reduced motion turned on.

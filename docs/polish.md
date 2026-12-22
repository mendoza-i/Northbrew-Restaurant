# Design polish: 17 checks

Reviewed 23 December 2026 in Chromium, from desktop and phone screenshots plus the automated tests.

| # | Check | Status | Reason |
|---|---|---|---|
| 1 | Fewer alignment lines | Applied | One left edge and one three-column grid. Tested at 1440px. |
| 2 | Meta tags and preview image | Applied | Title, description and share picture use the live address. How Facebook shows it wasn't checked. |
| 3 | 24 fps or more | Not verified | Only small button, arrow and chat-opening movements exist. Frame rate wasn't measured. |
| 4 | Shades in the same hue | Applied | Brown and oat family, with one terracotta accent |
| 5 | Buttons on one line | Applied | They sit side by side when there's room and wrap when there isn't |
| 6 | Eased gradients | Applied | The hero photo fades through nine stops |
| 7 | Slashed zeros in code | Not applicable | The page shows no code |
| 8 | Fade overlaps as a group | Not applicable | No overlapping items fade together |
| 9 | Highlights stick out | Applied | One solid button per group. "Today" uses a word and weight as well as colour. |
| 10 | Use my design system | Applied | Corners, focus and spacing are now shared values |
| 11 | Keep the focus ring | Applied | Tested on every control, with a lighter ring on dark areas |
| 12 | Nothing scrolls sideways | Applied | Tested at eight widths from 360 to 2560px |
| 13 | No thin small text | Applied | The smallest text on the page is 15px |
| 14 | Urgency in words | Applied | Buttons say what they do. No fake urgency. |
| 15 | Full screens in svh | Applied | The desktop hero uses `svh` with a `vh` fallback and can grow |
| 16 | Tint shadows | Applied | The menu card's shadow is brown, not black |
| 17 | Hang the quote marks | Not applicable | There are no quotes. Made-up testimonials were left out on purpose. |

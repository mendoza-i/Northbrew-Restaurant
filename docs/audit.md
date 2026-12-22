# Website review, 23 December 2026

Reviewed from the source code and from desktop and phone screenshots. This is a self-review: the same assistant (Claude) found and fixed these issues, so a second person should still look.

## Fixed

| Issue | Why it matters | Priority | Impact | Difficulty |
|---|---|---|---|---|
| On desktop, the headline and intro text ran across the barista's face | It's the first thing a visitor sees, and it hid the warmest part of the photo | High | High | Medium |
| The new chat button covered the "from ₱110" price on phones | A help button shouldn't hide the thing people came for | High | Medium | Easy |
| No link preview tags or picture | The site is meant to be shared on Facebook, where a bare link gets ignored | High | High | Easy |
| Common questions (payment, Wi-Fi, groups) weren't answered | Answering repeat questions is the reason the site exists | High | High | Easy |
| The menu ended with no next step | Someone who has just chosen a drink needs to know when and where | High | Medium | Easy |
| Content got narrower on wider screens (1116px at 1240, 984px at 2560) | Large monitors showed a smaller page | Medium | Medium | Easy |
| A large empty gap sat under the croissant photo, and photos were staggered at random | It looked unfinished | Medium | Medium | Easy |
| The focus ring on the dark hero had only 2.8:1 contrast (3:1 is the minimum) | Keyboard users could lose their place | Medium | Medium | Easy |
| "Visit us" in the header looked as important as "View the menu" | Two main buttons compete with each other | Medium | Medium | Easy |
| The concept notice was 13px | Important small print should be readable | Medium | Low | Easy |
| The phone menu bar didn't show which category you were in | It's easy to lose your place in a long menu | Low | Medium | Medium |
| Printing the page gave a messy multi-page copy | Owners also need a paper menu with the same prices | Low | Medium | Medium |

## Still open

| Issue | Why it matters | Priority | What it needs |
|---|---|---|---|
| Photos are template stock, and their photographers aren't confirmed | They can't be used for a paying client | High | The client's own photos |
| Not tested on a real phone, Safari or Firefox | Emulation misses real problems | High | 10 minutes with a phone |
| No structured data for Google | It helps a real café's hours and location appear in search | Medium | A real client. It would be false for a fictional café |

## Security check

The chat helper adds typed text as plain text, never as HTML, and sends nothing. No passwords or keys, no third-party scripts, no tracking and no forms that send data. Live links must start with `https://` and are added as elements, not raw HTML. This was a read of the code, not a full security audit.

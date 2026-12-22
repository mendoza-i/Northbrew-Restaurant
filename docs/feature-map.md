# Feature map

What each feature should do. Everything under "Works now" is covered by `tests/run_tests.py`.

## Works now

| Visitor wants to | They do this | They should see |
|---|---|---|
| Read the menu | Tap **View the menu** or a category | The right heading, with all prices |
| Keep their place on a phone | Scroll the menu | A bar at the top with the current category underlined |
| Check a favourite | Tap its name | That item highlighted in the menu |
| Know the hours | Go to Visit | A table with today's row marked |
| Get a quick answer | Tap a question | The answer opens below it |
| Ask a question | Tap the round chat button | An automatic answer from the page, or a link to ask the café |
| Find or contact the café | Tap **Get directions** or **Ask a question** | Demo: a note explaining it. Live: a real link. |
| Print the menu | Press Ctrl+P | One A4 page with only the menu |
| Contact Ian | Tap **Email Ian** or **Copy** | An email draft, or a "Copied" message |

## Not built

AI chat (the helper matches words), online ordering, payments, bookings, a contact form, visitor statistics and an admin page.

## Not tested

- Real phones, Safari, Firefox and screen readers
- Live links to a real business (only made-up test addresses were used)
- Whether the email button opens an email app on every device
- How Facebook shows the link preview

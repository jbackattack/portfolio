# Playwright practice tests

Tests that check the portfolio like a visitor would: open pages, click things, resize the screen. Each test runs on a desktop screen and a phone.

## Set up (once)

In this `tests/` folder:

```sh
npm install
npx playwright install chromium
```

## Run

```sh
npm test              # run everything
npm run test:ui       # interactive mode, best for learning
npm run test:headed   # watch a real browser
```

The site starts by itself. Run one file with `npx playwright test 02-navigation`.

## The files

Easiest first. Open them in order.

| File | What it checks |
| --- | --- |
| `01-smoke` | Every page opens, title and heading are right |
| `02-navigation` | Header links go to the right pages |
| `03-links` | No broken links, images have alt text |
| `04-layout` | Nothing scrolls sideways on a phone |
| `05-features` | Expand recommendation, resume PDF, print view |
| `06-site-rules` | Before-you-publish checks (placeholders, inline scripts, phone or Gmail) |
| `07-practice` | **Your turn.** 8 exercises with hints |

`pages.js` lists the site's pages. Add a new page there and most tests cover it.

## Three tips

- `npx playwright codegen http://localhost:8000` records your clicks as test code.
- Use `getByRole("link", { name: "Resume" })` over CSS classes, and don't add waits. Playwright waits for you.
- A failed test saves a screenshot in `test-results/`. Run `npm run report` to see it.

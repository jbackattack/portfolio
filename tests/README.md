# Playwright tests for the portfolio

Practice tests for learning Playwright on a real site. They check the portfolio the way a visitor would: open pages, click things, resize the screen. Every test runs twice, once on a desktop screen and once on a phone (Pixel 7).

This folder has its own `package.json`, so it never affects the website or how Vercel builds it.

## Run them

From this folder (`tests/`), the first time only:

```sh
npm install
npx playwright install chromium
```

Then:

```sh
npm test                # run everything (starts the site for you)
npm run test:headed     # watch a real browser do it
npm run test:ui         # Playwright's interactive mode: great for learning
npm run report          # open the HTML report from the last run
```

Run one file or one screen size:

```sh
npx playwright test 02-navigation
npx playwright test --project=phone
npx playwright test -g "no yellow placeholders"
```

The tests start the site themselves with `python3 python/04_serve.py` on port 8000. If it is already running, they reuse it.

## The files, easiest first

| File | Level | What it checks | What it teaches |
| --- | --- | --- | --- |
| `01-smoke.spec.js` | 1 | Every page opens with the right title and heading, no console errors, 404 page, old redirect | `test`, `page.goto`, `expect`, locators, loops |
| `02-navigation.spec.js` | 1 | Header links, logo, current-page marker | `getByRole`, `click`, `toHaveURL`, `beforeEach` |
| `03-links.spec.js` | 2 | Internal links resolve, external links use https, images have alt | `request` fixture, `evaluateAll`, `Set` |
| `04-layout.spec.js` | 2 | No sideways scrolling at 5 widths, one-line header, steady animation rows | `setViewportSize`, `page.evaluate`, `boundingBox` |
| `05-features.spec.js` | 3 | Recommendation expand/collapse, resume PDF, print view, mailto, home page animation | clicks, `aria-expanded`, `emulateMedia`, `test.slow` |
| `06-site-rules.spec.js` | 3 | Before-you-publish rules: no placeholders, no noindex, no inline scripts, no phone or Gmail | reading files with `fs`, custom messages |
| `07-practice.spec.js` | Your turn | 8 exercises with hints, all skipped until you fill them in | everything above |

`pages.js` is the shared list of pages. Add a page to the site, add it there, and the smoke, link, layout and placeholder tests cover it.

## Handy habits

- **Locate like a person.** Prefer `getByRole("link", { name: "Resume" })` or `getByText(...)` over CSS classes. Use a CSS selector only when nothing else is stable.
- **Don't add waits.** `expect(locator).toBeVisible()` already waits and retries. A fixed `waitForTimeout` is almost always the wrong tool.
- **Record to learn.** `npx playwright codegen http://localhost:8000` writes locators for you as you click around.
- **Debug a failure.** Run with `--debug`, or open the trace: failed tests save screenshots and a trace under `test-results/`, and the report links them.
- **Make a test fail on purpose** once, to prove it can. For example, add `<span class="todo">x</span>` to a page and watch the placeholder test catch it.

## Notes

- Vercel's response headers and the analytics script do not exist on the local server, so those tests read `vercel.json` or check the tag instead of the live behaviour.
- To point the tests at the live site, set `baseURL` in `playwright.config.js` and remove the `webServer` block. Test the live site gently: it is a real site.
- If Chromium is already installed somewhere, set `PW_CHROMIUM_PATH=/path/to/chrome` and skip `playwright install`.

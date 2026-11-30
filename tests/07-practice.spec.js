// YOUR TURN. Each exercise below is marked test.fixme(), so it is skipped
// until you fill it in. To work on one: change test.fixme to test, write the
// body, and run it:
//
//   npx playwright test 07-practice --project=desktop --headed
//
// Tips: `npx playwright codegen http://localhost:8000` opens a browser that
// writes locators for you as you click. Look at 01 to 06 for examples.
const { test, expect } = require("@playwright/test");

// 1. (Easy) The Contact page lists LinkedIn and GitHub links.
//    Check that both are there and point to the right profiles.
//    Hint: getByRole("link", { name: ... }) and toHaveAttribute("href", ...)
test.fixme("contact page links to LinkedIn and GitHub", async ({ page }) => {});

// 2. (Easy) The About page has a headshot. Check the image is visible and has
//    alt text that mentions "Jeremy".
//    Hint: page.locator(".headshot"), toBeVisible(), toHaveAttribute("alt", /Jeremy/)
test.fixme("about page shows the headshot", async ({ page }) => {});

// 3. (Easy) The Work page should have a link to each case study. Check the
//    agents case study opens and its page has a "Design decisions" section.
//    Hint: getByRole("heading", { name: "Design decisions" })
test.fixme("agents case study has a Design decisions section", async ({ page }) => {});

// 4. (Medium) Check the home page title and description tags: title is not
//    empty, and <meta name="description"> is between 50 and 200 characters.
//    Hint: page.locator('meta[name="description"]').getAttribute("content")
test.fixme("home page has a sensible meta description", async ({ page }) => {});

// 5. (Medium) Share previews: every page should have og:title, og:description
//    and og:image tags. Loop over pages.js and check them all.
//    Hint: see 01-smoke.spec.js for looping over pages.
test.fixme("every page has Open Graph share tags", async ({ page }) => {});

// 6. (Medium) Keyboard use: press Tab on the home page. The first thing that
//    gets focus should be the "Skip to content" link.
//    Hint: await page.keyboard.press("Tab"); expect(page.locator(":focus"))...
test.fixme("skip link is the first thing keyboard users reach", async ({ page }) => {});

// 7. (Harder) Print a page to PDF and check it has no more than 2 pages on
//    the resume. Chromium only.
//    Hint: page.pdf() returns a Buffer. Count the pages by matching "/Type /Page"
//    in buffer.toString("latin1"), ignoring "/Type /Pages".
test.fixme("resume prints on two pages or fewer", async ({ page }) => {});

// 8. (Harder) Write a test for something you changed recently on the site,
//    so it can never break without you knowing. Name it after what it protects.
test.fixme("my own regression test", async ({ page }) => {});

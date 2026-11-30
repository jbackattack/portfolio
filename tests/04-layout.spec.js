// LEVEL 2: Layout and responsive checks. "Does it hold up on a phone?"
// Concepts: setViewportSize(), page.evaluate() (running JavaScript in the page),
// boundingBox(), test.describe().
const { test, expect } = require("@playwright/test");
const pages = require("./pages");

const widths = [320, 375, 430, 768, 1280];

for (const width of widths) {
  test(`no sideways scrolling at ${width}px wide`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    for (const { path } of pages) {
      await page.goto(path);
      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth - document.documentElement.clientWidth
      );
      expect(overflow, `${path} overflows by ${overflow}px`).toBeLessThanOrEqual(0);
    }
  });
}

test("header stays on one line on a small phone", async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 800 });
  await page.goto("/");
  const box = await page.locator("header.site-head").boundingBox();
  expect(box.height).toBeLessThan(90);
});

test("the home page 'What I've delivered' rows keep the same height as they animate", async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 900 });
  await page.goto("/");
  const rows = page.locator(".run__row");
  const heights = await rows.evaluateAll((els) => els.map((el) => Math.round(el.getBoundingClientRect().height)));
  expect(heights.length).toBeGreaterThan(0);

  // Pretend every row is "In progress" and measure again: nothing should jump.
  await rows.evaluateAll((els) =>
    els.forEach((el) => {
      el.querySelector(".run__status").textContent = "In progress";
    })
  );
  const after = await rows.evaluateAll((els) => els.map((el) => Math.round(el.getBoundingClientRect().height)));
  expect(after).toEqual(heights);
});

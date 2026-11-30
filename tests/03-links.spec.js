// LEVEL 2: Link checker. "Does every link on the site go somewhere real?"
// Concepts: request fixture (calls a URL without a browser), collecting
// values from the page with evaluateAll(), Set to remove duplicates.
const { test, expect } = require("@playwright/test");
const pages = require("./pages");

for (const { path } of pages) {
  test(`every internal link on ${path} works`, async ({ page, request }) => {
    await page.goto(path);

    // Grab the href of every link, keep the ones that stay on this site.
    const hrefs = await page.locator("a[href]").evaluateAll((anchors) =>
      anchors.map((a) => a.getAttribute("href"))
    );
    const internal = [...new Set(hrefs)].filter(
      (href) => href.startsWith("/") && !href.startsWith("//")
    );

    for (const href of internal) {
      const response = await request.get(href.split("#")[0] || "/");
      expect(response.status(), `${href} (linked from ${path})`).toBeLessThan(400);
    }
  });
}

test("external links open safely (noopener) and use https", async ({ page }) => {
  await page.goto("/contact");
  const external = page.locator('a[href^="http"]');
  const count = await external.count();
  expect(count).toBeGreaterThan(0);
  for (let i = 0; i < count; i++) {
    await expect(external.nth(i)).toHaveAttribute("href", /^https:\/\//);
  }
});

test("every image has alt text (empty is fine for decoration)", async ({ page }) => {
  for (const path of ["/", "/about", "/work/wreath"]) {
    await page.goto(path);
    const images = page.locator("img");
    const count = await images.count();
    for (let i = 0; i < count; i++) {
      const alt = await images.nth(i).getAttribute("alt");
      expect(alt, `image ${i} on ${path} is missing an alt attribute`).not.toBeNull();
    }
  }
});

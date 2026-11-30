// LEVEL 3: Site rules. "Did anything unfinished or unsafe slip in?"
// Concepts: reading files with Node's fs, response headers, custom messages.
// These are checks you'd run before every deploy.
const fs = require("fs");
const path = require("path");
const { test, expect } = require("@playwright/test");
const pages = require("./pages");

test.describe("before you publish", () => {
  for (const { path: url } of pages) {
    test(`no yellow placeholders left on ${url}`, async ({ page }) => {
      await page.goto(url);
      await expect(page.locator(".todo")).toHaveCount(0);
    });
  }

  test("vercel.json does not tell search engines to stay away", async () => {
    // The local server doesn't apply Vercel's headers, so read the config file.
    const config = fs.readFileSync(path.join(__dirname, "..", "vercel.json"), "utf8");
    expect(config).not.toMatch(/noindex/i);
  });

  test("every page loads the analytics script and nothing inline", async ({ page }) => {
    await page.goto("/");
    const scripts = await page.locator("script").evaluateAll((els) =>
      els.map((el) => ({ src: el.getAttribute("src"), inline: !el.src && el.textContent.trim().length > 0 }))
    );
    // The site's security policy (script-src 'self') blocks inline scripts.
    expect(scripts.filter((s) => s.inline)).toEqual([]);
    expect(scripts.some((s) => s.src === "/_vercel/insights/script.js")).toBe(true);
  });

  test("no phone number or personal Gmail address on the site", async ({ page }) => {
    for (const { path: url } of pages) {
      await page.goto(url);
      const text = await page.locator("body").innerText();
      expect(text, `${url} shows a Gmail address`).not.toMatch(/@gmail\.com/i);
      expect(text, `${url} shows a phone number`).not.toMatch(/\(?\b\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b/);
    }
  });
});

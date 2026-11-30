// LEVEL 1: Smoke tests. "Does every page open and look right at a glance?"
// Concepts: test(), page.goto(), expect(), locators, looping over data.
const { test, expect } = require("@playwright/test");
const pages = require("./pages");

for (const { path, title, heading } of pages) {
  test.describe(`page ${path}`, () => {
    test("loads with the right title and heading", async ({ page }) => {
      const response = await page.goto(path);
      expect(response.status()).toBe(200);
      await expect(page).toHaveTitle(title);
      await expect(page.locator("h1")).toContainText(heading);
    });

    test("has a main navigation with four links", async ({ page }) => {
      await page.goto(path);
      const nav = page.getByRole("navigation", { name: "Main" }).first();
      await expect(nav.getByRole("link")).toHaveCount(4);
    });

    test("has no JavaScript errors in the console", async ({ page }) => {
      const errors = [];
      page.on("pageerror", (error) => errors.push(error.message));
      await page.goto(path);
      expect(errors).toEqual([]);
    });
  });
}

test("a missing page shows the site's 404 page", async ({ page }) => {
  const response = await page.goto("/this-page-does-not-exist");
  expect(response.status()).toBe(404);
  await expect(page.locator("h1")).toContainText("404");
});

test("old /work/spark link redirects to the agents case study", async ({ page }) => {
  await page.goto("/work/spark");
  await expect(page).toHaveURL(/\/work\/agents$/);
});

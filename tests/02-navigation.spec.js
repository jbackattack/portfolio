// LEVEL 1: Navigation. "Do the buttons go where they should?"
// Concepts: getByRole(), click(), toHaveURL(), test.beforeEach().
const { test, expect } = require("@playwright/test");

test.beforeEach(async ({ page }) => {
  await page.goto("/");
});

const links = [
  { name: "Work", url: /\/work$/ },
  { name: "About", url: /\/about$/ },
  { name: "Resume", url: /\/resume$/ },
  { name: "Contact", url: /\/contact$/ },
];

for (const { name, url } of links) {
  test(`header link "${name}" opens the ${name} page`, async ({ page }) => {
    await page.locator("header").getByRole("link", { name, exact: true }).click();
    await expect(page).toHaveURL(url);
  });
}

test("the Jeremy logo goes back to the home page", async ({ page }) => {
  await page.goto("/about");
  await page.locator("header .brand").click();
  await expect(page).toHaveURL("/");
});

test("the current page is marked in the header", async ({ page }) => {
  await page.goto("/about");
  await expect(page.locator("header").getByRole("link", { name: "About" })).toHaveAttribute(
    "aria-current",
    "page"
  );
});

test("the case study links on the Work page open", async ({ page }) => {
  await page.goto("/work");
  await page.getByRole("link", { name: /case study/i }).first().click();
  await expect(page).toHaveURL(/\/work\/(agents|wreath)$/);
});

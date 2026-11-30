// LEVEL 3: Interactions. "Do the page's own features work?"
// Concepts: click(), aria-expanded, toBeVisible/toBeHidden, downloads,
// waiting for things, test.skip() for desktop-only checks.
const { test, expect } = require("@playwright/test");

test.describe("recommendations on the home page", () => {
  test("each long recommendation starts collapsed and expands on click", async ({ page }) => {
    await page.goto("/");
    const toggle = page.locator(".quote-card__toggle").first();
    await toggle.scrollIntoViewIfNeeded();

    await expect(toggle).toHaveAttribute("aria-expanded", "false");
    await expect(toggle).toHaveText("Read the full recommendation");

    await toggle.click();
    await expect(toggle).toHaveAttribute("aria-expanded", "true");
    await expect(toggle).toHaveText("Show less");

    await toggle.click();
    await expect(toggle).toHaveAttribute("aria-expanded", "false");
  });
});

test.describe("resume page", () => {
  test("the PDF link downloads a real PDF", async ({ page, request }) => {
    await page.goto("/resume");
    const link = page.getByRole("link", { name: "Download PDF" });
    await expect(link).toHaveAttribute("href", "/assets/resume.pdf");

    const response = await request.get("/assets/resume.pdf");
    expect(response.status()).toBe(200);
    expect(response.headers()["content-type"]).toContain("pdf");
  });

  test("the contact line is hidden on screen (it only shows in print/PDF)", async ({ page }) => {
    await page.goto("/resume");
    await expect(page.locator(".resume__contact")).toBeHidden();
  });

  test("print view shows the contact line", async ({ page }) => {
    await page.goto("/resume");
    await page.emulateMedia({ media: "print" });
    await expect(page.locator(".resume__contact")).toBeVisible();
  });
});

test.describe("contact page", () => {
  test("shows the email as a mailto link", async ({ page }) => {
    await page.goto("/contact");
    await expect(page.getByRole("link", { name: "jeremy@jeremy-back.com" })).toHaveAttribute(
      "href",
      "mailto:jeremy@jeremy-back.com"
    );
  });
});

test.describe("home page animation", () => {
  test("the delivered panel counts up to done", async ({ page }) => {
    test.slow(); // the animation takes a few seconds
    await page.goto("/");
    const panel = page.locator("[data-run]");
    await panel.scrollIntoViewIfNeeded();
    await expect(page.locator("[data-run-summary]")).toContainText(/\d+ of \d+ done/, {
      timeout: 15000,
    });
  });
});

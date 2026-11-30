// Playwright settings for the portfolio tests.
// Docs: https://playwright.dev/docs/test-configuration
const { defineConfig, devices } = require("@playwright/test");

// Optional: point at a Chromium you already have (leave unset on your own computer).
const executablePath = process.env.PW_CHROMIUM_PATH || undefined;
const launchOptions = executablePath ? { executablePath } : {};

module.exports = defineConfig({
  testDir: ".",
  testMatch: "**/*.spec.js",
  fullyParallel: true,
  retries: 0,
  reporter: [["list"], ["html", { open: "never" }]],

  // Starts the site before the tests run, using the Python server in this repo,
  // so URLs like /about work the way they do on Vercel. If it is already
  // running (python3 python/04_serve.py), the tests reuse it.
  webServer: {
    command: "python3 ../python/04_serve.py",
    url: "http://localhost:8000",
    reuseExistingServer: true,
    stdout: "ignore", // hide the server's request log
  },

  use: {
    baseURL: "http://localhost:8000",
    screenshot: "only-on-failure",
    trace: "retain-on-failure",
    launchOptions,
  },

  // Every test runs twice: once on a desktop screen, once on a phone.
  projects: [
    { name: "desktop", use: { ...devices["Desktop Chrome"], launchOptions } },
    { name: "phone", use: { ...devices["Pixel 7"], launchOptions } },
  ],
});

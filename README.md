# Portfolio site

Plain HTML, CSS, and a little JavaScript. No framework, no build step, matching the setup of the Pack 55 wreath site (static project on Vercel, deployed from GitHub `main`).

## Structure

- `index.html`: home, with the animated "What I've delivered" panel
- `work.html`, `work/agents.html`, `work/wreath.html`: project list (work and passion projects), the AI test agents case study, and the wreath sale app case study
- `about.html`, `resume.html`, `contact.html`, `404.html` (testimonials live in a section of `index.html`)
- `assets/styles.css`, `assets/app.js`, `assets/flow.js`, `assets/resume.pdf`
- `vercel.json`: clean URLs and security headers (including a Content Security Policy that allows Google Fonts)

## Run locally

```sh
npx serve .
```

`serve` reads `vercel.json`, so clean URLs like `/work` and `/work/agents` resolve the same way they do on Vercel.

## Before publishing

Every unfinished spot is wrapped in a yellow `class="todo"` highlight. List them with:

```sh
sh scripts/check-todos.sh
```

Still needed: last name for page titles, a photo at `assets/jeremy.jpg` (About page), earlier roles with dates (ESPN, MLB Advanced Media), more passion projects, a short description of each AI agent, wreath sale results after the season, and approved testimonials with photos.

## Tests

Playwright tests (Python, pytest) live in `tests/`, separate from the site, so they never touch its Vercel build. They open every page on a desktop and a phone screen, click through the navigation, check links and layout, and catch leftover placeholders. See `tests/README.md` for how to run them and a practice file with exercises.

## Testimonials

Quotes come from LinkedIn recommendations. Get each person's OK to publish their words, name, and title before pasting them into the testimonials section of `index.html`.

## Deploy

1. Create a GitHub repo and push this folder to `main`.
2. In Vercel, import the repo under your personal account. Framework preset: Other. No build command, no output directory.
3. Custom domain: `jeremy-back.com` is attached to the Vercel project (`www.jeremy-back.com` is the main address and the bare domain redirects to it). Share-preview tags use the `www` address.

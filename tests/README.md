# Playwright practice tests (Python)

Tests that check the portfolio like a visitor would: open pages, click things, resize the screen. Each test runs on a desktop screen and a phone.

## Set up (once)

In this `tests/` folder:

```sh
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

Next time, you only need `source .venv/bin/activate`.

## Run

```sh
pytest                    # run everything
pytest --headed           # watch a real browser
pytest -k navigation      # only tests with "navigation" in the name
pytest test_02_navigation.py
```

The site starts by itself.

## The files

Easiest first. Open them in order.

| File | What it checks |
| --- | --- |
| `test_01_smoke` | Every page opens, title and heading are right |
| `test_02_navigation` | Header links go to the right pages |
| `test_03_links` | No broken links, images have alt text |
| `test_04_layout` | Nothing scrolls sideways on a phone |
| `test_05_features` | Expand recommendation, resume PDF, print view |
| `test_06_site_rules` | Before-you-publish checks (placeholders, inline scripts, phone or Gmail) |
| `test_07_practice` | **Your turn.** 8 exercises with hints |

`pages.py` lists the site's pages. Add a new page there and most tests cover it. `conftest.py` starts the site and sets up the desktop and phone runs, so you rarely need to touch it.

## Three tips

- `playwright codegen http://localhost:8000` records your clicks as test code.
- Use `page.get_by_role("link", name="Resume")` over CSS classes, and don't add waits. `expect(...)` waits for you.
- A failed test saves a screenshot and a trace in `test-results/`. Open the trace with `playwright show-trace test-results/<folder>/trace.zip`.

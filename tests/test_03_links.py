"""LEVEL 2: Link checker. "Does every link on the site go somewhere real?"

Concepts: page.request (calls a URL without a browser), collecting values from
the page with evaluate_all(), set() to remove duplicates, assert messages.
"""

import re

import pytest
from playwright.sync_api import Page, expect

from pages import PATHS


@pytest.mark.parametrize("path", PATHS)
def test_every_internal_link_works(page: Page, path):
    page.goto(path)

    # Grab the href of every link, keep the ones that stay on this site.
    hrefs = page.locator("a[href]").evaluate_all(
        "anchors => anchors.map(a => a.getAttribute('href'))"
    )
    internal = {h for h in hrefs if h.startswith("/") and not h.startswith("//")}

    for href in sorted(internal):
        response = page.request.get(href.split("#")[0] or "/")
        assert response.status < 400, f"{href} (linked from {path}) gave {response.status}"


def test_external_links_use_https(page: Page):
    page.goto("/contact")
    external = page.locator('a[href^="http"]')
    count = external.count()
    assert count > 0
    for i in range(count):
        expect(external.nth(i)).to_have_attribute("href", re.compile(r"^https://"))


def test_every_image_has_alt_text(page: Page):
    """An empty alt is fine for decoration. A missing alt is not."""
    for path in ["/", "/about", "/work/wreath"]:
        page.goto(path)
        images = page.locator("img")
        for i in range(images.count()):
            alt = images.nth(i).get_attribute("alt")
            assert alt is not None, f"image {i} on {path} is missing an alt attribute"

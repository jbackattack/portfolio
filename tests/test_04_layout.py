"""LEVEL 2: Layout and responsive checks. "Does it hold up on a phone?"

Concepts: set_viewport_size(), page.evaluate() (runs JavaScript inside the
page), bounding_box().
"""

import pytest
from playwright.sync_api import Page

from pages import PATHS


@pytest.mark.parametrize("width", [320, 375, 430, 768, 1280])
def test_no_sideways_scrolling(page: Page, width):
    page.set_viewport_size({"width": width, "height": 800})
    for path in PATHS:
        page.goto(path)
        overflow = page.evaluate(
            "document.documentElement.scrollWidth - document.documentElement.clientWidth"
        )
        assert overflow <= 0, f"{path} overflows by {overflow}px at {width}px wide"


def test_header_stays_on_one_line_on_a_small_phone(page: Page):
    page.set_viewport_size({"width": 360, "height": 800})
    page.goto("/")
    box = page.locator("header.site-head").bounding_box()
    assert box["height"] < 90


def test_delivered_rows_keep_the_same_height_as_they_animate(page: Page):
    """The home page 'What I've delivered' rows must not jump around."""
    page.set_viewport_size({"width": 390, "height": 900})
    page.goto("/")
    rows = page.locator(".run__row")

    measure = "els => els.map(el => Math.round(el.getBoundingClientRect().height))"
    before = rows.evaluate_all(measure)
    assert len(before) > 0

    # Pretend every row is "In progress" and measure again: nothing should jump.
    rows.evaluate_all(
        "els => els.forEach(el => { el.querySelector('.run__status').textContent = 'In progress'; })"
    )
    after = rows.evaluate_all(measure)
    assert after == before

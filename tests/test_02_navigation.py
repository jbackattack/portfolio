"""LEVEL 1: Navigation. "Do the buttons go where they should?"

Concepts: get_by_role(), click(), to_have_url(), a fixture that runs before
every test.
"""

import re

import pytest
from playwright.sync_api import Page, expect

LINKS = [
    ("Work", r"/work$"),
    ("About", r"/about$"),
    ("Resume", r"/resume$"),
    ("Contact", r"/contact$"),
]


@pytest.fixture(autouse=True)
def start_on_home(page: Page):
    """autouse=True means this runs before every test in this file."""
    page.goto("/")


@pytest.mark.parametrize("name, url", LINKS)
def test_header_link_opens_the_right_page(page: Page, name, url):
    page.locator("header").get_by_role("link", name=name, exact=True).click()
    expect(page).to_have_url(re.compile(url))


def test_the_jeremy_logo_goes_back_to_the_home_page(page: Page):
    page.goto("/about")
    page.locator("header .brand").click()
    expect(page).to_have_url("/")


def test_the_current_page_is_marked_in_the_header(page: Page):
    page.goto("/about")
    about_link = page.locator("header").get_by_role("link", name="About")
    expect(about_link).to_have_attribute("aria-current", "page")


def test_the_case_study_links_on_the_work_page_open(page: Page):
    page.goto("/work")
    page.get_by_role("link", name=re.compile("case study", re.I)).first.click()
    expect(page).to_have_url(re.compile(r"/work/(agents|wreath)$"))

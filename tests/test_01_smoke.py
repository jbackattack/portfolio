"""LEVEL 1: Smoke tests. "Does every page open and look right at a glance?"

Concepts: a test is a function starting with test_, page.goto(), expect(),
locators, running one test over a list of pages with parametrize.
"""

import re

import pytest
from playwright.sync_api import Page, expect

from pages import PAGES, PATHS

each_page = pytest.mark.parametrize("path, title, heading", PAGES, ids=PATHS)


@each_page
def test_loads_with_the_right_title_and_heading(page: Page, path, title, heading):
    response = page.goto(path)
    assert response.status == 200
    expect(page).to_have_title(title)
    expect(page.locator("h1")).to_contain_text(heading)


@each_page
def test_has_a_main_navigation_with_four_links(page: Page, path, title, heading):
    page.goto(path)
    nav = page.get_by_role("navigation", name="Main").first
    expect(nav.get_by_role("link")).to_have_count(4)


@each_page
def test_has_no_javascript_errors_in_the_console(page: Page, path, title, heading):
    errors = []
    page.on("pageerror", lambda error: errors.append(error.message))
    page.goto(path)
    assert errors == []


def test_a_missing_page_shows_the_sites_404_page(page: Page):
    response = page.goto("/this-page-does-not-exist")
    assert response.status == 404
    expect(page.locator("h1")).to_contain_text("404")


def test_old_work_spark_link_redirects_to_the_agents_case_study(page: Page):
    page.goto("/work/spark")
    expect(page).to_have_url(re.compile(r"/work/agents$"))

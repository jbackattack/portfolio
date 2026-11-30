"""YOUR TURN. Each exercise below is skipped until you fill it in.

To work on one: delete its @exercise line, write the body, and run it:

    pytest test_07_practice.py --headed

Tips: `playwright codegen http://localhost:8000` opens a browser that writes
locators for you as you click. Look at test_01 to test_06 for examples.
"""

import pytest
from playwright.sync_api import Page, expect

from pages import PATHS

exercise = pytest.mark.skip(reason="your turn: delete the @exercise line above this test")


# 1. (Easy) The Contact page lists LinkedIn and GitHub links.
#    Check that both are there and point to the right profiles.
#    Hint: page.get_by_role("link", name=...) and expect(...).to_have_attribute("href", ...)
@exercise
def test_contact_page_links_to_linkedin_and_github(page: Page):
    pass


# 2. (Easy) The About page has a headshot. Check the image is visible and has
#    alt text that mentions "Jeremy".
#    Hint: page.locator(".headshot"), to_be_visible(), to_have_attribute("alt", re.compile("Jeremy"))
@exercise
def test_about_page_shows_the_headshot(page: Page):
    pass


# 3. (Easy) The Work page should have a link to each case study. Check the
#    agents case study opens and its page has a "Design decisions" section.
#    Hint: page.get_by_role("heading", name="Design decisions")
@exercise
def test_agents_case_study_has_a_design_decisions_section(page: Page):
    pass


# 4. (Medium) Check the home page title and description tags: title is not
#    empty, and <meta name="description"> is between 50 and 200 characters.
#    Hint: page.locator('meta[name="description"]').get_attribute("content")
@exercise
def test_home_page_has_a_sensible_meta_description(page: Page):
    pass


# 5. (Medium) Share previews: every page should have og:title, og:description
#    and og:image tags. Loop over PATHS (imported above) and check them all.
#    Hint: see test_01_smoke.py for running one test over every page.
@exercise
def test_every_page_has_open_graph_share_tags(page: Page):
    pass


# 6. (Medium) Keyboard use: press Tab on the home page. The first thing that
#    gets focus should be the "Skip to content" link.
#    Hint: page.keyboard.press("Tab"), then expect(page.locator(":focus"))...
@exercise
def test_skip_link_is_the_first_thing_keyboard_users_reach(page: Page):
    pass


# 7. (Harder) Print the resume to PDF and check it has no more than 2 pages.
#    Chromium only.
#    Hint: page.pdf() returns bytes. Count pages by matching rb"/Type /Page"
#    with re.findall, and make sure you don't count "/Type /Pages".
@exercise
def test_resume_prints_on_two_pages_or_fewer(page: Page):
    pass


# 8. (Harder) Write a test for something you changed recently on the site,
#    so it can never break without you knowing. Name it after what it protects.
@exercise
def test_my_own_regression_test(page: Page):
    pass

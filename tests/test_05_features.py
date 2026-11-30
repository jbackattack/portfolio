"""LEVEL 3: Interactions. "Do the page's own features work?"

Concepts: click(), aria-expanded, to_be_visible / to_be_hidden, response
headers, emulate_media(), waiting with a longer timeout.
"""

import re

from playwright.sync_api import Page, expect


class TestRecommendations:
    def test_long_recommendation_starts_collapsed_and_expands_on_click(self, page: Page):
        page.goto("/")
        toggle = page.locator(".quote-card__toggle").first
        toggle.scroll_into_view_if_needed()

        expect(toggle).to_have_attribute("aria-expanded", "false")
        expect(toggle).to_have_text("Read the full recommendation")

        toggle.click()
        expect(toggle).to_have_attribute("aria-expanded", "true")
        expect(toggle).to_have_text("Show less")

        toggle.click()
        expect(toggle).to_have_attribute("aria-expanded", "false")


class TestResumePage:
    def test_the_pdf_link_downloads_a_real_pdf(self, page: Page):
        page.goto("/resume")
        link = page.get_by_role("link", name="Download PDF")
        expect(link).to_have_attribute("href", "/assets/resume.pdf")

        response = page.request.get("/assets/resume.pdf")
        assert response.status == 200
        assert "pdf" in response.headers["content-type"]

    def test_the_contact_line_is_hidden_on_screen(self, page: Page):
        """It only shows in print/PDF."""
        page.goto("/resume")
        expect(page.locator(".resume__contact")).to_be_hidden()

    def test_print_view_shows_the_contact_line(self, page: Page):
        page.goto("/resume")
        page.emulate_media(media="print")
        expect(page.locator(".resume__contact")).to_be_visible()


class TestContactPage:
    def test_shows_the_email_as_a_mailto_link(self, page: Page):
        page.goto("/contact")
        link = page.get_by_role("link", name="jeremy@jeremy-back.com")
        expect(link).to_have_attribute("href", "mailto:jeremy@jeremy-back.com")


class TestHomeAnimation:
    def test_the_delivered_panel_counts_up_to_done(self, page: Page):
        page.goto("/")
        page.locator("[data-run]").scroll_into_view_if_needed()
        # The animation takes a few seconds, so allow up to 15.
        expect(page.locator("[data-run-summary]")).to_contain_text(
            re.compile(r"\d+ of \d+ done"), timeout=15_000
        )

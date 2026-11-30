"""LEVEL 3: Site rules. "Did anything unfinished or unsafe slip in?"

Concepts: reading files with pathlib, regular expressions, custom assert
messages. These are checks you'd run before every deploy.
"""

import re
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from pages import PATHS

REPO = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("url", PATHS)
def test_no_yellow_placeholders_left(page: Page, url):
    page.goto(url)
    expect(page.locator(".todo")).to_have_count(0)


def test_vercel_json_does_not_tell_search_engines_to_stay_away():
    # The local server doesn't apply Vercel's headers, so read the config file.
    config = (REPO / "vercel.json").read_text(encoding="utf-8")
    assert not re.search("noindex", config, re.I)


def test_home_page_loads_the_analytics_script_and_nothing_inline(page: Page):
    page.goto("/")
    scripts = page.locator("script").evaluate_all(
        """els => els.map(el => ({
            src: el.getAttribute('src'),
            inline: !el.src && el.textContent.trim().length > 0,
        }))"""
    )
    # The site's security policy (script-src 'self') blocks inline scripts.
    assert [s for s in scripts if s["inline"]] == []
    assert any(s["src"] == "/_vercel/insights/script.js" for s in scripts)


def test_no_phone_number_or_personal_gmail_address_on_the_site(page: Page):
    phone = re.compile(r"\(?\b\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b")
    for url in PATHS:
        page.goto(url)
        text = page.locator("body").inner_text()
        assert not re.search(r"@gmail\.com", text, re.I), f"{url} shows a Gmail address"
        assert not phone.search(text), f"{url} shows a phone number"

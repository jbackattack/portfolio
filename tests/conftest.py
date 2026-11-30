"""Shared setup for every test. You rarely need to edit this file.

pytest runs this automatically. It does three things:
  1. Starts the site (python/04_serve.py) before the tests, if it isn't running.
  2. Runs every test twice: once on a desktop screen, once on a phone.
  3. Lets you point at a Chromium you already have (PW_CHROMIUM_PATH, optional).
"""

import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
PORT = 8000


def _site_is_up() -> bool:
    with socket.socket() as s:
        s.settimeout(0.2)
        return s.connect_ex(("localhost", PORT)) == 0


@pytest.fixture(scope="session", autouse=True)
def site():
    """Start the local site for the whole test run (reuse it if already running)."""
    if _site_is_up():
        yield
        return

    server = subprocess.Popen(
        [sys.executable, str(REPO / "python" / "04_serve.py")],
        stdout=subprocess.DEVNULL,  # hide the server's request log
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):  # wait up to ~10 seconds for it to start
            if _site_is_up():
                break
            time.sleep(0.2)
        else:
            raise RuntimeError("The site did not start on http://localhost:8000")
        yield
    finally:
        server.terminate()
        server.wait()


@pytest.fixture(scope="session", params=["desktop", "phone"])
def browser_context_args(request, browser_context_args, playwright):
    """Every test runs twice: once on a desktop screen, once on a Pixel 7."""
    if request.param == "phone":
        device = dict(playwright.devices["Pixel 7"])
        device.pop("default_browser_type", None)  # not a browser-context option
        return {**browser_context_args, **device}
    return browser_context_args


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Optional: use a Chromium you already have instead of the downloaded one."""
    path = os.environ.get("PW_CHROMIUM_PATH")
    if path:
        return {**browser_type_launch_args, "executable_path": path}
    return browser_type_launch_args

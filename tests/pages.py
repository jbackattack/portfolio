"""The pages on the site, shared by several tests.

If you add a page to the site, add it here and the smoke tests pick it up.
Each entry is (path, title pattern, heading pattern).
"""

import re

PAGES = [
    ("/", re.compile("Jeremy"), re.compile("source the teams and tools", re.I)),
    ("/work", re.compile("Work"), "Work"),
    ("/about", re.compile("About"), re.compile("deliver", re.I)),
    ("/resume", re.compile("Resume"), re.compile(r"Jeremy B\. Back")),
    ("/contact", re.compile("Contact"), "Contact"),
    ("/work/agents", re.compile("AI test agents"), "AI test agents"),
    ("/work/wreath", re.compile("Wreath"), re.compile("wreath sale app", re.I)),
]

# Just the paths, handy for tests that only need the address.
PATHS = [path for path, _title, _heading in PAGES]

"""Fetch a web page's rendered HTML using scrapegraphai's Playwright-backed loader.

This does not require an LLM API key -- it only exercises the browser-based
fetching layer that scrapegraphai's scraping graphs (e.g. SmartScraperGraph)
build on top of.

Usage:
    python3 fetch_page.py https://example.com
"""

import os
import sys

from scrapegraphai.docloaders.chromium import ChromiumLoader

# Some sandboxes ship a pre-installed Chromium build at a fixed path instead
# of the one `playwright install` would normally download. Point Playwright
# at it via PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH when set; otherwise fall back
# to whatever `playwright install` provided.
EXECUTABLE_PATH = os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH")


def fetch(url: str) -> str:
    loader_kwargs = {}
    if EXECUTABLE_PATH:
        loader_kwargs["executable_path"] = EXECUTABLE_PATH

    loader = ChromiumLoader([url], backend="playwright", **loader_kwargs)
    documents = loader.load()
    return documents[0].page_content if documents else ""


if __name__ == "__main__":
    target_url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    html = fetch(target_url)
    print(html[:2000])

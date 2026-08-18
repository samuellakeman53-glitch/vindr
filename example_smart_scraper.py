"""Example: extract structured data from a web page with scrapegraphai.

Requires an LLM API key (e.g. OPENAI_API_KEY) in the environment.

Usage:
    export OPENAI_API_KEY=sk-...
    python3 example_smart_scraper.py https://example.com "List the main heading and paragraph text"
"""

import os
import sys

from scrapegraphai.graphs import SmartScraperGraph

# Point Playwright at a pre-installed Chromium build when the sandbox
# provides one at a fixed path instead of the default `playwright install`
# location (see fetch_page.py for details).
_EXECUTABLE_PATH = os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH")

graph_config = {
    "llm": {
        "api_key": os.environ.get("OPENAI_API_KEY"),
        "model": "openai/gpt-4o-mini",
    },
    "verbose": True,
    "headless": True,
}
if _EXECUTABLE_PATH:
    graph_config["loader_kwargs"] = {"executable_path": _EXECUTABLE_PATH}


def scrape(url: str, prompt: str) -> dict:
    smart_scraper_graph = SmartScraperGraph(
        prompt=prompt,
        source=url,
        config=graph_config,
    )
    return smart_scraper_graph.run()


if __name__ == "__main__":
    target_url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    extraction_prompt = (
        sys.argv[2] if len(sys.argv) > 2 else "Summarize the main content of this page"
    )
    result = scrape(target_url, extraction_prompt)
    print(result)

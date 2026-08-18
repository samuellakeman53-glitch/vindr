# vindr

## Setup

Install [scrapegraphai](https://github.com/ScrapeGraphAI/Scrapegraph-ai) and its
Playwright browser dependency:

```bash
pip install -r requirements.txt
playwright install
```

`playwright install` downloads the Chromium (and other) browser binaries that
scrapegraphai uses to render JavaScript-heavy pages before scraping them.

If your environment already provides a pre-installed Chromium build at a fixed
path (e.g. a sandboxed CI runner) instead of the one `playwright install`
would normally fetch, skip the download and point scrapegraphai at it instead:

```bash
export PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH=/opt/pw-browsers/chromium
```

Both example scripts below read this variable and pass it through as
`executable_path` to scrapegraphai's Playwright loader when set.

## Usage

Fetch a page's rendered HTML (no LLM key required):

```bash
python3 fetch_page.py https://example.com
```

Extract structured data from a page with an LLM (requires `OPENAI_API_KEY`,
or adjust `example_smart_scraper.py` for another provider):

```bash
export OPENAI_API_KEY=sk-...
python3 example_smart_scraper.py https://example.com "Summarize this page"
```

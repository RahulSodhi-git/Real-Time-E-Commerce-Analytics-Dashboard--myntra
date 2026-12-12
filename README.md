<p align="center"><img src="assets/animated-commerce-pipeline.svg" alt="Animated Myntra analytics pipeline" width="100%"></p>

# Real-Time E-Commerce Analytics Dashboard — Myntra

<p align="center"><strong>Automated fashion-market collection with a continuously refreshed visual dashboard.</strong></p>

<p align="center"><img alt="Selenium" src="https://img.shields.io/badge/Selenium-browser%20automation-43B02A?logo=selenium&logoColor=white"> <img alt="Dash" src="https://img.shields.io/badge/Dash-live%20dashboard-008DE4?logo=plotly&logoColor=white"> <img alt="CI" src="https://img.shields.io/github/actions/workflow/status/RahulSodhi-git/Real-Time-E-Commerce-Analytics-Dashboard--myntra/test.yml?label=CI"></p>

Scrapes live product listings from **Myntra** using **Selenium**, then serves them
in an interactive **Dash + Plotly** dashboard that refreshes in the background — a
real-time view of products, prices, brands, and ratings.

---

## What it does

1. **Scrape** — `scrape_myntra_data()` drives a headless Chrome browser (Selenium)
   over paginated Myntra category pages (e.g. men's t-shirts), extracting product
   name, brand, price, and rating.
2. **Store** — results are collected into a pandas DataFrame and written to
   `myntra_live_data.xlsx`, timestamped on each run.
3. **Visualise** — a **Dash** app renders Plotly charts, with a background thread
   periodically re-scraping so the dashboard stays current.

---

## Getting started

### Option A — GitHub Codespaces (recommended, zero setup)

Click **`< > Code` → Codespaces → Create codespace on main**.

A cloud dev environment builds itself from [`.devcontainer/devcontainer.json`](.devcontainer/devcontainer.json)
with Python 3.12, Chromium, and all dependencies already installed. Port **8050**
is forwarded automatically, so the dashboard opens in your browser.

No local Python, no Chrome, no ChromeDriver version-matching.

### Option B — run locally

```bash
pip install -r requirements.txt
python myntra_scraper.py
```

You also need **Google Chrome** and a matching **ChromeDriver** on your `PATH`.
Selenium Manager (bundled with recent Selenium) can fetch the driver automatically,
so you usually don't need to download it manually.

The dashboard starts on the default Dash port **8050** → open
`http://127.0.0.1:8050`.

---

## Continuous Integration

[`.github/workflows/test.yml`](.github/workflows/test.yml) runs automatically on
every push to `main`, on every pull request, and on demand via **Run workflow**.

On a clean Ubuntu runner it:

| Step | Purpose |
| --- | --- |
| `actions/checkout@v4` | fetch the repository |
| `actions/setup-python@v5` | install Python 3.12 |
| `pip install -r requirements.txt` | verify dependencies resolve from scratch |
| `python -m py_compile myntra_scraper.py` | verify the source parses |

The scraper is **compiled, not imported** — module-level code in
`myntra_scraper.py` starts a scraping thread on import, so importing it in CI
would launch Chrome and hit Myntra from GitHub's servers.

---

## Repository layout

```
myntra_scraper.py             # Selenium scraper + Dash/Plotly dashboard
myntra_live_data.xlsx         # sample scraped output
requirements.txt              # Python dependencies
.devcontainer/
  devcontainer.json           # Codespaces / Dev Container definition
.github/workflows/
  test.yml                    # CI pipeline
```

> ChromeDriver binaries and IDE files are git-ignored — the driver is environment
> specific and should not be committed.

---

## Known limitations

- **Linux/Codespaces:** the browser binary is `chromium`, not `chrome`. Selenium
  needs `options.binary_location = "/usr/bin/chromium"` and `--no-sandbox` to run
  inside a container. `myntra_scraper.py` does not set these yet, so it runs
  locally on Windows but not in a Codespace as written.
- **CI depth:** the pipeline checks that dependencies install and the source
  parses. It does not verify the scraper works — that would require a test suite.
- **Selector drift:** the scrape depends on Myntra's CSS class names
  (`product-brand`, `product-price`, …), which change without notice.
- **Datacenter IPs:** cloud providers are frequently blocked or bot-challenged by
  retail sites, so scraping from a Codespace may return no results.

---

## Notes

- Web scraping may be subject to a site's Terms of Service and is sensitive to
  markup changes — selectors may need updating over time. For educational use.

---

## Tech stack

**Python** · **Selenium** · **Dash** · **Plotly** · **pandas**
**GitHub Actions** · **Dev Containers / Codespaces**

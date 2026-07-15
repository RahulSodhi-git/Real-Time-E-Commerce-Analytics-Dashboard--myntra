# Real-Time E-Commerce Analytics Dashboard — Myntra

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

```bash
pip install selenium pandas dash plotly openpyxl
```

You also need **Google Chrome** and a matching **ChromeDriver** on your `PATH`.
Selenium Manager (bundled with recent Selenium) can fetch the driver automatically,
so you usually don't need to download it manually.

```bash
python myntra_scraper.py
```

The dashboard starts locally (default Dash port **8050**) → open
`http://127.0.0.1:8050`.

---

## Repository layout

```
myntra_scraper.py        # Selenium scraper + Dash/Plotly dashboard
myntra_live_data.xlsx    # sample scraped output
```

> ChromeDriver binaries and IDE files are git-ignored — the driver is environment
> specific and should not be committed.

---

## Notes

- Web scraping may be subject to a site's Terms of Service and is sensitive to
  markup changes — selectors may need updating over time. For educational use.

---

## Tech stack

**Python** · **Selenium** · **Dash** · **Plotly** · **pandas**

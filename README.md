# Web Scraper Toolkit

A production-ready Python web scraping toolkit with built-in rate limiting, session management, and multiple export formats.

## Features
- CSS selector-based extraction
- Auto rate limiting (configurable delay)
- Session persistence
- Export to CSV or JSON
- Handles pagination

## Usage

```python
from scraper import WebScraper

scraper = WebScraper(delay=1.0)

data = scraper.scrape_list(
    url='https://example.com/listings',
    item_selector='.listing-item',
    field_map={
        'title': 'h2.title',
        'price': '.price',
        'description': '.description'
    }
)

scraper.to_csv(data, 'output.csv')
```

## Requirements
```
pip install requests beautifulsoup4
```

Built by [Chris Dyson](https://github.com/Chris-Dyson) — available for hire on Freelancer.com

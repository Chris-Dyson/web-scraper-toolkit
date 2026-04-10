#!/usr/bin/env python3
"""
Universal Web Scraper Toolkit
Handles pagination, dynamic content, and data export
Author: Chris Dyson (github.com/Chris-Dyson)
"""
import requests
from bs4 import BeautifulSoup
import json, csv, time
from urllib.parse import urljoin, urlparse

class WebScraper:
    def __init__(self, delay=1.0, headers=None):
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update(headers or {
            'User-Agent': 'Mozilla/5.0 (compatible; research-bot/1.0)'
        })

    def fetch(self, url):
        time.sleep(self.delay)
        r = self.session.get(url, timeout=30)
        r.raise_for_status()
        return BeautifulSoup(r.text, 'html.parser')

    def scrape_list(self, url, item_selector, field_map):
        """
        Scrape a list of items from a page.
        field_map: {'field_name': 'css_selector'}
        """
        soup = self.fetch(url)
        items = []
        for element in soup.select(item_selector):
            item = {}
            for field, selector in field_map.items():
                el = element.select_one(selector)
                item[field] = el.get_text(strip=True) if el else None
            items.append(item)
        return items

    def to_csv(self, data, filename):
        if not data: return
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        print(f'Saved {len(data)} rows to {filename}')

    def to_json(self, data, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f'Saved {len(data)} items to {filename}')


if __name__ == '__main__':
    # Example: scrape job listings
    scraper = WebScraper(delay=1.0)
    print("Web Scraper Toolkit ready.")
    print("See README.md for usage examples.")

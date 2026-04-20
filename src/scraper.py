import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import os
import re

class CarScraper:
    def __init__(self):
        self.headers = {"User-Agent": "Mozilla/5.0"}
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def fetch(self, url):
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response.text
        except Exception as e:
            print(f"Erreur fetch {url}: {e}")
            return None

    def parse_listing(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        data = {}

        try:
            title_tag = soup.find('h1')
            data['title'] = title_tag.text.strip() if title_tag else None

            # Extraction du prix "New Price Tax:"
            price_label = soup.find(string=re.compile("New Price Tax"))
            if price_label:
                parent = price_label.find_parent()
                if parent:
                    price_text = parent.get_text(separator=" ")
                else:
                    price_text = price_label
                match = re.search(r'€\s*([\d\.,]+)', price_text)
                if match:
                    raw_price = match.group(1).replace('.', '').replace(',', '.')
                    data['price'] = float(raw_price)
                else:
                    data['price'] = None
            else:
                data['price'] = None

            # Extraction année
            year_tag = soup.find(string=re.compile(r"19\d{2}|20\d{2}"))
            if year_tag:
                match_year = re.search(r"(19\d{2}|20\d{2})", year_tag)
                if match_year:
                    data['year'] = int(match_year.group(1))
                else:
                    data['year'] = None
            else:
                data['year'] = None

            # Extraction kilométrage
            km_tag = soup.find(string=re.compile(r"\d+[\.,]?\d*\s*km", re.I))
            if km_tag:
                match_km = re.search(r"(\d+[\.,]?\d*)\s*km", km_tag, re.I)
                if match_km:
                    raw_km = match_km.group(1).replace('.', '').replace(',', '')
                    data['odometer'] = int(raw_km)
                else:
                    data['odometer'] = None
            else:
                data['odometer'] = None

        except Exception as e:
            print(f"Erreur parsing: {e}")

        return data

    def scrape_urls(self, urls, delay=1):
        results = []
        for url in urls:
            print(f"Scraping: {url}")
            html = self.fetch(url)
            if html:
                data = self.parse_listing(html)
                data['url'] = url
                results.append(data)

                os.makedirs("data/raw_html", exist_ok=True)
                safe_name = re.sub(r'\W+', '_', url)[:100]
                with open(f"data/raw_html/{safe_name}.html", "w", encoding='utf-8') as f:
                    f.write(html)
            time.sleep(delay)
        return results

    def scrape_to_df(self, urls, delay=1):
        """Scrape les URLs et retourne un DataFrame pandas."""
        results = self.scrape_urls(urls, delay)
        df = pd.DataFrame(results)
        # Nettoyage minimal
        if 'price' in df.columns:
            df['price'] = pd.to_numeric(df['price'], errors='coerce')
        if 'year' in df.columns:
            df['year'] = pd.to_numeric(df['year'], errors='coerce')
        if 'odometer' in df.columns:
            df['odometer'] = pd.to_numeric(df['odometer'], errors='coerce')
        return df

    def save_to_csv(self, data, filename="data/scraped/cars.csv"):
        if not data:
            print("Aucune donnée à sauvegarder.")
            return None
        os.makedirs("data/scraped", exist_ok=True)
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
        print(f"Sauvegardé {len(df)} voitures dans {filename}")
        return df
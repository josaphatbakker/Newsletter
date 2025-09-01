print("Hello, World!")

# ================
# Dependencies
# ================
import requests
from bs4 import BeautifulSoup
import os
from datetime import datetime
import re
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time

# ================
# Configuration Parameters
# ================
urls = [
    "https://www.wsj.com/world/asia/afghanistan-struck-by-deadly-6-0-magnitude-earthquake-f2c5d84f", #Subscribe Needed, Bot detected, 
    "https://www.economist.com/international/2025/08/31/meet-the-worlds-hottest-upstart-weapons-dealers", #Subscribe Needed, Bot detected, 
    "https://www.bloomberg.com/news/articles/2025-09-01/magnitude-6-0-quake-hit-near-jalalabad-afghanistan-usgs-says", #Subscribe Needed, Bot detected, 
    "https://www.thejakartapost.com/id/opinion/2025/01/28/prabowos-100-tough-days.html", # Bot detected
    "https://www.cnbcindonesia.com/news/20250829131356-4-662539/wakil-ketua-komisi-iii-dpr-ahmad-sahroni-digeser-jadi-anggota-komisi-i", # Empty Text
    "https://www.cnbc.com/2025/08/29/asia-pacific-markets-nikkei-225-kospi-csi-300.html", 
    "https://finance.detik.com/bursa-dan-valas/d-8089879/ihsg-rontok-3-44", 
    "https://www.cnnindonesia.com/ekonomi/20250901060816-92-1268617/ihsg-diproyeksi-muram-di-awal-september-imbas-aksi-demo",
]

# ================
# Main Processing Function
# ================
output_dir = os.path.join("scraping_result", datetime.now().strftime("%Y-%m-%d"))
os.makedirs(output_dir, exist_ok=True)

# Selenium setup
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run headless Chrome
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
# chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)

for url in urls:
    print(f"Scraping {url}...")
    try:
        driver.get(url)
        time.sleep(3)  # Wait for the page to load

        soup = BeautifulSoup(driver.page_source, "html.parser")

        # The selector might need to be adjusted for each site
        article_body = None
        if "cnnindonesia.com" in url:
            article_body = soup.find('div', class_='detail-text')
        elif "tempo.co" in url:
            article_body = soup.find('div', itemprop='articleBody')
        else:
            article_body = soup.find("article") or soup.find(role="main")

        if article_body:
            paragraphs = [p.get_text() for p in article_body.find_all("p")]
            # ================
            # Output
            # ================
            # Sanitize URL to create a valid filename
            filename = re.sub(r'[^a-zA-Z0-9_-]', '_', url) + ".txt"
            filepath = os.path.join(output_dir, filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write("\n".join(paragraphs))
            print(f"Saved to {filepath}")
        else:
            print("Could not find the main article body.")
    except Exception as e:
        print(f"Error scraping {url}: {e}")
    print("\n" + "="*80 + "\n")

driver.quit()

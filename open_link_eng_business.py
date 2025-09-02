import csv
import os
from datetime import datetime
import re
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time

# =====================
# Config
# =====================
input_csv = "link_eng_business.csv"  # CSV berisi kolom "Link"
output_dir = os.path.join("scraping_result", datetime.now().strftime("%Y-%m-%d"))
os.makedirs(output_dir, exist_ok=True)

# =====================
# Selenium setup
# =====================
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)

# =====================
# Read first 5 URLs from CSV (kolom 'Link')
# =====================
# urls = []
# with open(input_csv, newline="", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for idx, row in enumerate(reader):
#         if idx >= 5:  # stop after 5
#             break
#         link = row.get("Link", "").strip()
#         if link:
#             urls.append(link)


# =====================
# Read ALL URLs from CSV (kolom 'Link')
# =====================
urls = []
with open(input_csv, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        link = row.get("Link", "").strip()
        if link:
            urls.append(link)


# =====================
# Scraping loop
# =====================
for url in urls:
    print(f"Scraping {url}...")
    try:
        driver.get(url)
        time.sleep(3)  # wait for page to load

        soup = BeautifulSoup(driver.page_source, "html.parser")

        # Selector per site
        article_body = None
        if "cnnindonesia.com" in url:
            article_body = soup.find('div', class_='detail-text')
        elif "tempo.co" in url:
            article_body = soup.find('div', itemprop='articleBody')
        else:
            article_body = soup.find("article") or soup.find(role="main")

        if article_body:
            paragraphs = [p.get_text() for p in article_body.find_all("p")]

            # Sanitize URL untuk nama file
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

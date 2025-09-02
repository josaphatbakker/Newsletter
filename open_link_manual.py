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
    "https://kumparan.com/kumparannews/tampang-7-anggota-brimob-yang-lindas-ojol-affan-kurniawan-25kZEB9HkrN",
    "https://news.okezone.com/read/2025/08/29/338/3166282/breaking-news-massa-kembali-geruduk-mako-brimob-kwitang-lempar-batu-hingga-petasan-ke-aparat,"
    "https://liks.suara.com/read/2025/08/29/130415/sudahlah-tertindas-dilindas-pula-kesaksian-teman-affan-kurniawan-yang-dilindas-rantis-brimob",
    "https://www.metrotvnews.com/read/NA0CEd80-digunakan-ojol-ini-sejarah-dan-alasan-pita-hitam-jadi-simbol-duka",
    "https://www.liputan6.com/news/read/6145761/dari-balik-megahnya-gedung-jakarta-ada-kisah-affan-kurniawan-dan-rumah-kontrakan-kecil-di-gang-sempit",
    "https://nasional.kompas.com/read/2025/08/27/12110091/didukung-tempo-scan-satgas-mbg-kadin-resmikan-6-sppg-secara-serentak",
    "https://www.cnbcindonesia.com/news/20250829131356-4-662539/wakil-ketua-komisi-iii-dpr-ahmad-sahroni-digeser-jadi-anggota-komisi-i",
    "https://www.idntimes.com/news/indonesia/kapolri-minta-maaf-dan-menyesal-soal-rantis-lindas-pria-berjaket-ojol-00-vdzm7-2z81tc",
    "https://www.bbc.com/indonesia/articles/cn475k3gwk3o",
    "https://www.tempo.co/digital/whatsapp-kini-bisa-bantu-kamu-tulis-pesan-pilihan-kalimat-dari-meta-ai-2064157",
    "https://www.cnnindonesia.com/nasional/20250829130502-32-1267829/sahroni-dicopot-dari-komisi-iii-usai-viral-respons-kritik-bubarkan-dpr",
    "https://news.detik.com/berita/d-8085738/bem-ui-mengheningkan-cipta-untuk-affan-yang-tewas-dilindas-rantis-brimob",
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

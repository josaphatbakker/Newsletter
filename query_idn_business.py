import csv
import json
import os
from serpapi import GoogleSearch
from datetime import datetime

API_KEY = "af9c2cf96722c43a3164906022d77d9566b182f3025feecb25140d65ef90ca98"

def get_unique_filename(base_name, extension="csv"):
    filename = f"{base_name}.{extension}"
    counter = 1
    while os.path.exists(filename):
        filename = f"{base_name}({counter}).{extension}"
        counter += 1
    return filename

def scrape_story_token(story_token, limit=10):
    """Ambil berita dari story_token"""
    params = {
        "engine": "google_news",
        "story_token": story_token,
        "hl": "id",
        "gl": "ID",
        "api_key": API_KEY
    }
    try:
        search = GoogleSearch(params)
        results = search.get_dict()
        return results.get("news_results", [])[:limit]
    except Exception as e:
        print(f"❌ Error fetching story token {story_token}: {e}")
        return []

def scrape_world_news(headline_limit=5, story_limit=10):
    params = {
        "engine": "google_news",
        "topic_token": "CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx6TVdZU0FtbGtHZ0pKUkNnQVAB",
        "hl": "id",
        "gl": "ID",
        "api_key": API_KEY
    }

    try:
        search = GoogleSearch(params)
        results = search.get_dict()
    except Exception as e:
        print(f"❌ Error fetching world news: {e}")
        return

    news_results = results.get("news_results", [])[:headline_limit]
    if not news_results:
        print("⚠️ No news found.")
        return

    base_filename = f"link_idn_business"
    filename = get_unique_filename(base_filename)

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Type", "Title", "Link", "Source", "Published"])

        for idx, news in enumerate(news_results, start=1):
            highlight = news.get("highlight", {})
            headline_title = (highlight.get("title") or news.get("title") or "").strip()

            # Skip Top News
            if "top news" in headline_title.lower():
                continue

            headline_link = highlight.get("link") or news.get("link") or ""
            headline_source = highlight.get("source", {}).get("name") or news.get("source", {}).get("name") or ""
            headline_date = highlight.get("date") or news.get("date") or ""

            writer.writerow([f"Headline {idx}", headline_title, headline_link, headline_source, headline_date])
            print(f"\n📰 Headline {idx}: {headline_title}")

            # Ambil hanya story pertama yang valid
            stories = news.get("stories", [])
            first_valid_story = None
            for s in stories:
                story_title = (s.get("title") or "").strip()
                if s.get("story_token") and story_title and not any(
                    bad in story_title.lower() for bad in ["posts on x", "frequently asked questions", "top news"]
                ):
                    first_valid_story = s
                    break

            if first_valid_story:
                story_token = first_valid_story.get("story_token")
                story_results = scrape_story_token(story_token, limit=story_limit)

                for story_news in story_results:
                    title = story_news.get("title", "").strip()
                    # skip jika invalid
                    if not title or any(bad in title.lower() for bad in ["posts on x", "frequently asked questions", "top news"]):
                        continue

                    link = story_news.get("link", "")
                    source = story_news.get("source", {}).get("name", "")
                    date = story_news.get("date", "")

                    writer.writerow([f"Story from Headline {idx}", title, link, source, date])
                    print(f"   📌 {title} ({source})")

    print(f"\n✅ Saved results to {filename}")

if __name__ == "__main__":
    scrape_world_news(headline_limit=5, story_limit=10)

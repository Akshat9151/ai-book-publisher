import requests
from bs4 import BeautifulSoup
import os
from versioning.version_store import save_version
 
# 🧠 Fetch chapter text from URL and save
def fetch_chapter_text(url, chapter_num):
    res = requests.get(url)
    soup = BeautifulSoup(res.text, 'html.parser')

    content_div = soup.find("div", {"class": "mw-parser-output"})
    paragraphs = content_div.find_all("p")
    text = "\n\n".join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])

    os.makedirs("scraping", exist_ok=True)
    file_path = f"scraping/chapter{chapter_num}.txt"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

    return text, file_path

# 🧠 Basic reward score based on word count
def reward_score(text):
    length = len(text.split())
    if length > 300:
        return 1.0
    elif length > 150:
        return 0.7
    else:
        return 0.4

# 🧠 Full scrape pipeline used in FastAPI
def full_scrape_pipeline(url: str, chapter_number: int) -> dict:
    try:
        # Step 1: Fetch and save chapter
        chapter_text, saved_path = fetch_chapter_text(url, chapter_number)

        # Step 2: Reward score & word count
        score = reward_score(chapter_text)
        word_count = len(chapter_text.split())

        # Step 3: Save version
        save_version(chapter_number, "original", chapter_text)

        # Step 4: Return results
        return {
            "success": True,
            "chapter_path": saved_path,
            "reward_score": score,
            "words": word_count
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

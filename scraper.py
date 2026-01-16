# scraper.py

import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import os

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

    print(f"✅ Chapter {chapter_num} saved to {file_path}")
    return text

def capture_screenshot(url, chapter_num):
    os.makedirs("screenshots", exist_ok=True)
    screenshot_path = f"screenshots/chapter{chapter_num}.png"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.screenshot(path=screenshot_path, full_page=True)
        browser.close()

    print(f"📸 Screenshot saved to {screenshot_path}")
    return screenshot_path

def reward_score(text):
    length = len(text.split())
    if length > 300:
        score = 1.0
    elif length > 150:
        score = 0.7
    else:
        score = 0.4
    print(f"🏆 Reward Score: {score} (Words: {length})")
    return score

def full_scrape_pipeline(url, chapter_num):
    text = fetch_chapter_text(url, chapter_num)
    screenshot = capture_screenshot(url, chapter_num)
    reward = reward_score(text)

    return {
        "chapter_saved": f"scraping/chapter{chapter_num}.txt",
        "screenshot_saved": screenshot,
        "reward_score": reward
    }

if __name__ == "__main__":
    url = "https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1/Chapter_1"
    result = full_scrape_pipeline(url, 1)
    print(result)

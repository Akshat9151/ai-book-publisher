# rl/trainer.py
import os
from utils.llm_utils import rewrite_text
from utils.reward_utils import reward_score
from rl.logger import log_reward
from rl.prompts import get_prompt

REWRITTEN_DIR = "rewritten"
SCRAPED_DIR = "scraping"


def rl_loop(chapter_range=range(1, 2)):
    os.makedirs(REWRITTEN_DIR, exist_ok=True)

    for chapter in chapter_range:
        original_path = os.path.join(SCRAPED_DIR, f"chapter{chapter}.txt")

        if not os.path.exists(original_path):
            print(f"❌ Chapter {chapter} not found.")
            continue

        with open(original_path, "r", encoding="utf-8") as f:
            original = f.read()

        prompt = get_prompt()
        rewritten = rewrite_text(original, prompt)
        score = reward_score(rewritten)

        rewritten_path = os.path.join(REWRITTEN_DIR, f"chapter{chapter}_rl.txt")
        with open(rewritten_path, "w", encoding="utf-8") as f:
            f.write(rewritten)

        print(f"✅ Chapter {chapter} rewritten with reward: {score}")
        log_reward(chapter, score, prompt)


if __name__ == "__main__":
    rl_loop(chapter_range=range(1, 4))

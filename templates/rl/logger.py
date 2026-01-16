import csv
import os

LOG_FILE = "rl/reward_log.csv"

def log_reward(chapter, score, prompt):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    header = ["chapter", "score", "prompt"]

    file_exists = os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(header)
        writer.writerow([chapter, score, prompt])

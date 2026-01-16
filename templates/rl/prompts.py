import random

PROMPTS = [
    "Rewrite this chapter in simpler language.",
    "Summarize the content while keeping the meaning.",
    "Make the chapter more engaging for a younger audience.",
    "Paraphrase the content to improve clarity."
]

def get_prompt():
    return random.choice(PROMPTS)

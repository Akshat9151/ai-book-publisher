from transformers import pipeline

# Load once globally to avoid repeated load
rewrite_pipe = pipeline("text2text-generation", model="t5-small")

def rewrite_text(content: str) -> str:
    prompt = f"Rewrite this chapter in simple language:\n{content[:1000]}"
    result = rewrite_pipe(prompt, max_length=512, do_sample=True)[0]['generated_text']
    return result 

def review_text(content: str) -> dict:
    prompt = (
        "You are a book reviewer. Read the following text and:\n"
        "1. Give a score out of 10\n"
        "2. Provide 2-line feedback.\n\nText:\n" + content[:1000]
    )
    review = rewrite_pipe(prompt, max_length=128, do_sample=True)[0]['generated_text']

    return {
        "review_score": "8",  # optional: extract from model output if you want
        "comments": review
    }
def review_text(text):
    return {
        "review_score": 8.5,
        "comments": "Well-written and relevant content."
    }

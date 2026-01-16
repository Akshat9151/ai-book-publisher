def ai_reviewer_feedback(text: str) -> dict:
    """
    Dummy AI reviewer logic: reward if grammar or AI-related terms are present.
    Replace with actual LLM call later.
    """
    reward = 0
    improvements = []
 
    if "AI" in text:
        reward += 1
        improvements.append("✔️ Used short form 'AI' instead of 'Artificial Intelligence'")

    if len(text.split()) > 500:
        reward += 2
        improvements.append("✔️ Length is sufficient (>500 words)")

    if "." not in text:
        improvements.append("⚠️ Might need better sentence structure")

    return {
        "score": reward,
        "comments": improvements
    }

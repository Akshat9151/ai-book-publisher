def reward_score(text: str) -> float:
    """
    Returns a reward score based on word count.
    You can upgrade this to use readability, quality, etc.
    """
    word_count = len(text.split())

    if word_count > 300:
        return 1.0
    elif word_count > 150:
        return 0.7 
    else:
        return 0.4

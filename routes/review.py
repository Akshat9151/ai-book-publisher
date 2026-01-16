from fastapi import APIRouter, Request
from utils.llm_utils import review_text
import os
from versioning.version_store import save_version  # Optional: to save reviewed version

router = APIRouter()

@router.post("/review-chapter")
async def review_chapter(request: Request):
    data = await request.json()
    chapter_num = data.get("chapter")
    rewritten_path = f"rewritten/chapter{chapter_num}_rewrite.txt"

    if not os.path.exists(rewritten_path):
        return {"success": False, "error": "Rewritten chapter not found."}

    with open(rewritten_path, "r", encoding="utf-8") as f:
        content = f.read()

    review = review_text(content)

    review_file = f"reviews/chapter{chapter_num}_review.txt"
    with open(review_file, "w", encoding="utf-8") as f:
        f.write(f"Score: {review['review_score']}\nComments: {review['comments']}")

    # Optional: Save reviewed version with score
    save_version(f"chapter{chapter_num}", "reviewed", content)

    # ✅ RETURN with key "score" for frontend
    return {
        "success": True,
        "score": review['review_score'],         # ✅ Fix: changed from review_score to score
        "feedback": review['comments']           # ✅ Fix: changed to feedback
    }

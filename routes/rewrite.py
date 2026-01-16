from fastapi import APIRouter, Request
from utils.llm_utils import rewrite_text
from versioning.version_store import save_version
import os

router = APIRouter()

@router.post("/rewrite-chapter")
async def rewrite_chapter(request: Request):
    data = await request.json()
    chapter_num = data.get("chapter")

    original_path = f"scraping/chapter{chapter_num}.txt"
    if not os.path.exists(original_path):
        return {"success": False, "error": "Original chapter not found."}

    # Read original content
    with open(original_path, "r", encoding="utf-8") as f:
        original_content = f.read()

    # Rewrite using LLM
    rewritten_text = rewrite_text(original_content)

    # Save rewritten text to file
    rewritten_path = f"rewritten/chapter{chapter_num}_rewrite.txt"
    with open(rewritten_path, "w", encoding="utf-8") as f:
        f.write(rewritten_text)

    # Save version in versioning system (important: use inside the route)
    save_version(chapter_num, "rewritten", rewritten_text)

    return {
        "success": True,
        "rewritten_content": rewritten_text,
        "saved_path": rewritten_path
    }

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from utils.scraper_utils import full_scrape_pipeline
from utils.ai_reviewer import ai_reviewer_feedback
from api.voice_routes import router as voice_router




import os
import re

app = FastAPI()
app.include_router(voice_router)


# Mount static + templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
app.mount("/screenshots", StaticFiles(directory="screenshots"), name="screenshots")


# ---------------- Models ---------------- #
class ChapterRequest(BaseModel):
    chapter: int

class ScrapeRequest(BaseModel):
    url: str
    chapter_number: int

class HumanEdit(BaseModel):
    filename: str
    content: str

# ---------------- Helpers ---------------- #
def mock_ai_spin(text: str) -> str:
    text = text.replace("Artificial Intelligence", "AI")
    text = text.replace("intelligent", "smart")
    text = re.sub(r"\btechnology\b", "tech", text)
    text = re.sub(r"\bsystem(s)?\b", r"platform\1", text)
    return text

def simple_reward_score(original: str, rewritten: str) -> float:
    orig_words = set(original.lower().split())
    new_words = set(rewritten.lower().split())
    if not orig_words: return 0.0
    diff = 100 * (1 - len(orig_words & new_words) / len(orig_words))
    return round(diff, 2)

# ---------------- Routes ---------------- #
@app.get("/")
def home():
    return {"message": "✅ AI Book Publisher API is working!"}

@app.get("/frontend")
def render_ui(request: Request):
    return templates.TemplateResponse("frontend.html", {"request": request})

@app.post("/scrape-chapter")
def scrape_chapter(req: ScrapeRequest):
    try:
        result = full_scrape_pipeline(req.url, req.chapter_number)
        return {
            "success": True,
            "message": "✅ Chapter scraped successfully.",
            **result
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/rewrite-chapter")
def rewrite_chapter(req: ChapterRequest):
    try:
        input_path = f"scraping/chapter{req.chapter}.txt"
        version_dir = f"versions/chapter{req.chapter}"
        os.makedirs(version_dir, exist_ok=True)
        output_path = f"{version_dir}/v1_ai.txt"

        if not os.path.exists(input_path):
            return {"success": False, "error": "❌ Chapter not scraped yet!"}

        with open(input_path, "r", encoding="utf-8") as f:
            original = f.read()

        rewritten = mock_ai_spin(original)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(rewritten)

        reward = simple_reward_score(original, rewritten)

        return {
            "success": True,
            "rewritten_content": rewritten[:2000],
            "saved_path": output_path,
            "reward_score": reward
        }

    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/submit-human-edit")
def save_human_edit(req: HumanEdit):
    try:
        os.makedirs("versions", exist_ok=True)
        version_path = f"versions/edited_{req.filename}"

        with open(version_path, "w", encoding="utf-8") as f:
            f.write(req.content)

        return {
            "success": True,
            "message": f"✅ Human edit saved at {version_path}"
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/review-chapter")
def review_chapter(req: ChapterRequest):
    try:
        path = f"versions/chapter{req.chapter}/v1_ai.txt"
        if not os.path.exists(path):
            return {"success": False, "error": "❌ Rewritten chapter not found."}

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        review = ai_reviewer_feedback(content)
        return {
            "success": True,
            "chapter": req.chapter,
            "review_score": review["score"],
            "comments": review["comments"]
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/chapters")
def list_chapters():
    try:
        files = os.listdir("scraping")
        chapters = [f for f in files if f.startswith("chapter") and f.endswith(".txt")]
        return {"success": True, "chapters": chapters, "count": len(chapters)}
    except FileNotFoundError:
        return {"success": False, "error": "❌ scraping folder not found."}

@app.get("/spun-chapters")
def list_spun_chapters():
    try:
        files = os.listdir("scraping")
        spun = [f for f in files if f.startswith("spun_chapter") and f.endswith(".txt")]
        return {"success": True, "spun_chapters": spun, "count": len(spun)}
    except FileNotFoundError:
        return {"success": False, "error": "❌ scraping folder not found."}

@app.get("/download/{filename}")
def download_file(filename: str):
    file_path = f"scraping/{filename}"
    try:
        return FileResponse(path=file_path, filename=filename, media_type='text/plain')
    except Exception as e:
        return {"error": f"❌ Unable to fetch file: {str(e)}"}

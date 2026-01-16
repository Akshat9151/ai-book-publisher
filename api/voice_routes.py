from fastapi import APIRouter, UploadFile, File
import os
from utils.speech_utils import transcribe_audio

router = APIRouter()

@router.post("/voice-command")
async def voice_command(audio: UploadFile = File(...)):
    os.makedirs("voice/samples", exist_ok=True)
    path = f"voice/samples/{audio.filename}"
    
    with open(path, "wb") as f:
        f.write(await audio.read())

    text = transcribe_audio(path).lower()

    # Simple Command Extraction
    if "scrape chapter" in text:
        chapter = int(text.split("scrape chapter")[-1].strip())
        return {"action": "scrape", "chapter": chapter, "text": text}

    elif "rewrite chapter" in text:
        chapter = int(text.split("rewrite chapter")[-1].strip())
        return {"action": "rewrite", "chapter": chapter, "text": text}

    return {"action": "unknown", "text": text}

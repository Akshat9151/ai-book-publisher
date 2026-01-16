# utils/whisper_utils.py

import whisper
import os

# Load the model once globally (for performance)
model = whisper.load_model("base")  # You can also try "tiny", "small", "medium"

def transcribe_audio(file_path: str) -> str:
    result = model.transcribe(file_path)
    text = result["text"]
    
    # Save transcript
    os.makedirs("transcriptions", exist_ok=True)
    out_path = file_path.replace("audio", "transcriptions").replace(".mp3", ".txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"✅ Transcription saved: {out_path}")
    return text

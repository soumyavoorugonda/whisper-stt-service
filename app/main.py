from fastapi import FastAPI, UploadFile, File, HTTPException, Header, Request
from faster_whisper import WhisperModel
import tempfile, os

app = FastAPI()
model = WhisperModel("medium", device="cpu", compute_type="int8")
API_KEY = os.getenv("API_KEY")  

def require_api_key(x_api_key: str | None) -> None:
    if not API_KEY:
        return  # auth disabled
    if not x_api_key or x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...), x_api_key: str | None = Header(default=None, alias="X-API-Key")):
    require_api_key(x_api_key)
    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Empty file upload")
    
    suffix = os.path.splitext(file.filename or "")[1]
    tmp_path = None

    try:
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
            tmp.write(data)
            tmp_path = tmp.name
    
        segments, info = model.transcribe(tmp_path, beam_size=5)
        text = " ".join(segment.text.strip() for segment in segments if segment.text).strip()
        return {
            "language": getattr(info, "language", None),
            "text": text
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Transcription failed: {e}")

    finally:
        os.unlink(tmp_path)
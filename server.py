import os, io, tempfile
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import numpy as np
import soundfile as sf

app = FastAPI(title="Voice Master AI API")
@app.get("/")
def home():
    return FileResponse("index.html")

class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    language: str
    voice: str
    speed: float = 1.0

_kokoro = None
_indicf5 = None

def wav_response(audio, sample_rate):
    buf = io.BytesIO()
    sf.write(buf, np.asarray(audio, dtype=np.float32), sample_rate, format="WAV")
    buf.seek(0)
    return StreamingResponse(buf, media_type="audio/wav",
        headers={"Content-Disposition": 'attachment; filename="voice-master-ai.wav"'})

@app.get("/api/health")
def health():
    return {"status": "ok", "engines": {"english": "Kokoro", "bangla": "IndicF5"}}

@app.post("/api/tts")
def tts(req: TTSRequest):
    global _kokoro, _indicf5
    text = req.text.strip()
    if req.language == "en":
        try:
            from kokoro import KPipeline
            if _kokoro is None:
                _kokoro = KPipeline(lang_code="a")
            chunks = []
            for _, _, audio in _kokoro(text, voice=req.voice, speed=req.speed):
                chunks.append(np.asarray(audio, dtype=np.float32))
            if not chunks:
                raise RuntimeError("Kokoro returned no audio.")
            return wav_response(np.concatenate(chunks), 24000)
        except Exception as e:
            raise HTTPException(500, f"English TTS error: {e}")
    elif req.language == "bn":
        ref_audio = os.getenv("BENGALI_REF_AUDIO", "")
        ref_text = os.getenv("BENGALI_REF_TEXT", "")
        if not ref_audio or not ref_text or not os.path.isfile(ref_audio):
            raise HTTPException(503, "Bangla engine needs a permitted Bengali reference voice WAV and its exact transcript configured on the server. Do not use anyone's voice without permission.")
        try:
            from transformers import AutoModel
            if _indicf5 is None:
                _indicf5 = AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True)
            audio = _indicf5(text, ref_audio_path=ref_audio, ref_text=ref_text)
            audio = np.asarray(audio, dtype=np.float32)
            if audio.dtype == np.int16:
                audio = audio.astype(np.float32) / 32768.0
            return wav_response(audio, 24000)
        except Exception as e:
            raise HTTPException(500, f"Bangla TTS error: {e}")
    else:
        raise HTTPException(400, "Only English (en) and Bangla (bn) are supported.")

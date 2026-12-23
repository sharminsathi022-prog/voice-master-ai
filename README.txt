VOICE MASTER AI — Phase 2 (server-backed starter)

WHAT IS INCLUDED
- English + Bangla UI
- FastAPI backend endpoint /api/tts
- English Kokoro integration (server-side)
- Bangla IndicF5 integration hook
- WAV audio response with browser playback and download

IMPORTANT REALITY CHECK
- This is source code, not a hosted live website. It must be deployed to a server with the model dependencies installed.
- Kokoro is the English engine. Install the correct PyTorch/audio dependencies for your server/GPU and verify voice IDs supported by your installed Kokoro version.
- IndicF5 supports Bengali but requires a reference audio clip AND exact transcript. Use a voice recording you own or have explicit permission to use. Set BENGALI_REF_AUDIO and BENGALI_REF_TEXT on the server. The model card explicitly requires these inputs and permission for voice cloning.
- IndicF5 model access may require accepting Hugging Face model conditions.
- This package returns WAV, which is playable and downloadable. MP3 conversion can be added later with FFmpeg.
- Free open-source weights do not mean free hosting: a GPU server may cost money. CPU may be slow.

RUN
1. Extract the ZIP on a computer/server.
2. Create a Python 3.10/3.11 environment.
3. Install PyTorch suitable for your machine, then: pip install -r requirements.txt
4. For IndicF5, install the official package as instructed at https://huggingface.co/ai4bharat/IndicF5 and accept its model conditions.
5. Set BENGALI_REF_AUDIO to a WAV file and BENGALI_REF_TEXT to the exact words spoken in that audio. Only use a speaker with permission.
6. Run: uvicorn server:app --host 0.0.0.0 --port 8000
7. Open http://localhost:8000

NOTES
This is a development starter. Before public launch, add authentication, request limits, queueing, abuse protection, file cleanup, HTTPS, and deployment secrets. Do not put model tokens or secrets in frontend JavaScript.

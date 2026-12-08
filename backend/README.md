# CropAdvisor API

Run `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000` from `backend/`.

Swagger: `/docs`. Routes under `/api/v1`: `GET /health`, `GET /weather`, `POST /agent/consult`, `POST /speech/transcribe`, `POST /speech/synthesize`, and `POST /sync/reports`. Weather calls Open-Meteo. AI, cloud TTS, speech transcription, authentication and sync endpoints deliberately return explicit unavailable responses until providers and reviewed safety controls are implemented. Never expose provider keys to the frontend.

# CropAdvisor

**Speak Naturally. Farm Intelligently.** A mobile-first, offline-capable PWA prototype for multilingual farming guidance. This repository contains a working React application, local consultation history, browser-native voice controls, Open-Meteo weather integration, client-side English PDF reports, a service-worker app shell, and a modular FastAPI backend scaffold.

> **Demo Mode is on by default.** Demo consultations and the initial weather tile are visibly labelled sample data. The sample response is not a diagnosis and does not cite sources as if retrieved. The app never claims Gemini, Fish Audio, Firebase, local AI or offline speech models are connected.

## Run the application

Requirements: Node.js 18+ and npm.

```bash
npm install
npm run dev
```
Open the Vite URL. Build check: `npm run build`. Production preview: `npm run preview`.

The uploaded `Agriculture Farming Practices.jpg` is used as the dashboard hero background, optimized through browser sizing rather than replaced with a stock placeholder. It remains in `public/farm-field.jpg`.

## What works now

- Responsive dashboard, navigation, multilingual UI labels (English, Kannada, Tamil), accessible large-text/reduced-motion controls.
- Browser SpeechRecognition when supported and online; explicit permission/error handling, transcript display, timer and stop action. The sample-question path is available for demo testing.
- Browser speechSynthesis playback in English only; play/pause/resume/stop through the advisory dialog. Kannada/Tamil generated advice and TTS are deliberately not spoken as if translated; language selection changes the interface labels, not agent language detection.
- Open-Meteo live current weather and a five-day payload via the API. Frontend fetches current observations by geolocation when approved, otherwise Vijayapura coordinates. No fabricated cached forecast is presented as live; saved/demo forecast is clearly labelled.
- Local consultation history in localStorage and client-generated English PDF report download (jsPDF).
- My Farm optional local fields; crop guidance assumptions and limitations; settings and local delete controls.
- Installable manifest and service worker caches app shell/static resources after an online visit. PWA shell is not an offline AI model.
- FastAPI contracts and explicit provider-not-configured responses. Weather API adapter uses Open-Meteo.

## Honest capability boundaries

| Capability | Current status |
|---|---|
| Google/Firebase sign-in, account isolation | Not configured; no password collection |
| Gemini agricultural agent / reviewed ICAR-KVK retrieval | Backend adapter scaffolded; not enabled |
| Fish Audio S2.1 Pro | Not configured; provider support/pronunciation not verified |
| Whisper / IndicConformer backend transcription | Not configured; browser recognition is only an online browser feature |
| Offline local speech recognition/TTS or AI | Not implemented; not advertised as available |
| IndexedDB/offline knowledge packs/sync queue | Not implemented; consultation storage currently localStorage, with no cloud sync |
| Weather | Live Open-Meteo on refresh; initial card uses clearly labelled sample data. Offline display is not live |
| Crop suitability ranking | Conversational UI/provisional prompt; no fabricated scores or live regional crop database |
| PDF | Works locally for saved/demo consultations; English labels and guidance; non-English transcripts remain original with translation explicitly marked unavailable |

The project brief refers to a CropAdvisor Blueprint PDF, but no PDF was present in the provided files; the attached agricultural field photo was used as the requested UI visual.

## Backend

```bash
cd backend
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Open `http://localhost:8000/docs`. See `backend/README.md` and `backend/app/models/contracts.py`. Use `.env.example` for variable names only. Provider integrations are not silently simulated.

## PWA / offline

The service worker is registered in production builds only. Visit while online once to cache the shell. It does not make the AI, voice recognition, voice generation or weather provider work offline. Browser speech capabilities vary by browser and language. Avoid acting on expired weather data. There are no offline model/knowledge packs in this build.

## Testing

- `npm run build` checks TypeScript and bundles the app.
- Manually test browser widths ~375px, 768px and desktop; navigate all six screens.
- Test browser microphone allow/deny and unsupported-SpeechRecognition behavior in an HTTPS context (localhost is allowed).
- Test live weather refresh with geolocation approved/denied and offline; verify timestamp and sample/live labels.
- Generate a sample consultation PDF and verify that it is in English and contains the limitations.
- To test PWA caching, build and serve production, visit online, then reload offline.
- Backend smoke check: `GET /api/v1/health`; weather request requires internet. Agent/TTS/speech/sync return intentional explicit errors until configured.

No authentication security, cloud account isolation, production rate limiting, audio upload handling, provider credentials, or sync deduplication has been certified. Do not deploy as a production agronomic decision system without reviewed retrieval, field validation, and security testing.

## Team boundaries

Suggested branches: `frontend` (React UI), `voice` (recognition/TTS adapters), `agent-backend` (FastAPI, Gemini and reviewed retrieval), `offline-data` (IndexedDB, verified knowledge packs and sync). Contracts live in `backend/app/models/contracts.py` and frontend `src/types/index.ts`.

from fastapi import APIRouter, HTTPException, Query
from app.models.contracts import ConsultationRequest, AudioRequest, SyncRecord
from app.services.agent import consult
from app.services.weather import get_weather

router=APIRouter(prefix="/api/v1")
@router.get("/health")
def health():
    return {"status":"ok","demo_mode":True,"providers":{"gemini":"not configured","fish_audio":"not configured","speech_recognition":"not configured","authentication":"not configured"}}
@router.get("/weather")
async def weather(latitude:float=Query(ge=-90,le=90),longitude:float=Query(ge=-180,le=180),place:str="Farmer location"):
    return await get_weather(latitude,longitude,place)
@router.post("/agent/consult")
async def agent_consult(req:ConsultationRequest):
    return await consult(req)
@router.post("/speech/transcribe")
def transcribe():
    raise HTTPException(501,"Speech recognition provider is not configured. Browser speech recognition requires internet and browser support.")
@router.post("/speech/synthesize")
def synthesize(req:AudioRequest):
    raise HTTPException(503,"Cloud TTS is not configured. No Fish Audio request was sent.")
@router.post("/sync/reports")
def sync_reports(record:SyncRecord):
    raise HTTPException(503,"Authenticated cloud storage is not configured. Local records remain on this device.")

from fastapi import HTTPException
from app.config import settings

async def consult(payload):
    # Gemini is intentionally not called until credentials and a reviewed retrieval layer are configured.
    # Avoid manufacturing sources or pesticide advice. Replace this adapter with a grounded Gemini + ICAR/KVK RAG service.
    if not settings.gemini_api_key:
        raise HTTPException(status_code=503, detail="AI consultation is not configured. Use locally saved guidance or enable explicitly labelled Demo Mode in the client.")
    raise HTTPException(status_code=501, detail="Gemini adapter is scaffolded but not enabled: reviewed agricultural retrieval and safety validation are required before serving live advice.")

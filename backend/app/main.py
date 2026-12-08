from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.config import settings
app=FastAPI(title="CropAdvisor API",version="0.1.0",description="Modular agricultural guidance API. Unconfigured AI providers fail explicitly.")
app.add_middleware(CORSMiddleware,allow_origins=[o.strip() for o in settings.cors_origins.split(",")],allow_credentials=True,allow_methods=["GET","POST","DELETE"],allow_headers=["Authorization","Content-Type"])
app.include_router(router)
@app.get("/")
def root(): return {"name":"CropAdvisor API","docs":"/docs","api":"/api/v1"}

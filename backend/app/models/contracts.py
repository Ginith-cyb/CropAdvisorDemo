from datetime import datetime
from enum import StrEnum
from typing import Literal
from pydantic import BaseModel, Field, HttpUrl

class IntentCategory(StrEnum):
    CROP_DISEASE = "crop_disease"
    PEST_MANAGEMENT = "pest_management"
    CROP_SELECTION = "crop_selection"
    WEATHER = "weather"
    SOIL = "soil_management"
    IRRIGATION = "irrigation"
    NUTRIENT = "nutrient_deficiency"
    GENERAL = "general_guidance"
    UNKNOWN = "unknown"

class Transcript(BaseModel):
    text: str = Field(min_length=1, max_length=6000)
    language: str = Field(min_length=2, max_length=16)
    confidence: float | None = Field(default=None, ge=0, le=1)

class AgriculturalFacts(BaseModel):
    crop: str | None = None
    symptoms: list[str] = []
    soil_type: str | None = None
    location: str | None = None
    growth_stage: str | None = None
    duration: str | None = None
    water_availability: str | None = None
    season: str | None = None
    previous_activities: list[str] = []

class EvidenceSource(BaseModel):
    name: str
    url: HttpUrl | None = None
    retrieved_at: datetime | None = None
    limitation: str | None = None

class Advisory(BaseModel):
    problem_identified: str
    possible_causes: list[str]
    recommended_solution: list[str]
    maintenance_prevention: list[str]
    follow_up: list[str]
    evidence: list[EvidenceSource] = []
    uncertainty: str
    language: str
    demo: bool = False

class ConsultationRequest(BaseModel):
    transcript: Transcript
    context: list[Transcript] = Field(default_factory=list, max_length=20)
    facts: AgriculturalFacts = Field(default_factory=AgriculturalFacts)

class ConsultationResponse(BaseModel):
    intent: IntentCategory
    facts: AgriculturalFacts
    advisory: Advisory
    status: Literal["live", "demo"]

class WeatherResponse(BaseModel):
    latitude: float
    longitude: float
    place: str
    current: dict
    daily: dict
    source: str = "Open-Meteo"
    updated_at: datetime
    cached: bool = False

class AudioRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    language: str
    speed: float = Field(default=1.0, ge=0.7, le=1.3)

class SyncRecord(BaseModel):
    record_id: str = Field(min_length=6, max_length=100)
    user_id: str | None = None
    payload: dict

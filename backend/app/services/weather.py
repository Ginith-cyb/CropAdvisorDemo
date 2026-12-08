from datetime import datetime, timezone
import httpx
from fastapi import HTTPException

async def get_weather(latitude: float, longitude: float, place: str):
    params={"latitude":latitude,"longitude":longitude,"current":"temperature_2m,apparent_temperature,relative_humidity_2m,precipitation,weather_code,wind_speed_10m","daily":"precipitation_probability_max,precipitation_sum,weather_code","timezone":"auto","forecast_days":5}
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response=await client.get("https://api.open-meteo.com/v1/forecast",params=params)
            response.raise_for_status()
            data=response.json()
        return {"latitude":latitude,"longitude":longitude,"place":place,"current":data.get("current",{}),"daily":data.get("daily",{}),"updated_at":datetime.now(timezone.utc),"cached":False}
    except (httpx.HTTPError, ValueError) as exc:
        raise HTTPException(status_code=502, detail="Weather provider unavailable. Retry when connected; no live forecast was returned.") from exc

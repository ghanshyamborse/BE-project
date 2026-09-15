"""
Weather API Integration.
========================
Fetches weather data from the open-meteo API.
"""
import httpx
import logging
from typing import Any, Dict, Optional
from datetime import datetime, timezone
import sys
import os

from sqlalchemy.orm import Session
from app.config import get_settings
from app.models.weather import WeatherRecord

logger = logging.getLogger(__name__)
settings = get_settings()

async def fetch_weather_data(lat: float, lon: float) -> Optional[Dict[str, Any]]:
    """Fetches current weather data from open-meteo API."""
    url = f"{settings.weather_api_base_url}/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,weather_code",
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params, timeout=10.0)
            response.raise_for_status()
            return response.json()
    except Exception as e:
        logger.error(f"Failed to fetch weather data: {e}")
        return None

def map_weather_code_to_condition(code: int) -> str:
    """Maps open-meteo WMO weather codes to string conditions."""
    if code == 0:
        return "clear"
    elif code in [1, 2, 3]:
        return "cloudy"
    elif code in [45, 48]:
        return "fog"
    elif code in [51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82]:
        return "rain"
    elif code in [71, 73, 75, 77, 85, 86]:
        return "snow"
    elif code in [95, 96, 99]:
        return "storm"
    else:
        return "unknown"

async def update_location_weather(db: Session, location_id: int, lat: float, lon: float) -> Optional[WeatherRecord]:
    """Fetches and saves weather data for a location."""
    raw_data = await fetch_weather_data(lat, lon)
    if not raw_data or "current" not in raw_data:
        return None
        
    current = raw_data["current"]
    
    record = WeatherRecord(
        location_id=location_id,
        recorded_at=datetime.now(timezone.utc),
        temperature=current.get("temperature_2m"),
        humidity=current.get("relative_humidity_2m"),
        precipitation=current.get("precipitation"),
        wind_speed=current.get("wind_speed_10m"),
        condition=map_weather_code_to_condition(current.get("weather_code", -1)),
        raw_data=raw_data
    )
    
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

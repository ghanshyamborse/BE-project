"""
Helper utilities.
==================
Common helper functions used across the application.
"""

from datetime import datetime, timezone


def utc_now() -> datetime:
    """Return current UTC datetime (timezone-aware)."""
    return datetime.now(timezone.utc)


def format_datetime(dt: datetime) -> str:
    """Format datetime for API responses."""
    if dt is None:
        return None
    return dt.isoformat()


def parse_geojson_point(latitude: float, longitude: float) -> dict:
    """Create a GeoJSON Point from coordinates."""
    return {
        "type": "Point",
        "coordinates": [longitude, latitude],
    }


def wkt_point(latitude: float, longitude: float) -> str:
    """Create a WKT POINT string for PostGIS."""
    return f"SRID=4326;POINT({longitude} {latitude})"


def calculate_density(count: int, area: float) -> float:
    """
    Calculate density (objects per unit area).
    Returns 0 if area is zero or negative.
    """
    if area <= 0:
        return 0.0
    return count / area


def classify_congestion(density: float, thresholds: dict = None) -> str:
    """
    Classify congestion level based on density.

    Default thresholds (configurable):
    - low: density < 0.3
    - moderate: 0.3 <= density < 0.7
    - high: density >= 0.7
    """
    if thresholds is None:
        thresholds = {"low": 0.3, "moderate": 0.7}

    if density < thresholds["low"]:
        return "low"
    elif density < thresholds["moderate"]:
        return "moderate"
    else:
        return "high"


def classify_crowd_level(density: float, thresholds: dict = None) -> str:
    """
    Classify crowd level based on density.

    Default thresholds:
    - normal: density < 0.3
    - moderate: 0.3 <= density < 0.7
    - high: density >= 0.7
    """
    if thresholds is None:
        thresholds = {"normal": 0.3, "moderate": 0.7}

    if density < thresholds["normal"]:
        return "normal"
    elif density < thresholds["moderate"]:
        return "moderate"
    else:
        return "high"

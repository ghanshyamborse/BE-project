"""
Input validators.
==================
Common validation functions for request data.
"""

import re
from pathlib import Path

# Supported video formats for CCTV recordings
SUPPORTED_VIDEO_FORMATS = {".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv"}

# Valid domains
VALID_DOMAINS = {"traffic", "crowd"}

# Valid congestion/crowd levels
VALID_TRAFFIC_LEVELS = {"low", "moderate", "high"}
VALID_CROWD_LEVELS = {"normal", "moderate", "high"}
VALID_RISK_LEVELS = {"low", "moderate", "high"}

# Valid event statuses
VALID_EVENT_STATUSES = {"planned", "active", "completed", "cancelled"}

# Valid event types
VALID_EVENT_TYPES = {
    "religious_festival",
    "music_festival",
    "cultural_programme",
    "sports_event",
    "political_rally",
    "exhibition",
    "public_function",
    "fair",
}

# Valid alert severities
VALID_SEVERITIES = {"info", "warning", "critical"}


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_video_path(path: str) -> bool:
    """Check if path points to a supported video file."""
    if not path:
        return False
    suffix = Path(path).suffix.lower()
    return suffix in SUPPORTED_VIDEO_FORMATS


def validate_coordinates(latitude: float, longitude: float) -> bool:
    """Validate geographic coordinates."""
    return -90 <= latitude <= 90 and -180 <= longitude <= 180


def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Validate password strength (academic-level).
    Returns (is_valid, message).
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one digit."
    return True, "Password is valid."

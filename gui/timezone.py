# timezone.py
from datetime import datetime
import pytz

# Extended timezone dictionary
TIMEZONES = {
    # Asia
    "IST (India)": "Asia/Kolkata",
    "Tokyo (Japan)": "Asia/Tokyo",
    "Beijing (China)": "Asia/Shanghai",
    "Dubai (UAE)": "Asia/Dubai",
    "Singapore": "Asia/Singapore",

    # Europe
    "London (UK)": "Europe/London",
    "Paris (France)": "Europe/Paris",
    "Madrid (Spain)": "Europe/Madrid",
    "Rome (Italy)": "Europe/Rome",
    "Berlin (Germany)": "Europe/Berlin",
    "Zurich (Switzerland)": "Europe/Zurich",
    "Oslo (Norway)": "Europe/Oslo",
    "Stockholm (Sweden)": "Europe/Stockholm",

    # Americas
    "NYC (USA)": "America/New_York",
    "Chicago (USA)": "America/Chicago",
    "Los Angeles (USA)": "America/Los_Angeles",
    "Toronto (Canada)": "America/Toronto",
    "São Paulo (Brazil)": "America/Sao_Paulo",

    # Africa
    "Cairo (Egypt)": "Africa/Cairo",
    "Nairobi (Kenya)": "Africa/Nairobi",
    "Cape Town (South Africa)": "Africa/Johannesburg",

    # Oceania
    "Sydney (Australia)": "Australia/Sydney",
    "Auckland (New Zealand)": "Pacific/Auckland",

    # Default
    "UTC": "UTC"
}

def get_current_time(zone_key):
    """Return current time and datetime object in given timezone."""
    tz_name = TIMEZONES.get(zone_key, "UTC")
    tz = pytz.timezone(tz_name)
    now = datetime.now(tz)
    return now.strftime("%H:%M:%S"), now

# styles.py
from datetime import datetime

def get_seasonal_style():
    """Return background and text color based on the current month (season)."""
    month = datetime.now().month

    if 3 <= month <= 5:  # Spring
        return {"bg": "#FFEBF0", "fg": "darkgreen", "season": "Spring"}
    elif 6 <= month <= 8:  # Summer
        return {"bg": "#FFF176", "fg": "black", "season": "Summer"}
    elif 9 <= month <= 11:  # Autumn
        return {"bg": "#FFB74D", "fg": "white", "season": "Autumn"}
    else:  # Winter
        return {"bg": "#0D47A1", "fg": "cyan", "season": "Winter"}

def get_environment_settings(mood: str) -> dict:
    """
    Returns environment settings based on the selected mood.
    """
    # Mapping each emotion to specific outputs
    settings = {
        "Happy": {
            "lighting": "#FFD700", 
            "lighting_name": "Bright (Yellow)", 
            "fan_speed": "Medium (Level 2)", 
            "music": "Upbeat Music"
        },
        "Sad": {
            "lighting": "#4682B4", 
            "lighting_name": "Dim Blue", 
            "fan_speed": "Low (Level 1)", 
            "music": "Calm Music"
        },
        "Stressed": {
            "lighting": "#2F4F4F", 
            "lighting_name": "Cool Dark/Cyan", 
            "fan_speed": "High (Level 3)", 
            "music": "Relaxing Music"
        },
        "Neutral": {
            "lighting": "#D3D3D3", 
            "lighting_name": "Normal (Gray)", 
            "fan_speed": "Medium (Level 2)", 
            "music": "No Music"
        }
    }
    
    return settings.get(mood, settings["Neutral"])

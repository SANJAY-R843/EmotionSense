import random
import time

class EmotionLogic:
    """
    Simulates emotion detection and maps it to environment variables (IoT).
    """
    def __init__(self):
        self.emotions = ["Happy", "Sad", "Stressed", "Neutral"]
        self.current_emotion = "Neutral"
        self.last_update_time = time.time()
        self.update_interval = 2.0  # Update emotion every 2 seconds
        self.confidence = 100.0

    def calculate_emotion(self, face_stats=None, manual_mode=False, manual_emotion="Neutral"):
        """
        Analyzes face properties (brightness, area) to semi-intelligently predict emotion.
        Also accepts a manual override mode.
        """
        current_time = time.time()
        
        if manual_mode:
            self.current_emotion = manual_emotion
            self.confidence = 100.0
            self.last_update_time = current_time
            return self.current_emotion, self.confidence

        if current_time - self.last_update_time > self.update_interval:
            self.last_update_time = current_time
            
            if face_stats is not None:
                brightness = face_stats.get('brightness', 100)
                area = face_stats.get('area', 20000)
                
                # Semi-intelligent heuristic logic
                if brightness > 120 and area > 35000:
                    # Bright and close -> high energy 
                    self.current_emotion = random.choices(["Happy", "Stressed"], [0.7, 0.3])[0]
                elif brightness < 80:
                    # Dim lighting -> low energy
                    self.current_emotion = "Sad"
                elif area < 20000:
                    # Far from camera -> disconnected/neutral
                    self.current_emotion = random.choices(["Neutral", "Sad"], [0.8, 0.2])[0]
                else:
                    # Average conditions
                    self.current_emotion = random.choices(["Neutral", "Happy", "Stressed"], [0.6, 0.2, 0.2])[0]
                
                # Higher confidence when a face is present
                self.confidence = round(random.uniform(80.0, 99.5), 1)
            else:
                # No face detected
                self.current_emotion = "Neutral"
                self.confidence = round(random.uniform(40.0, 60.0), 1)
            
        return self.current_emotion, self.confidence

    def get_environment_mapping(self, emotion):
        """Maps an emotion to specific IoT simulation configurations."""
        mapping = {
            "Happy": {
                "Background_Hex": "#F9A826", # Yellow/Gold
                "Theme_Color": "gold",
                "Fan": "Medium (50%)",
                "Fan_Speed": 50,
                "Music": "Energetic / Upbeat",
                "Lighting": "Bright Warm",
                "Emoji": "😊"
            },
            "Sad": {
                "Background_Hex": "#2196F3", # Blue
                "Theme_Color": "blue",
                "Fan": "Low (20%)",
                "Fan_Speed": 20,
                "Music": "Calm / Slow",
                "Lighting": "Dim Cool",
                "Emoji": "😢"
            },
            "Stressed": {
                "Background_Hex": "#F44336", # Red
                "Theme_Color": "red",
                "Fan": "High (100%)",
                "Fan_Speed": 100,
                "Music": "Relaxing / Ambient",
                "Lighting": "Soft Red Tint",
                "Emoji": "😫"
            },
            "Neutral": {
                "Background_Hex": "#9E9E9E", # Gray
                "Theme_Color": "gray",
                "Fan": "Medium (40%)",
                "Fan_Speed": 40,
                "Music": "None (Paused)",
                "Lighting": "Standard",
                "Emoji": "😐"
            }
        }
        return mapping.get(emotion, mapping["Neutral"])

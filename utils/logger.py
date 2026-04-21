import csv
import os
from datetime import datetime

class DataLogger:
    def __init__(self):
        self.history = []  # List of dicts: {'timestamp': time, 'mood': mood}
        
    def log_mood(self, mood: str):
        record = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'mood': mood
        }
        self.history.append(record)
        return record
        
    def export_to_csv(self, filename="mood_history.csv"):
        if not self.history:
            return False, "No data to export"
            
        try:
            with open(filename, mode='w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=['timestamp', 'mood'])
                writer.writeheader()
                writer.writerows(self.history)
            return True, f"Data successfully exported to {os.path.abspath(filename)}"
        except Exception as e:
            return False, str(e)
            
    def get_history(self):
        return self.history

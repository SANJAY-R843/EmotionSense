# AI-Powered Smart Emotion-Based Environment System (IoT Simulation)

## Project Overview
This project is a real-time, intelligent simulation system that reads human emotions through a webcam (using face detection and emotion simulation logic) and maps them to dynamic environment changes (IoT mappings like Lighting, Fan Speed, and Music). It features a modern, real-time updated UI constructed using CustomTkinter and Matplotlib.

## File Structure
- `main.py`: The entry point. Handles the core loop, tying the camera feed, UI updates, and logic together.
- `camera_module.py`: Handles OpenCV webcam integration and Haar cascading face detection in a background thread to prevent UI freezing.
- `emotion_logic.py`: Contains the logic to simulate/predict emotion shifts and maps them to specific IoT environment statuses.
- `ui_dashboard.py`: Contains the modern CustomTkinter frontend layout, components, and the embedded Matplotlib dynamic graph.
- `requirements.txt`: Project dependencies.
- `emotion_history.csv`: Auto-generated log file tracking state changes.

## Setup Instructions
1. Ensure you have Python 3.13 installed.
2. Install the required dependencies:
   `pip install -r requirements.txt`
3. Run the application:
   `python main.py`
4. Click "Start Camera" on the UI to initiate the simulation.

## Viva Support

- **2-3 Line Explanation**: This system captures real-time video to detect user faces and simulates emotion recognition using Python logic. Based on the inferred emotion (e.g., Happy, Sad, Stressed), it dynamically updates a professional dashboard dashboard showcasing mapped modifications to theoretical IoT devices such as lights, fans, and music.
- **Working Principle**: The camera captures frames on a background thread. The AI pipeline runs face detection mapping via OpenCV algorithms and hands off to an emotional logic module. The Tkinter GUI loop synchronously polls the state frame-by-frame (at ~30 FPS), updating visual labels and the matplotlib chart, creating a non-blocking environment management simulation.
- **Features List**:
  - Live threaded webcam streaming with face bounds.
  - Real-time IoT environment dashboard (Lighting, Fan progress, Music status).
  - Dynamic embedded matplotlib historical graph tracking mapped sentiments.
  - Automated state tracking exported to CSV logging (`emotion_history.csv`).
- **Future Scope**:
  - Deep learning emotion detection (Integrating advanced CNN models rather than simulated logic tracking).
  - Real IoT cloud integration to actually trigger smart lighting/fan APIs rather than simulation.
  - Integration with Voice assistants for a unified Smart Home automation suite.

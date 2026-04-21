# Smart Emotion-Based Environment System (IoT Simulation)

A fully functional desktop-based IoT simulation built in Python that intelligently adjusts environmental conditions (lighting, fan speed, and acoustic environment) based on user emotion input.

## Folder Structure
```
e:\Emotion_iot_project\
│
├── main.py                     # Main Application entrypoint and Dashboard
├── requirements.txt            # Python dependencies
├── README.md                   # Complete documentation
│
├── docs/
│   └── PRESENTATION.md         # Viva support (Explanation, Principles, Outputs)
│
├── logic/
│   ├── __init__.py
│   └── environment_mapper.py   # Core logic mapping Emotion to Environment Settings
│
├── utils/
│   ├── __init__.py
│   ├── logger.py               # Handles writing history to CSV
│   └── visualizer.py           # Handles real-time matplotlib graphing
│
└── assets/
    └── sounds/                 # Add '.mp3' here to play physical audio  
        └── README.txt          
```

## Step-by-Step Setup Instructions

### 1. Requirements
Ensure you have **Python 3.8+** installed on your system.

### 2. Install Required Libraries
Open your terminal or command prompt, navigate to the `e:\Emotion_iot_project` directory, and install the required modules by executing:

```powershell
python -m pip install -r requirements.txt
```
*(Packages include: customtkinter, matplotlib, pygame, Pillow)*

### 3. Run the Simulation
Execute the main file to boot up the application dashboard:

```powershell
python main.py
```

### 4. Optional Advanced Features Setup
- **Audio Simulation**: To enable real physical audio to play instead of just visual indicators, download three MP3 files and place them inside the `assets/sounds/` folder renamed to: `upbeat.mp3`, `calm.mp3`, and `relaxing.mp3`.
- **Export Data**: During runtime or after toggling *Auto Mode*, click the green button on the lower left of the dashboard to generate `mood_history.csv` locally.

---

## Simulated Sample Outputs & Expected UI

1. **Happy Mode Selection**
   - **User Input**: Clicks the 'Happy' dashboard button.
   - **IoT Output**: Lighting widget instantly shifts to **Bright Yellow (#FFD700)**, Fan speed displays **Medium**, system mounts `upbeat.mp3`. 
   - **Graph Output**: Matplotlib line jumps up to the Highest Y-Axis Index level seamlessly.

2. **Sad Mode Selection**
   - **User Input**: Clicks the 'Sad' dashboard button.
   - **IoT Output**: Lighting widget dims out shifting to a deeper **Blue (#4682B4)**, Fan speed throttles to **Low**, system prepares sequential `calm.mp3`.
   - **Graph Output**: Data line drops efficiently marking the emotional down-step with an exact Timestamp.

3. **Continuous Auto-Simulation**
   - **User Input**: Toggles "Auto Simulation Mode".
   - **Behavior**: The GUI takes over completely. Every 4 to 8 seconds, it pushes a randomized payload bridging continuous "sensor" data. Visual widgets transition without clicks and the analytics dashboard graph grows dynamically.
   
*Note: Refer to `docs/PRESENTATION.md` for dedicated viva support, quick explanations, and future scope ideas.*

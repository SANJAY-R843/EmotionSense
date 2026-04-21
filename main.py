import os
import threading
import time
import random
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import pygame

from logic.environment_mapper import get_environment_settings
from utils.logger import DataLogger
from utils.visualizer import Visualizer

# Attempt to initialize pygame mixer for audio playing capabilities
try:
    pygame.mixer.init()
    AUDIO_ENABLED = True
except Exception as e:
    print(f"Warnings: Pygame audio engine disabled natively. ({e})")
    AUDIO_ENABLED = False

# Configure the modern UI theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class IoTEnvironmentApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Smart Emotion-Based Environment System")
        self.geometry("950x700")
        self.minsize(800, 600)
        
        self.logger = DataLogger()
        self.auto_mode = False
        
        # Build the UI layout
        self._build_ui()
        
        # Give UI short delay before initial data population
        self.after(500, lambda: self.set_mood("Neutral"))
        
    def _build_ui(self):
        # 1. Title/Header Frame
        header = ctk.CTkLabel(self, text="🧠 Smart Emotion-Based Environment Platform", 
                              font=ctk.CTkFont(size=26, weight="bold"))
        header.pack(pady=(20, 10))
        
        # 2. Main Content Container
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Use simple grids for right vs left column
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)
        main_frame.grid_rowconfigure(0, weight=1)
        
        # ==========================================
        # LEFT PANEL: Controls & Status Dashboard
        # ==========================================
        left_panel = ctk.CTkFrame(main_frame)
        left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        # -- Section: Select Current Mood --
        input_label = ctk.CTkLabel(left_panel, text="User Emotional Input", font=ctk.CTkFont(size=18, weight="bold"))
        input_label.pack(pady=(20, 5))
        
        btn_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        # Happy Button
        self.btn_happy = ctk.CTkButton(btn_frame, text="😊 Happy", fg_color="#D4AF37", hover_color="#B8860B", text_color="black",
                                       font=ctk.CTkFont(weight="bold"), command=lambda: self.set_mood("Happy"))
        self.btn_happy.grid(row=0, column=0, padx=5, pady=5)
        
        # Sad Button
        self.btn_sad = ctk.CTkButton(btn_frame, text="😢 Sad", fg_color="#4682B4", hover_color="#315A7D", 
                                     font=ctk.CTkFont(weight="bold"), command=lambda: self.set_mood("Sad"))
        self.btn_sad.grid(row=0, column=1, padx=5, pady=5)
        
        # Stressed Button
        self.btn_stressed = ctk.CTkButton(btn_frame, text="😫 Stressed", fg_color="#CD5C5C", hover_color="#8B0000", 
                                          font=ctk.CTkFont(weight="bold"), command=lambda: self.set_mood("Stressed"))
        self.btn_stressed.grid(row=1, column=0, padx=5, pady=5)
        
        # Neutral Button
        self.btn_neutral = ctk.CTkButton(btn_frame, text="😐 Neutral", fg_color="gray", hover_color="#4f4f4f", 
                                         font=ctk.CTkFont(weight="bold"), command=lambda: self.set_mood("Neutral"))
        self.btn_neutral.grid(row=1, column=1, padx=5, pady=5)
        
        # Auto Mode Toggle
        self.auto_switch_var = ctk.IntVar(value=0)
        self.auto_switch = ctk.CTkSwitch(left_panel, text="Auto Simulation Mode (Randomize)", 
                                         variable=self.auto_switch_var, command=self.toggle_auto_mode,
                                         font=ctk.CTkFont(slant="italic"))
        self.auto_switch.pack(pady=15)
        
        
        # -- Section: Live Status Hardware Output --
        status_label = ctk.CTkLabel(left_panel, text="IoT Hardware Output", font=ctk.CTkFont(size=18, weight="bold"))
        status_label.pack(pady=(25, 10))
        
        # Lighting indicator
        self.light_frame = ctk.CTkFrame(left_panel, corner_radius=10, height=60)
        self.light_frame.pack_propagate(False) # lock height
        self.light_frame.pack(fill="x", padx=30, pady=5)
        self.light_label = ctk.CTkLabel(self.light_frame, text="💡 Lighting: ---", font=ctk.CTkFont(size=16, weight="bold"))
        self.light_label.pack(expand=True)
        
        # Fan indicator
        self.fan_frame = ctk.CTkFrame(left_panel, corner_radius=10, height=60, fg_color="#2b2b2b")
        self.fan_frame.pack_propagate(False)
        self.fan_frame.pack(fill="x", padx=30, pady=5)
        self.fan_label = ctk.CTkLabel(self.fan_frame, text="🌀 Fan Speed: ---", font=ctk.CTkFont(size=16, weight="bold"))
        self.fan_label.pack(expand=True)
        
        # Music indicator
        self.music_frame = ctk.CTkFrame(left_panel, corner_radius=10, height=60, fg_color="#2b2b2b")
        self.music_frame.pack_propagate(False)
        self.music_frame.pack(fill="x", padx=30, pady=5)
        self.music_label = ctk.CTkLabel(self.music_frame, text="🎵 Speaker Output: ---", font=ctk.CTkFont(size=16, weight="bold"))
        self.music_label.pack(expand=True)
        
        # Export Button
        btn_export = ctk.CTkButton(left_panel, text="💾 Export Data to CSV", fg_color="#228B22", hover_color="#006400", 
                                   command=self.export_data)
        btn_export.pack(pady=(30, 20), side="bottom")
        
        
        # ==========================================
        # RIGHT PANEL: Data Visualization Analytics
        # ==========================================
        right_panel = ctk.CTkFrame(main_frame)
        right_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        
        graph_label = ctk.CTkLabel(right_panel, text="📊 Live Analytics Dashboard", font=ctk.CTkFont(size=18, weight="bold"))
        graph_label.pack(pady=(20, 10))
        
        # Graph container
        self.graph_frame = ctk.CTkFrame(right_panel, fg_color="#1e1e1e", corner_radius=10)
        self.graph_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Initialize matplotlib figure inside the container
        self.visualizer = Visualizer(self.graph_frame)

    def set_mood(self, mood):
        # 1. Update backend logging dictionary
        self.logger.log_mood(mood)
        
        # 2. Update graphing chart
        self.visualizer.update_graph(self.logger.get_history())
        
        # 3. Pull settings logic mapping
        settings = get_environment_settings(mood)
        
        # 4. Trigger Hardware Simulations (UI Updates)
        # -> Lighting Update
        light_hex = settings["lighting"]
        self.light_frame.configure(fg_color=light_hex)
        text_color = "black" if mood in ["Happy", "Neutral"] else "white"
        self.light_label.configure(text=f"💡 Lighting: {settings['lighting_name']}", text_color=text_color)
        
        # -> Fan Speed Update
        self.fan_label.configure(text=f"🌀 Fan Speed: {settings['fan_speed']}")
        
        # -> Speaker Output Update
        self.music_label.configure(text=f"🎵 Speaker Output: {settings['music']}")
        
        # 5. Play Actual Sound if loaded
        self.play_sound(mood)
        
    def play_sound(self, mood):
        if not AUDIO_ENABLED:
            return
            
        pygame.mixer.music.stop() # stop existing track
        
        # Link expected filenames based on mood
        sound_files = {
            "Happy": "upbeat.mp3",
            "Sad": "calm.mp3",
            "Stressed": "relaxing.mp3",
        }
        
        sounds_dir = os.path.join(os.path.dirname(__file__), 'assets', 'sounds')
        filename = sound_files.get(mood)
        
        if filename:
            filepath = os.path.join(sounds_dir, filename)
            if os.path.exists(filepath):
                try:
                    pygame.mixer.music.load(filepath)
                    pygame.mixer.music.play(-1) # -1 means loop indefinitely
                except Exception as e:
                    print(f"Error playing {filename}: {e}")
                    
    def toggle_auto_mode(self):
        self.auto_mode = self.auto_switch_var.get() == 1
        if self.auto_mode:
            self._auto_mode_loop()
            
    def _auto_mode_loop(self):
        if self.auto_mode:
            moods = ["Happy", "Sad", "Stressed", "Neutral"]
            next_mood = random.choice(moods)
            self.set_mood(next_mood)
            
            # Queue the next auto change between 4 and 8 seconds
            delay = random.randint(4000, 8000)
            self.after(delay, self._auto_mode_loop)
            
    def export_data(self):
        # Attempt to save the CSV into workspace
        success, msg = self.logger.export_to_csv()
        if success:
            messagebox.showinfo("Export Successful", f"Database dumped effectively.\\\nLocation: {msg}")
        else:
            messagebox.showerror("Export Failed", "There was an error generating the CSV.\\\n" + msg)


if __name__ == "__main__":
    # Ensure asset directory architecture exists on first run
    os.makedirs(os.path.join(os.path.dirname(__file__), 'assets', 'sounds'), exist_ok=True)
    
    app = IoTEnvironmentApp()
    app.mainloop()

import customtkinter as ctk
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import collections

class UIDashboard(ctk.CTkFrame):
    """
    The main UI Dashboard for the Emotion IoT system.
    Handles layout and updates for camera feed, environment info, and graphs.
    """
    def __init__(self, master, start_cam_callback, stop_cam_callback, **kwargs):
        super().__init__(master, **kwargs)
        
        # --- Layout Configuration ---
        self.grid_columnconfigure(0, weight=1) # Left Panel Info
        self.grid_columnconfigure(1, weight=2) # Right Panel Camera + Graph
        self.grid_rowconfigure(0, weight=1)

        # ====== LEFT PANEL (Status & IoT) ======
        self.left_panel = ctk.CTkFrame(self, corner_radius=15)
        self.left_panel.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        self.left_panel.grid_columnconfigure(0, weight=1)

        # Title
        self.title_label = ctk.CTkLabel(self.left_panel, text="EmotionSense AI Dashboard", font=ctk.CTkFont(size=22, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Camera Status Indicator
        self.status_indicator = ctk.CTkLabel(self.left_panel, text="🔴 STOPPED", font=ctk.CTkFont(size=12, weight="bold"), text_color="red")
        self.status_indicator.grid(row=1, column=0, pady=0)

        # Emotion Display
        self.emotion_label = ctk.CTkLabel(self.left_panel, text="Neutral 😐", font=ctk.CTkFont(size=40, weight="bold"))
        self.emotion_label.grid(row=2, column=0, padx=20, pady=(5, 5))
        
        # Confidence
        self.conf_frame = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.conf_frame.grid(row=3, column=0, padx=20, pady=(0, 10))
        self.confidence_label = ctk.CTkLabel(self.conf_frame, text="Confidence: --%", font=ctk.CTkFont(size=14))
        self.confidence_label.pack(side="left", padx=5)
        self.confidence_progress = ctk.CTkProgressBar(self.conf_frame, width=120)
        self.confidence_progress.pack(side="right", padx=5)
        self.confidence_progress.set(0)

        # Mode Selection
        self.mode_frame = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.mode_frame.grid(row=4, column=0, padx=20, pady=5, sticky="ew")
        self.mode_switch = ctk.CTkSwitch(self.mode_frame, text="Auto AI", command=self.toggle_mode)
        self.mode_switch.pack(side="left", padx=5)
        self.mode_switch.select()
        self.manual_dropdown = ctk.CTkOptionMenu(self.mode_frame, values=["Happy", "Sad", "Stressed", "Neutral"], state="disabled", width=100)
        self.manual_dropdown.pack(side="right", padx=5)

        # IoT Status Container
        self.iot_frame = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.iot_frame.grid(row=5, column=0, padx=20, pady=10, sticky="ew")
        self.iot_frame.grid_columnconfigure(1, weight=1)

        # Lighting
        ctk.CTkLabel(self.iot_frame, text="💡 Lighting:", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=0, sticky="w", pady=10)
        self.lighting_val = ctk.CTkLabel(self.iot_frame, text="Standard", font=ctk.CTkFont(size=16))
        self.lighting_val.grid(row=0, column=1, sticky="e", pady=10)

        # Fan
        ctk.CTkLabel(self.iot_frame, text="🌀 Fan:", font=ctk.CTkFont(size=16, weight="bold")).grid(row=1, column=0, sticky="w", pady=10)
        self.fan_val = ctk.CTkLabel(self.iot_frame, text="Medium", font=ctk.CTkFont(size=16))
        self.fan_val.grid(row=1, column=1, sticky="e", pady=10)
        
        self.fan_progress = ctk.CTkProgressBar(self.left_panel)
        self.fan_progress.grid(row=6, column=0, padx=40, pady=(0, 20), sticky="ew")
        self.fan_progress.set(0.4)

        # Music
        ctk.CTkLabel(self.iot_frame, text="🎵 Music:", font=ctk.CTkFont(size=16, weight="bold")).grid(row=2, column=0, sticky="w", pady=10)
        self.music_val = ctk.CTkLabel(self.iot_frame, text="Paused", font=ctk.CTkFont(size=16))
        self.music_val.grid(row=2, column=1, sticky="e", pady=10)

        # Spacer
        self.left_panel.grid_rowconfigure(7, weight=1)

        # Controls
        self.btn_frame = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.btn_frame.grid(row=8, column=0, padx=20, pady=20)
        
        self.start_btn = ctk.CTkButton(self.btn_frame, text="▶ Start Camera", fg_color="green", hover_color="darkgreen", command=start_cam_callback)
        self.start_btn.grid(row=0, column=0, padx=5)
        
        self.stop_btn = ctk.CTkButton(self.btn_frame, text="⏹ Stop Camera", fg_color="red", hover_color="darkred", command=stop_cam_callback)
        self.stop_btn.grid(row=0, column=1, padx=5)

        # ====== RIGHT PANEL (Camera & Graph) ======
        self.right_panel = ctk.CTkFrame(self, fg_color="transparent")
        self.right_panel.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
        self.right_panel.grid_rowconfigure(0, weight=2)
        self.right_panel.grid_rowconfigure(1, weight=1)
        self.right_panel.grid_columnconfigure(0, weight=1)

        # Camera Display
        self.live_feed_label = ctk.CTkLabel(self.right_panel, text="Live Feed", font=ctk.CTkFont(size=16, weight="bold"))
        self.live_feed_label.grid(row=0, column=0, sticky="n", pady=(0, 5))
        
        self.video_frame = ctk.CTkFrame(self.right_panel, corner_radius=15)
        self.video_frame.grid(row=0, column=0, sticky="nsew", pady=(25, 10))
        self.video_frame.grid_rowconfigure(0, weight=1)
        self.video_frame.grid_columnconfigure(0, weight=1)

        self.video_label = ctk.CTkLabel(self.video_frame, text="Camera Offline", font=ctk.CTkFont(size=20))
        self.video_label.grid(row=0, column=0, sticky="nsew")

        # Graph Setup
        self.graph_frame = ctk.CTkFrame(self.right_panel, corner_radius=15)
        self.graph_frame.grid(row=1, column=0, sticky="nsew", pady=(10, 0))
        
        # Matplotlib Figure
        self.fig, self.ax = plt.subplots(figsize=(5, 2.5), dpi=100)
        self.fig.patch.set_facecolor('#2b2b2b') # Matches CTk dark theme
        self.ax.set_facecolor('#2b2b2b')
        self.ax.tick_params(colors='white')
        
        # Historical Data
        self.emotion_history_len = 20
        self.emotion_history = collections.deque([0]*self.emotion_history_len, maxlen=self.emotion_history_len)
        self.time_history = collections.deque(list(range(-20, 0)), maxlen=20)
        
        # Plot a smooth line graph: Happy = +2, Neutral = 0, Sad = -1, Stressed = -2 
        self.emotion_map = {"Stressed": -2, "Sad": -1, "Neutral": 0, "Happy": 2}
        
        self.line, = self.ax.plot(self.time_history, self.emotion_history, color='#9E9E9E', linewidth=2.5)
        self.ax.set_ylim(-2.5, 2.5)
        self.ax.set_yticks([-2, -1, 0, 2])
        self.ax.set_yticklabels(["Stressed", "Sad", "Neutral", "Happy"], color="white")
        
        self.ax.set_xlabel("Time (s)", color="white")
        self.ax.set_ylabel("Intensity", color="white")
        # Hide x ticks numbers to keep it clean, but keep the label
        self.ax.set_xticks([])
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.graph_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

    def toggle_mode(self):
        """Enables/Disables Manual Control."""
        if self.mode_switch.get() == 1:
            self.mode_switch.configure(text="Auto AI")
            self.manual_dropdown.configure(state="disabled")
        else:
            self.mode_switch.configure(text="Manual")
            self.manual_dropdown.configure(state="normal")
            
    def get_mode(self):
        """Returns True if Auto, False if Manual, and current manual value."""
        return self.mode_switch.get() == 1, self.manual_dropdown.get()

    def set_status(self, is_live):
        """Updates the status indicator."""
        if is_live:
            self.status_indicator.configure(text="🟢 LIVE FEED", text_color="green")
        else:
            self.status_indicator.configure(text="🔴 STOPPED", text_color="red")

    def update_frame(self, frame_image):
        """Updates the Tkinter label with the new camera frame."""
        self.video_label.configure(image=frame_image, text="")
        # CRITICAL FIX: Retain image reference to prevent Tkinter garbage collection
        self.video_label.image = frame_image

    def update_iot_status(self, emotion, confidence, mapping):
        """Updates all text labels and visual indicators based on emotion."""
        self.emotion_label.configure(text=f"{emotion} {mapping['Emoji']}")
        self.confidence_label.configure(text=f"Confidence: {confidence}%")
        self.confidence_progress.set(confidence / 100.0)
        
        self.lighting_val.configure(text=mapping["Lighting"], text_color=mapping["Background_Hex"])
        self.fan_val.configure(text=mapping["Fan"])
        self.music_val.configure(text=mapping["Music"])
        
        self.fan_progress.set(mapping["Fan_Speed"] / 100.0)
        self.fan_progress.configure(progress_color=mapping["Background_Hex"])
        
        # Color transition for text
        self.emotion_label.configure(text_color=mapping["Background_Hex"])

    def update_graph(self, emotion, theme_color_hex, current_time):
        """Updates the live matplotlib graph with smooth plotting."""
        y_val = self.emotion_map.get(emotion, 0)
        self.emotion_history.append(y_val)
        self.time_history.append(current_time)
        
        self.line.set_ydata(self.emotion_history)
        self.line.set_xdata(self.time_history)
        
        # Smooth line styling based on emotion color
        self.line.set_color(theme_color_hex)
        
        self.ax.set_xlim(min(self.time_history), max(max(self.time_history), min(self.time_history)+1))
        
        self.canvas.draw()
        
    def clear_video(self):
        """Resets the video display when camera is stopped."""
        try:
            self.video_label.configure(image="", text="Camera Offline")
            self.video_label.image = None
            self.video_label._image = None
        except Exception:
            pass
        self.video_label.image = None
        self.video_label._image = None

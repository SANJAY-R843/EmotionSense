import customtkinter as ctk
from PIL import Image
import csv
import time
import os

from camera_module import CameraModule
from emotion_logic import EmotionLogic
from ui_dashboard import UIDashboard

# Configure CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class EmotionIoTApp(ctk.CTk):
    """
    Main application tying together the camera, UI, and logic components.
    """
    def __init__(self):
        super().__init__()
        
        self.title("AI-Powered Smart Emotion-Based Environment System")
        self.geometry("1100x700")
        self.minsize(900, 600)
        
        # Setup Logs/Exports
        self.log_file = "emotion_history.csv"
        self._init_csv()

        # Initialize Modules
        self.camera = CameraModule(camera_index=0)
        self.logic = EmotionLogic()

        # Initialize UI Dashboard
        self.dashboard = UIDashboard(
            master=self,
            start_cam_callback=self.start_system,
            stop_cam_callback=self.stop_system
        )
        self.dashboard.pack(fill="both", expand=True)

        # Loop flags and handles
        self.is_running = False
        self.update_loop_id = None
        self._last_logged_emotion = None
        self.start_time = time.time()

        # Clean exit protocol
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def _init_csv(self):
        """Initializes the CSV file for logging emotion history."""
        if not os.path.exists(self.log_file):
            with open(self.log_file, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(["Timestamp", "Emotion", "Confidence", "Lighting", "Fan Speed", "Music"])

    def log_to_csv(self, emotion, conf, mapping):
        """Logs the current state to the CSV file."""
        with open(self.log_file, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            writer.writerow([timestamp, emotion, conf, mapping["Lighting"], mapping["Fan"], mapping["Music"]])

    def start_system(self):
        """Starts the camera and the GUI update loop."""
        if not self.is_running:
            try:
                self.start_time = time.time()
                self.camera.start()
                self.is_running = True
                self.dashboard.set_status(True)
                self.update_gui_loop()
            except RuntimeError as e:
                from tkinter import messagebox
                messagebox.showerror("Camera Error", str(e))

    def stop_system(self):
        """Stops the camera and the GUI update loop."""
        self.is_running = False
        if self.update_loop_id:
            self.after_cancel(self.update_loop_id)
            self.update_loop_id = None
        self.camera.stop()
        self.dashboard.clear_video()
        self.dashboard.set_status(False)

    def update_gui_loop(self):
        """Main update loop running sequentially using Tkinter's after()."""
        if not self.is_running:
            return

        # 1. Provide labels to camera and get current frame
        is_auto, manual_val = self.dashboard.get_mode()
        self.camera.set_label(self._last_logged_emotion if self._last_logged_emotion else "Face")
        frame = self.camera.get_frame()
        
        if frame is not None:
            # Calculate dynamic size based roughly on standard 4:3 / 16:9 aspect
            h, w = frame.shape[:2]
            scale = 480 / max(h, 1)
            new_h, new_w = int(h * scale), int(w * scale)
            
            pil_image = Image.fromarray(frame)
            ctk_img = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(new_w, new_h))
            self.dashboard.update_frame(ctk_img)

        # 2. Get emotion and logic mapping
        face_stats = self.camera.get_face_stats() if hasattr(self.camera, 'get_face_stats') else None
        emotion, confidence = self.logic.calculate_emotion(
            face_stats=face_stats,
            manual_mode=not is_auto,
            manual_emotion=manual_val if not is_auto else "Neutral"
        )
        mapping = self.logic.get_environment_mapping(emotion)

        # 3. Log to CSV if emotion changed
        if self._last_logged_emotion != emotion:
            self.log_to_csv(emotion, confidence, mapping)
            self._last_logged_emotion = emotion

        # 4. Update UI text & graphs
        current_t = time.time() - self.start_time
        self.dashboard.update_iot_status(emotion, confidence, mapping)
        self.dashboard.update_graph(emotion, mapping["Background_Hex"], current_t)

        # Loop at ~30 FPS (every 33ms)
        self.update_loop_id = self.after(33, self.update_gui_loop)

    def on_closing(self):
        """Ensure everything is stopped before closing."""
        self.stop_system()
        self.destroy()

if __name__ == "__main__":
    app = EmotionIoTApp()
    app.mainloop()

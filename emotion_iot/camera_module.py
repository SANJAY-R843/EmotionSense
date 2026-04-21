import cv2
import threading

class CameraModule:
    """
    Handles webcam access and real-time face detection using OpenCV.
    Uses threading to prevent blocking the Tkinter main loop.
    """
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.cap = None
        # Use OpenCV's built-in Haar cascade for face detection
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.is_running = False
        self.current_frame = None
        self.lock = threading.Lock()
        self._thread = None
        self.current_label = ""
        self.last_face_stats = None

    def start(self):
        """Starts the camera feed in a separate thread."""
        if not self.is_running:
            # Robust fallback logic for OpenCV on Windows
            backends = [
                (self.camera_index, cv2.CAP_DSHOW),
                (self.camera_index, cv2.CAP_MSMF),
                (self.camera_index, cv2.CAP_ANY)
            ]
            
            for index, backend in backends:
                print(f"[DEBUG] Attempting to open camera {index} with backend {backend}")
                self.cap = cv2.VideoCapture(index, backend)
                if self.cap is not None and self.cap.isOpened():
                    print("[DEBUG] Camera opened successfully")
                    break
                else:
                    if self.cap is not None:
                        self.cap.release()
                    self.cap = None

            if self.cap is None or not self.cap.isOpened():
                raise RuntimeError("Error: Could not open webcam.")
            self.is_running = True
            self._thread = threading.Thread(target=self._update, daemon=True)
            self._thread.start()

    def _update(self):
        """Continuously reads frames and detects faces."""
        frame_count = 0
        while self.is_running:
            if self.cap is not None and self.cap.isOpened():
                ret, frame = self.cap.read()
                if ret and frame is not None:
                    if frame_count % 60 == 0:
                        print("[DEBUG] Frame received")
                    frame_count += 1
                    # Convert to grayscale for face detection
                    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                    # Detect faces
                    faces = self.face_cascade.detectMultiScale(
                        gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
                    )
                    
                    face_stats = None
                    # Draw bounding box
                    for (x, y, w, h) in faces:
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                        
                        if face_stats is None:
                            face_roi = gray[y:y+h, x:x+w]
                            brightness = cv2.mean(face_roi)[0] if face_roi.size > 0 else 0
                            face_stats = {'brightness': brightness, 'area': w * h}
                            
                        # Add dynamic text label
                        label = self.current_label if self.current_label else "Face"
                        cv2.putText(frame, label, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

                    with self.lock:
                        # Convert BGR (OpenCV) to RGB (Pillow/Tkinter)
                        self.current_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                        self.last_face_stats = face_stats
                        if frame_count % 60 == 0:
                            print("[DEBUG] Frame conversion success")
                else:
                    print("[DEBUG] Failed to grab frame. Empty frame returned.")
            else:
                break

    def get_frame(self):
        """Returns the most recent frame."""
        with self.lock:
            if self.current_frame is not None:
                return self.current_frame.copy()
            return None

    def get_face_stats(self):
        """Returns the last calculated face stats (brightness, area)"""
        with self.lock:
            return self.last_face_stats

    def set_label(self, label):
        """Sets the text to overlay on the face bounding box."""
        with self.lock:
            self.current_label = label

    def stop(self):
        """Stops the camera feed and releases resources."""
        self.is_running = False
        if self.cap is not None:
            self.cap.release()

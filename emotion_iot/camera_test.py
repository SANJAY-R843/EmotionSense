import cv2
import sys

backends = [
    (0, cv2.CAP_DSHOW, "DSHOW"),
    (0, cv2.CAP_MSMF, "MSMF"),
    (0, cv2.CAP_ANY, "ANY")
]

sys.stdout.reconfigure(line_buffering=True, encoding='utf-8')
for index, backend, name in backends:
    print(f"Trying camera {index} with backend {name}")
    try:
        cap = cv2.VideoCapture(index, backend)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret and frame is not None:
                print(f"SUCCESS with index {index}, backend {name}")
                cap.release()
                sys.exit(0)
            else:
                print(f"Failed to read frame with index {index}, backend {name}")
                cap.release()
        else:
            print(f"Failed to open with index {index}, backend {name}")
    except Exception as e:
        print(f"Exception with index {index}, backend {name}: {e}")

print("No camera found.")

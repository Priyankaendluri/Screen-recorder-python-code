import cv2
import numpy as np
import pyautogui
import time

def screen_recorder(filename="screen_recording.avi", duration=10, fps=10):
    print("🎬 Recording will start in 3 seconds...")
    time.sleep(3)

    # Get screen size
    screen_width, screen_height = pyautogui.size()
    
    # Define video codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*"XVID")
    out = cv2.VideoWriter(filename, fourcc, fps, (screen_width, screen_height))

    start_time = time.time()

    print("📹 Recording...")
    while True:
        # Take screenshot
        img = pyautogui.screenshot()

        # Convert image to numpy array
        frame = np.array(img)

        # Convert RGB to BGR (for OpenCV)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        # Write frame to video file
        out.write(frame)

        # Stop after duration
        if (time.time() - start_time) > duration:
            break

    # Release everything
    out.release()
    print(f"✅ Recording finished. Saved as '{filename}'")

if __name__ == "__main__":
    # Record for 10 seconds
    screen_recorder(duration=10)


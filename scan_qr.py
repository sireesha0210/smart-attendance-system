import cv2
from pyzbar.pyzbar import decode
from datetime import datetime
import pandas as pd

# Initialize camera
cap = cv2.VideoCapture(0)

# Load existing attendance or create new
try:
    attendance = pd.read_csv("attendance.csv")
except:
    attendance = pd.DataFrame(columns=["ID", "Name", "Time"])

print("📷 Starting QR Scan... Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    for qr in decode(frame):
        data = qr.data.decode('utf-8')
        student_id, name = data.split(',')

        # Check if already marked
        if not ((attendance['ID'] == student_id) & (attendance['Time'].str.startswith(datetime.now().strftime('%Y-%m-%d')))).any():
            time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            attendance.loc[len(attendance)] = [student_id, name, time_now]
            attendance.to_csv("attendance.csv", index=False)
            print(f"✅ Attendance marked for {name} at {time_now}")

        # Draw box on QR
        pts = qr.polygon
        for i in range(len(pts)):
            cv2.line(frame, pts[i], pts[(i + 1) % len(pts)], (0, 255, 0), 3)

    cv2.imshow("Smart Attendance System", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

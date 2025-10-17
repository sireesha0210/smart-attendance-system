# 📸 Smart Attendance System (QR Code Based)

A Python-based project that marks attendance by scanning QR codes using a webcam.

## 🚀 Features
- Generate unique QR codes for each student
- Scan QR codes using webcam
- Automatically log attendance with timestamp
- Save attendance in `attendance.csv`

## 🛠️ Tech Stack
- Python  
- OpenCV  
- pyzbar  
- qrcode  
- pandas  

## 📦 Installation
```bash
pip install opencv-python pyzbar qrcode pandas
```

## ▶️ How to Run
1. Run `generate_qr.py` to create QR codes for students.  
2. Run `scan_qr.py` to start the camera and scan QR codes.  
3. Attendance will be saved in `attendance.csv`.

## 📁 Output Files
- `students.csv` → Student data  
- `attendance.csv` → Attendance records  
- `S001.png`, `S002.png`, ... → Generated QR codes  

## 💡 Future Enhancements
- Add login for teachers  
- Connect with database (MySQL or Firebase)  
- Show attendance dashboard using Flask

---

👩‍💻 **Author:** Sunkara Sai Sireesha  
📅 **GitHub Repository Example:** `https://github.com/sunkarasaisireesha/smart-attendance-system`

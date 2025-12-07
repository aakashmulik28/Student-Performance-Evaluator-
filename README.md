# 🎓 Student Performance Evaluator Using Python  
*A Smart Attendance & Performance Monitoring System*

## 📌 Overview  
The **Student Performance Evaluator** is an IoT + Python-based smart attendance and evaluation system.  
It integrates **RFID technology**, **Fingerprint biometrics**, and **Python backend** to automate student attendance and calculate performance metrics.

This project is designed for college-level attendance management and can be extended to include academic analytics.

---

## 🚀 Features

### 🔐 Biometric + RFID Authentication  
- Uses **RFID cards with EM Reader Module** for attendance logging  
- Supports **Fingerprint Sensor** for secure biometric verification  
- Separate Python scripts for  
  - **Fingerprint Enrollment**  
  - **Fingerprint Attendance**

### 🗂️ Student Database Management  
- Stores student details in SQL database  
- Automatically marks attendance with timestamps  
- Detects duplicate entries  
- Tracks student performance metrics

### 📊 Performance Evaluation  
- Calculates attendance percentage  
- Generates insights for student performance  
- Exportable reports (CSV/Excel)

### 🖥️ Python Backend  
- Clean modular Python code  
- Supports serial communication with sensors  
- Easy to extend or integrate with GUI or web app

---

## 📁 Project Structure

Student-Performance-Evaluator/
│
├── rfid_attendance.py # RFID Attendance Script
├── fingerprint_enroll.py # Fingerprint Enrollment Script
├── fingerprint_attendance.py # Fingerprint Verification Script
├── database.py # Database Connection + CRUD
├── gui.py (optional) # GUI using Tkinter / PyQt (if added)
├── utils/ # Helper modules
│ ├── serial_reader.py
│ └── logger.py
│
├── requirements.txt # Required Python packages
└── README.md

yaml
Copy code

---

## 🧰 Hardware Requirements

| Component | Description |
|----------|-------------|
| **RFID EM Reader Module** | For card-based attendance |
| **RFID Cards/Tags** | Assigned to students |
| **R305/AS608 Fingerprint Sensor** | For biometric security |
| **USB-to-Serial Converter** | For connecting sensors to PC |
| **Laptop/PC** | Python backend |

---

## 🛠️ Software Requirements

- Python 3.x  
- MySQL / SQLite  
- Required Python libraries:  
pymysql
pyserial
opencv-python (optional)
pillow

yaml
Copy code
*(All included in `requirements.txt`)*

---

## 🔧 Setup Instructions

### 1️⃣ Clone the Repository  
```bash
git clone https://github.com/<your-username>/Student-Performance-Evaluator.git
cd Student-Performance-Evaluator
2️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
3️⃣ Setup Database
Run the DB script or manually create tables (attendance, students, fingerprints).

4️⃣ Connect Hardware
Plug in RFID sensor

Connect fingerprint module

Update COM port inside .py files if necessary

5️⃣ Run the System
bash
Copy code
python rfid_attendance.py
python fingerprint_enroll.py
python fingerprint_attendance.py
📸 Project Demo (Optional Section)
Add images or GIF of your project running
(hardware + Python interface)

📌 Future Enhancements
Add Admin Dashboard (Django/Flask)

Export attendance charts

Face recognition module

Cloud sync of attendance

Mobile app integration

❤️ Author
Aakash Chandrakant Mulik
B.Tech Student — Engineering



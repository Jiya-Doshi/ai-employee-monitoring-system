# 🧠 AI-Based Employee Productivity Monitoring System

## 📌 Overview
This project is an AI-powered system developed using Flask that monitors employee productivity through real-time camera analysis. It uses computer vision techniques to detect **emotions** and **drowsiness**, helping organizations understand employee engagement and alertness.

---

## 🚀 Features
- 👤 Employee Management (Add, View, Update, Delete)
- 🎥 Camera Assignment per Employee
- 🧠 AI-Based Emotion Detection
- 😴 Drowsiness Detection using EAR (Eye Aspect Ratio)
- 📊 Admin Dashboard with Live Data
- 📈 Graphical Representation using Chart.js
- 🚨 Alert Generation for Drowsy Employees
- 🔄 Real-time Monitoring System

---

## 🛠️ Tech Stack
- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Database:** MySQL (SQLAlchemy ORM)
- **AI/ML:** OpenCV, dlib
- **Charts:** Chart.js

---

## 📂 Project Structure
```
project/
│── app.py
│── requirements.txt
│
├── base/
│ ├── com/
│ │ ├── controller/
│ │ ├── dao/
│ │ ├── vo/
│ │
│ ├── services/ # AI models & detection logic
│ ├── templates/ # HTML files
│ ├── static/ # CSS, JS, Images
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/Jiya-Doshi/ai-employee-monitoring-system.git
cd ai-employee-monitoring-system
```
### 2. Create virtual environment (optional)
```bash
conda create -n ai_project python=3.9
conda activate ai_project
```
### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 4. Run the project
```bash
python app.py
```
### 📊 Dashboard Preview
- Total Sessions  
- Active Monitoring  
- AI Detection Count  
- Alerts Generated  
- Emotion & Drowsiness Charts  

### 🧠 How It Works
1. Admin assigns cameras to employees  
2. Camera captures real-time video  
3. AI model detects:
   - Emotion  
   - Eye movement (drowsiness)  
4. Data is stored in database  
5. Dashboard displays analytics & alerts

### ⚠️ Note
Large AI model files are not included in this repository.
Please download required models separately and place them in:
`base/services/models/`

### 🔮 Future Enhancements
- Face Recognition for employee identification  
- Mobile application integration  
- Cloud deployment  
- Advanced analytics dashboard 

### 👩‍💻 Author
Jiya Doshi

⭐ If you like this project

Give it a star ⭐ on GitHub!

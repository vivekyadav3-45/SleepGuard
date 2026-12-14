# 💤 SleepGuard AI

### Your Personal AI Wake-Up Assistant

SleepGuard AI is a Python-based computer vision application that monitors prolonged eye closure through a webcam and delivers funny voice alerts to help users stay awake and focused.

> "You're not getting paid to sleep. Wake up!" 😂

---

## ✨ Features

- 📷 **Real-Time Webcam Monitoring** – Monitor your face using your laptop webcam.
- 👁️ **Eye Closure Detection** – Detect prolonged eye closure using facial landmarks.
- 🧠 **Computer Vision** – Calculate Eye Aspect Ratio (EAR) to estimate eye closure.
- 🔊 **Funny Voice Alerts** – Receive humorous voice warnings when prolonged eye closure is detected.
- ⏱️ **Configurable Detection** – Adjust sensitivity, detection duration and alert intervals.
- 📊 **Session Statistics** – Track alert counts and estimated eye-closure time.
- 📝 **Alert Logging** – Store alert events locally.
- 🔒 **Privacy Focused** – Webcam processing happens locally on your computer.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| OpenCV | Webcam and image processing |
| MediaPipe | Facial landmark detection |
| NumPy | Numerical calculations |
| pyttsx3 | Offline text-to-speech alerts |

---

## 📁 Project Structure

```text
SleepGuard/
│
├── SleepGuard.py
├── requirements.txt
├── README.md
├── .gitignore
└── alerts.log
```

*The virtual environment is created locally and is not included in the repository.*

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SleepGuard
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run SleepGuard

```bash
python SleepGuard.py
```

Allow webcam access if Windows asks for permission.

---

## 🎮 Keyboard Controls

| Key | Action |
|---|---|
| `Q` | Quit application |
| `SPACE` | Pause / Resume monitoring |

---

## 🔧 Configuration

Customize the detection settings inside `SleepGuard.py`.

```python
EAR_THRESHOLD = 0.21
SLEEP_SECONDS = 2.0
ALERT_COOLDOWN = 12
```

| Parameter | Description |
|---|---|
| EAR_THRESHOLD | Eye closure sensitivity |
| SLEEP_SECONDS | Duration before triggering an alert |
| ALERT_COOLDOWN | Minimum interval between voice alerts |

---

## 🔊 Sample Voice Alerts

- "BRO! WAKE UP! You are not getting paid to sleep!"
- "Should I call your manager?"
- "Your salary is working harder than you!"
- "Wake up! Your promotion is sleeping too!"
- "Warning! Your manager might be watching!"

---

## 🔐 Privacy & Limitations

- Webcam frames are processed locally.
- The application does not upload webcam footage.
- Detection can be affected by lighting, glasses, camera angles and facial movement.
- Prolonged eye closure is not proof of sleep.
- This project is an experimental productivity tool, not a medical sleep detector.

---

## 🚀 Future Improvements

- [ ] Modern desktop dashboard
- [ ] Live monitoring analytics
- [ ] Custom voice alerts
- [ ] Head-pose detection
- [ ] Adjustable sensitivity through UI
- [ ] Windows desktop installer
- [ ] Session history and reports

---

## 👨‍💻 Author

**Vivek Yadav**

GitHub: [@vivekyadav3-45](https://github.com/vivekyadav3-45)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a star!

**Built with Python, Computer Vision and a little office humour.** 😂

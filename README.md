# 🤖 MIRA v2.0 — Minimal Interactive Responsive Android

<p align="center">
  <img src="https://img.shields.io/badge/Arduino-Nano-blue?style=for-the-badge&logo=arduino" />
  <img src="https://img.shields.io/badge/Python-3.13-yellow?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/OpenCV-4.10-green?style=for-the-badge&logo=opencv" />
  <img src="https://img.shields.io/badge/AI-Groq%20LLaMA-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge" />
</p>

> A Human-Robot Interaction (HRI) project featuring real-time face detection, expressive OLED animations, servo head movement, ultrasonic backup sensing, and an AI-powered bilingual talking assistant.

---

## 📸 Demo

> *Video demo coming soon*

---

## ✨ Features

- 👀 **Face Detection** — Real-time face tracking via OpenCV
- 😊 **4 OLED Expressions** — Happy, Cool, Sad, Surprised
- 🔄 **Servo Head Movement** — Head turns based on detected mood
- 📡 **Ultrasonic Backup Mode** — Works without laptop using HC-SR04
- 🎙️ **Voice Recognition** — Listens to Indonesian & English commands
- 🧠 **AI Assistant** — Powered by Groq LLaMA 3.3 (bilingual responses)
- 🗣️ **Natural TTS** — Natural voice output via Microsoft Edge TTS

---

## 🛠️ Hardware

| Component | Specification |
|---|---|
| Microcontroller | Arduino Nano (ATmega328P CH340G) |
| Display | OLED 0.96" I2C SSD1306 (128x64) |
| Servo Motor | Tower Pro SG90 |
| Distance Sensor | HC-SR04 Ultrasonic |
| Camera | Laptop/Webcam |
| Breadboard | 400 Point Solderless |

---

## 💻 Software & Libraries

**Arduino:**
- Adafruit SSD1306
- Adafruit GFX
- Servo.h
- Wire.h

**Python:**
- OpenCV (opencv-contrib-python)
- PySerial
- SpeechRecognition
- Edge-TTS
- Pygame
- Groq SDK

---

## 🔌 Wiring Diagram

| Component | Arduino Nano Pin |
|---|---|
| OLED VCC | 5V |
| OLED GND | GND |
| OLED SDA | A4 |
| OLED SCL | A5 |
| Servo Signal | Pin 9 |
| Servo VCC | 5V |
| Servo GND | GND |
| HC-SR04 Trig | Pin 7 |
| HC-SR04 Echo | Pin 8 |
| HC-SR04 VCC | 5V |
| HC-SR04 GND | GND |

---

## 🚀 How to Run

### 1. Upload Arduino Code
Open mira_final.ino in Arduino IDE
Select board: Arduino Nano
Select processor: ATmega328P (Old Bootloader)
Upload

### 2. Install Python Dependencies
```bash
pip install opencv-contrib-python pyserial SpeechRecognition edge-tts pygame groq
```

### 3. Configure & Run
```python
# Edit mira_final_v2.py
ARDUINO_PORT = 'YOUR_COM_PORT'
GROQ_API_KEY = "YOUR_GROQ_API_KEY"

# Run
python mira_final_v2.py
```

### 4. Controls
- **SPACE** — Talk to MIRA
- **Q** — Quit

---

## 🧠 System Architecture

[Webcam] → [Python: Face Detection]
↓
[Mood Analysis]
↓
[Serial → Arduino Nano]
/ |
[OLED] [Servo] [Ultrasonic]
Expressions Head Move Backup Mode

[Microphone] → [Speech Recognition]
↓
[Groq LLaMA 3.3 AI]
↓
[Edge TTS Natural Voice]

---

## 📁 Project Structure

MIRA-Robot/
├── src/
│ ├── mira_final.ino # Arduino code
│ └── mira_final_v2.py # Python main program
├── docs/
│ └── wiring_diagram.png # Hardware connections
├── demo/
│ └── demo_video.mp4 # Project demo
└── README.md

---

## 👨‍💻 About the Developer

**Habibul Rahman**
Industrial Automation & Robotics Engineering Student
Universitas Pendidikan Indonesia (UPI) Bandung

> *"Started from a childhood dream of building self-aware transforming robots inspired by Tobot — MIRA is the first step toward that dream."*

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">Made with ❤️ and lots of debugging by Habibul Rahman</p>

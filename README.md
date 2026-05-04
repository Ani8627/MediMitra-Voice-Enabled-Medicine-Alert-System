# 🏥 MediMitra – Voice Enabled Medicine Alert System (Raspberry Pi + Next.js + MongoDB)

## 📌 Overview

MediMitra is a smart healthcare system designed to improve medication adherence using automated voice reminders. It combines a Raspberry Pi-based embedded system with a modern full-stack web application built using Next.js and MongoDB.

Users can manage their medicine schedules through a web interface, while the Raspberry Pi continuously monitors schedules and delivers real-time voice alerts.

---

## ✨ Key Features

* ⏰ Automated medicine reminders
* 🎙 Voice-based alerts using Raspberry Pi
* 🌐 Full-stack web application (Next.js)
* 👥 Multi-user authentication and support
* 🔔 Real-time scheduling and notifications
* 🧠 Intelligent time-based alert system
* 📊 Centralized data storage with MongoDB

---

## 🛠 Tech Stack

### 💻 Frontend & Backend (Full-Stack)

* **Framework:** Next.js
* **Language:** JavaScript
* **API Handling:** Next.js API Routes

### 🗄 Database

* **MongoDB** (for user data & medicine schedules)

### 🧠 Embedded System

* **Raspberry Pi**
* **Python**

### 🔊 Voice Processing

* `speech_recognition` (voice input)
* `pyttsx3` / `gTTS` (text-to-speech)

---

## ⚙️ System Architecture

User (Web App - Next.js)
⬇
API Routes (Next.js Backend)
⬇
MongoDB (User & Schedule Storage)
⬇
Raspberry Pi (Scheduler + Voice Engine)
⬇
Audio Output (Voice Alerts)

---

## ⚙️ Working Principle

1. User signs up / logs in via web app
2. User adds medicine schedule
3. Data is stored in MongoDB
4. Raspberry Pi fetches schedules from database
5. At scheduled time → voice alert is triggered
6. Supports multiple users simultaneously

---

## ⚙️ Installation & Setup

### 💻 Web Application Setup

```bash id="web1"
# Clone the repository
git clone https://github.com/Ani8627/MediMitra

# Navigate to project folder
cd MediMitra

# Install dependencies
npm install

# Run development server
npm run dev
```

---

### 🧠 Raspberry Pi Setup

```bash id="pi2"
# Update system
sudo apt update

# Install required Python libraries
pip install speechrecognition pyttsx3 gtts pymongo

# Run the alert system
python main.py
```

---


## 🚀 Future Improvements

* 📱 Mobile app integration
* ☁ Cloud sync & remote monitoring
* 🤖 AI-based health assistant
* 📩 SMS / WhatsApp notifications
* 🧬 Integration with wearable health devices

---

## 👨‍💻 Author

Anish Sontakke
📧 [anishks.as@gmail.com](mailto:anishks.as@gmail.com)

---

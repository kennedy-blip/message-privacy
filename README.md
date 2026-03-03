# 🔐 mesocr

A lightweight, real-time, end-to-end encrypted (E2EE) communication tool built with Python and FastAPI.

## 🚀 Features
- **End-to-End Encryption**: Messages are encrypted in the browser using CryptoJS (AES) before being sent. The server never sees plain-text messages.
- **Real-time Communication**: Powered by WebSockets for instant messaging.
- **System Notifications**: Real-time alerts when users join or leave.
- **Modern UI**: Sleek dark-mode interface with auto-scroll and timestamps.

## 🛠️ Tech Stack
- **Backend**: FastAPI (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Encryption**: CryptoJS (Frontend), Cryptography (Backend utilities)
- **Server**: Uvicorn

## 📦 Installation & Local Setup

1. **Clone the repo:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/mesocr.git](https://github.com/YOUR_USERNAME/mesocr.git)
   cd mesocr
   python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
# 🤖 Jarvis AI Assistant

A Python-based voice assistant inspired by Iron Man's Jarvis. This project allows users to interact with the computer using voice commands. It can perform tasks like opening websites, playing music, fetching latest news headlines, and answering general queries using Google Gemini AI.

---

## ✨ Features

🎙️ **Voice Recognition**

* Listens to user commands through the microphone.
* Uses speech recognition to convert voice input into text.

🔊 **Text-to-Speech Response**

* Converts Jarvis responses into natural speech.
* Uses Google Text-to-Speech (gTTS) and pyttsx3.

🌐 **Web Automation**

* Open websites using voice commands:

  * Google
  * YouTube
  * Facebook
  * LinkedIn

🎵 **Music Playback**

* Plays songs from a custom music library using voice commands.

Example:

```
Play Believer
```

📰 **News Updates**

* Fetches latest headlines using News API.
* Reads top news headlines aloud.

🤖 **AI-Powered Conversations**

* Uses Google Gemini AI to answer questions and provide intelligent responses.

---

## 🛠️ Technologies Used

* **Python**
* **SpeechRecognition** - Voice input processing
* **Google Gemini API** - AI response generation
* **gTTS (Google Text-to-Speech)** - Voice generation
* **pyttsx3** - Offline text-to-speech
* **Pygame** - Audio playback
* **Requests** - API communication
* **Webbrowser Module** - Website automation

---

## 📂 Project Structure

```
Jarvis-AI-Assistant/
│
├── main.py              # Main application and command processing
├── client.py            # AI/API related functionality
├── music_Library.py     # Stores music links
├── test_news.py         # Testing news API functionality
├── requirements.txt     # Required Python packages
├── README.md            # Project documentation
└── .gitignore           # Ignored files and secrets
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anshika-Srivastava-9/Jarvis-AI-Assistant.git
```

### 2. Navigate to project folder

```bash
cd Jarvis-AI-Assistant
```

### 3. Create virtual environment

```bash
python -m venv .venv
```

Activate virtual environment:

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Add API Keys

Create a `.env` file and add required API keys:

```
GEMINI_API_KEY=your_api_key
NEWS_API_KEY=your_api_key
```

---

## ▶️ Run the Project

Run:

```bash
python main.py
```

Say:

```
Jarvis
```

Then give your command.

Examples:

```
Open Google
Play Believer
Give me today's news
Explain machine learning
```

---

## 🔄 Working Flow

```
User Voice
     |
     ↓
Speech Recognition
     |
     ↓
Command Processing
     |
     ├── Website Opening
     |
     ├── Music Playback
     |
     ├── News Fetching
     |
     └── Gemini AI Response
              |
              ↓
        Text-to-Speech
              |
              ↓
          Jarvis Voice
```


⭐ If you like this project, consider giving it a star!

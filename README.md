> **There is a newer app:** [Jarvis-Voice-Assistant](https://github.com/rafeyshamim/Jarvis-Voice-Assistant) does text chat and voice in one terminal window. This repository is the simple first version.

# 🤖 Jarvis – Gemini AI Chatbot

**Author**: Mohd Rafey  
**Date**: 29 April 2025

Jarvis is an intelligent chatbot built using Google’s **Gemini** models. Designed as a virtual assistant, Jarvis can provide smart, AI-generated responses through natural language understanding. This version includes an introductory script where Jarvis introduces itself and credits its creator.

---

## 🧠 What Can Jarvis Do?

- Introduce itself with a custom personality
- Answer your questions using Gemini AI
- Read its answers aloud, if the computer has a speech engine (on Linux: `espeak-ng`)
- Ideal for extending into a full-featured voice or text assistant

---

## 🛠 Technologies Used

| Tech              | Purpose                          |
|------------------|----------------------------------|
| `google-genai`   | Access Gemini AI content models  |
| `pyttsx3`        | Reads the answers aloud          |
| `Python`         | Scripting and logic              |

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/rafeyshamim/Jarvis_chatbot.git
cd Jarvis_chatbot
```

### 2. Install Dependencies

Make sure you have [Python 3.10+](https://www.python.org/downloads/) installed, then:

```bash
pip install -r requirements.txt
```

### 3. Set Your API Key

Get a free key from [Google AI Studio](https://aistudio.google.com/apikey) and set it as an environment variable:

```bash
export GEMINI_API_KEY="your key"        # Linux, macOS
$env:GEMINI_API_KEY = "your key"        # Windows PowerShell
```

The model is `gemini-3.8-flash`. To use another one, set `JARVIS_MODEL`.

### 4. Run the Script

```bash
python main.py
```

---

## 🗣 Sample Prompt

The script uses the following prompt to instruct Jarvis:

> "You are a chatbot named Jarvis. Your purpose is to provide information. Start by introducing yourself to the user. Your creator's name is Rafey. He is a student at SKIT College Jaipur."

---

## 🔐 Security Note

✅ **DO NOT** hardcode sensitive credentials (like API keys) in public projects. Use `.env` files or environment variables.

---

## 📌 License

This project is open for educational and personal use. Feel free to modify and expand it!

---

## 🙋‍♂️ Creator Info

Built with ❤️ by **Mohd Rafey**, student at **SKIT College Jaipur**.

[GitHub](https://github.com/rafeyshamim) • [LinkedIn](https://www.linkedin.com/in/rafey-shamim-87657b291/) 


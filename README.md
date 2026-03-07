# 💬 ChatAssist (CHAIR)

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0+-black?style=flat&logo=flask)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-green?style=flat&logo=openai)

A full-stack AI chat assistant built with Flask and the OpenAI API. Users interact with an AI named **CHAIR** through a clean, responsive chat interface built in HTML, CSS, and JavaScript.

---

## Setup

**Prerequisites:** Python 3.10+, an [OpenAI API key](https://platform.openai.com/api-keys)

```bash
git clone https://github.com/shambaliyu-101/ChatAssist.git
cd ChatAssist
pip install -r requirements.txt
```

Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_api_key_here
```

Run the app:
```bash
python app.py
```

Visit **http://127.0.0.1:5000** in your browser.

---

## How It Works

1. User types a message in the frontend chat UI
2. JavaScript sends it to the Flask backend via `POST /api/chat`
3. Flask forwards the message to OpenAI's GPT-3.5-turbo
4. The AI reply is returned as JSON and displayed in the chat

---

## Project Structure

```
├── app.py                  # Flask backend and OpenAI API integration
├── templates/
│   └── index.html          # Chat UI
├── static/                 # CSS and JavaScript
├── requirements.txt
└── .gitignore              # Keeps .env and API keys out of version control
```

---

## Author

**Shambaliyu Najimudeen** · [LinkedIn](https://www.linkedin.com/in/shambaliyu-najimudeen) · nshambaliyu@gmail.com


# AI Chatbot with Memory

A conversational AI assistant built with Python, Groq's Llama 3.3, and Streamlit.
Features persistent conversation memory, switchable personas, real-time token tracking,
and an adjustable creativity slider.

## Screenshot

![App screenshot](screenshot.png)

## Features

- Full conversation memory — the AI remembers everything said in the session
- 5 switchable personas: general assistant, Edinburgh tour guide, Python code
  reviewer, MSc AI study buddy, and job interview coach
- Real-time token counter with context window warning
- Adjustable creativity / temperature slider
- One-click clear chat (preserves the active persona)

## Tech stack

- Python 3.11
- [Groq API](https://console.groq.com) — Llama 3.3 70B (free)
- [Streamlit](https://streamlit.io)
- python-dotenv

## How to run locally

1. Clone this repo
git clone https://github.com/Shra2003/ai-chatbot.git
cd ai-chatbot

2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Create a `.env` file with your Groq API key
GROQ_API_KEY=your_key_here

Get a free key at [console.groq.com](https://console.groq.com)

5. Run the app

streamlit run app.py

## What I learned

- How LLM APIs are stateless — memory has to be simulated by sending the full conversation history on every request
- How to manage Streamlit session_state to persist data across re-runs
- How context windows work and why token count matters in production
- How to separate concerns between API logic (chat.py) and UI logic (app.py)
- How to keep secrets safe using environment variables and .gitignore

# ai-chatbot
AI chatbot with memory, persona switcher and token counter. Built with Python, Groq &amp; Streamlit

# DVSR ChatBot

A clean, modular, terminal-based chatbot powered by **Groq** + **Llama 3.3**.

## Features

- Command-line interface
- Streaming responses (token-by-token)
- Persistent chat history (saved to `chat_history.txt`)
- Activation word ("activate")
- Exit with "end", "quit", "bye", etc.
- Easy to extend (modular structure)

## Installation

1. Clone the repo:
   ```bash
   git clone https://github.com/YOUR_USERNAME/dvsr-chatbot.git
   cd dvsr-chatbot
2. Create Virtual Environment:
    ```bash
    conda create -p venv_name python==3.10 -y
    conda activate venv/
3. Install Dependencies:
    ```bash
    pip install -r requirements.txt
4. Create .env file and add your Groq key:
    ```bash
    GROQ_API_KEY=gsk_...
5. Run:
    ```bash
    python run.py
Type activate to start chatting

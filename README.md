# 🧠 LangChain Chatbot with Groq and Streamlit

This project is a **simple real-time chatbot interface** built using:

- [LangChain](https://www.langchain.com/)
- [Groq LPU-powered models](https://console.groq.com)
- [Streamlit](https://streamlit.io)

It allows users to interact with LLMs like `llama-3.1-8b-instant` or `gemma2-9b-it` in a clean, interactive chat interface.

---

## 📌 Features

✅ Streamlit-powered web UI  
✅ Real-time chat with LLM  
✅ Groq LLM API integration  
✅ Supports streaming responses  
✅ Simple sidebar for API key & model selection  
✅ Example questions built-in  

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name/1-langchainbasic
```

### 2. Install Dependencies

Make sure you have Python 3.10 or 3.11 installed.

Using `pip`:
```bash
pip install -r requirements.txt
```

Or using [uv](https://github.com/astral-sh/uv) (a faster Python package manager):
```bash
uv pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, you can manually install:

```bash
pip install streamlit langchain langchain-groq
# or
uv add streamlit langchain langchain-groq
```

### 3. Run the App

```bash
streamlit run .\1-langchainbasic\qna_chatbot.py
```

---

## 🔐 Get Your GROQ API Key

1. Visit: [https://console.groq.com](https://console.groq.com)
2. Log in or sign up
3. Copy your API key
4. Paste it in the sidebar of the app when prompted

---

## 🧪 Example Questions

Try asking the bot:

- What is Langchain?
- Explain the Groq's LPU technology.
- How do I learn programming languages?
- Write a haiku about AI.

---

## 📁 Project Structure

```
1-langchainbasic/
├── qna_chatbot.py     # Main Streamlit app file
└── README.md          # This file
```

---

## 📌 Notes

- Make sure you’re using **Python < 3.13**, since some packages may break in 3.13+.
- If `git` is not recognized in your terminal, install Git from [git-scm.com](https://git-scm.com/downloads).

---

## 🙏 Acknowledgements

- [LangChain](https://github.com/langchain-ai/langchain)
- [Groq](https://groq.com/)
- [Streamlit](https://streamlit.io/)

---

## 📜 License

MIT License
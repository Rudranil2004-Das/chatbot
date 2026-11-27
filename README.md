# ✨ NEXUS AI — Gemini-Powered AI Assistant

<p align="center">
  <strong>Think bigger. Ask anything.</strong><br>
  A modern AI chatbot built with Streamlit and Google's Gemini API.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/Google-Gemini%20API-4285F4?logo=google" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

---

## 🚀 Overview

**NEXUS AI** is a Gemini-powered conversational AI assistant featuring a modern, futuristic interface built with Streamlit.

It provides an interactive chat experience where users can ask questions, explore ideas, learn programming concepts, and get assistance with everyday tasks.

The application combines Google's Gemini API with a custom-designed user interface featuring a dark theme, gradient accents, interactive prompt suggestions, and a dedicated conversation panel.

## ✨ Features

- **AI-Powered Conversations** — Get intelligent responses using Google's Gemini model.
- **Modern UI** — Futuristic dark interface with gradient effects and glass-style elements.
- **Interactive Chat** — Ask questions and receive responses in a conversational format.
- **Starter Prompts** — Quickly explore the assistant with predefined example prompts.
- **Conversation History** — View previous messages during the active session.
- **New Conversation** — Reset the chat and start a fresh conversation.
- **Model Configuration** — Configure the Gemini model through environment variables.
- **Responsive Layout** — Designed to provide a clean experience across different screen sizes.

## LIVE Images
<img width="1917" height="902" alt="image" src="https://github.com/user-attachments/assets/5f33f8ee-4a06-4a56-a3d7-aff4d8882439" />
<img width="1905" height="902" alt="image" src="https://github.com/user-attachments/assets/cc18b290-3b26-4b3f-9be0-2dcae37ad529" />



## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Web application framework |
| Google Gemini API | AI-powered response generation |
| Google Gen AI SDK | Gemini API integration |
| HTML & CSS | Custom interface and styling |
| Python-dotenv | Environment variable management |

## 📁 Project Structure

```text
NEXUS-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd NEXUS-AI
```

### 2. Create a Virtual Environment

Using `uv`:

```bash
uv venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

Alternatively:

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-flash-lite-latest
```

The application also supports the `GEMINI_API_KEY` environment variable as an alternative API key name.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

## 💬 How to Use

1. Launch the application.
2. Enter a question in the chat input.
3. Receive an AI-generated response from Gemini.
4. Continue the conversation with follow-up questions.
5. Use the starter prompts to explore different capabilities.
6. Select **New Conversation** to reset the current chat.

## 🔐 Security

- Keep your Gemini API key private.
- Store credentials in environment variables or a local `.env` file.
- Never commit your `.env` file to GitHub.
- Add `.env` to `.gitignore` before pushing your project.

Example `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
.streamlit/secrets.toml
```

## 🔮 Future Improvements

Potential enhancements for future versions:

- Persistent conversation storage.
- Multiple chat sessions.
- Conversation export.
- File upload and document-based question answering.
- AI-powered code assistance.
- Voice input and text-to-speech.
- Deployment with secure cloud-based API key management.

## 👨‍💻 Developer

**Rudranil Das**

- Portfolio: https://portfolio-jhlp.vercel.app/
- GitHub: https://github.com/Rudranil2004-Das
- LinkedIn: https://www.linkedin.com/in/rudranil-das-34783725b

---

<p align="center">
  <strong>Built with Python, Streamlit & Google Gemini ✨</strong><br>
  <sub>NEXUS AI — Your space to think, explore, and create.</sub>
</p>

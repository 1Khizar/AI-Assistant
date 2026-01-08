# 🤖 AI Assistant with LangGraph & Streamlit

A modern, conversational AI chatbot built with LangGraph, Streamlit, and Ollama. Features persistent conversation history, multi-threaded chat management, and a beautiful gradient UI.

## ✨ Features

- **💬 Multi-threaded Conversations**: Create and manage multiple chat sessions
- **🔄 Persistent State**: Conversation history saved with SQLite checkpointing
- **🎨 Modern UI**: Sleek gradient design with smooth animations
- **🧠 Powered by Ollama**: Uses the Qwen3-Coder:480b-cloud model
- **📱 Responsive Design**: Works seamlessly on desktop and mobile
- **⚡ Real-time Streaming**: Watch AI responses generate in real-time
- **🔖 Smart Titles**: Auto-generates conversation titles from first message

## 🏗️ Architecture

```
├── Frontend/
│   └── frontend.py          # Streamlit UI
├── Backend/
│   └── backend.py           # LangGraph chatbot logic
├── Chatbot/
│   └── chatbot.db          # SQLite checkpoint storage
├── Dockerfile              # Container configuration
└── requirements.txt        # Python dependencies
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- [Ollama](https://ollama.ai/) installed and running
- Qwen3-Coder model pulled in Ollama:

  ```bash
  ollama pull qwen3-coder:480b-cloud
  ```

### Installation

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd ai-chatbot
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**

   ```bash
   streamlit run Frontend/frontend.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

## 🐳 Docker Deployment

### Build the image

```bash
docker build -t ai-chatbot .
```

### Run the container

```bash
docker run -p 8501:8501 -v $(pwd)/Chatbot:/app/Chatbot ai-chatbot
```

The `-v` flag mounts the database directory to persist conversations across container restarts.

## 📦 Dependencies

```
streamlit
langchain-ollama
langgraph
langchain-core
sqlite3 (built-in)
```

See `requirements.txt` for specific versions.

## 🎯 Usage

1. **Start a New Chat**: Click the "✨ New Chat" button in the sidebar
2. **Send Messages**: Type your message in the input box at the bottom
3. **Switch Conversations**: Click on any conversation in the sidebar to load it
4. **View History**: All conversations are automatically saved

## 🔧 Configuration

### Change the AI Model

Edit `Backend/backend.py`:

```python
llm = ChatOllama(model="your-model-name")
```

## 🛠️ Technical Details

### LangGraph State Management

The chatbot uses LangGraph's `StateGraph` with SQLite checkpointing to maintain conversation state across sessions. Each conversation has a unique `thread_id` that tracks its history.

### Message Streaming

Responses are streamed in real-time using LangGraph's `stream_mode='messages'`, providing a smooth user experience.

### Thread Management

- Threads are automatically created and stored
- Conversation titles are generated from the first user message
- All threads are persisted in SQLite

## 👨‍💻 Author

**Khizar Ishtiaq**

---

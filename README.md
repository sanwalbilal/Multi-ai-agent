# 🤖 Multi AI Agent

A sophisticated multi-agent AI application powered by **Groq LLM**, **Tavily Search**, and **LangGraph**. This application enables advanced AI reasoning with optional real-time web search capabilities using a ReAct agent architecture.

---

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Documentation](#-api-documentation)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### Core Capabilities
- **Multiple LLM Models**: Support for Groq's advanced models (Llama 3.3-70B, Llama 3-70B)
- **ReAct Agent Architecture**: Reasoning and acting cycles for complex problem-solving
- **Web Search Integration**: Real-time web search via Tavily for current information
- **Customizable AI Behavior**: System prompts to guide agent responses
- **FastAPI Backend**: High-performance REST API
- **Streamlit Frontend**: Interactive web-based user interface

### User Experience
- **Responsive UI**: Wide-layout interface with organized tabs
- **Configuration Panel**: Easy control over API, model, and search settings
- **Response Management**: Download responses as text files
- **Error Handling**: Comprehensive error messages and troubleshooting guidance
- **Session Information**: Real-time status and connection monitoring

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Frontend (UI)                  │
│              (app/frontend/ui.py)                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                    HTTP Requests
                    (localhost:9999)
                         │
┌────────────────────────▼────────────────────────────────────┐
│                  FastAPI Backend (API)                      │
│              (app/backend/api.py)                           │
│         - Request validation                                │
│         - Response generation                               │
└────────────────────────┬────────────────────────────────────┘
                         │
                  Orchestration
                         │
┌────────────────────────▼────────────────────────────────────┐
│              AI Agent Core (LangGraph)                      │
│            (app/core/ai_agent.py)                          │
│         - ReAct Agent Creation                              │
│         - Model Selection (ChatGroq)                        │
│         - Tool Management                                   │
└────────────────────────┬────────────────────────────────────┘
                         │
          ┌──────────────┴──────────────┐
          │                             │
    ┌─────▼──────┐           ┌─────────▼──────┐
    │  ChatGroq  │           │ Tavily Search  │
    │  (LLM)     │           │  (Optional)    │
    └────────────┘           └────────────────┘
```

---

## 📦 Prerequisites

- **Python**: 3.8 or higher
- **API Keys**: 
  - Groq API Key (from [groq.com](https://groq.com))
  - Tavily API Key (from [tavily.com](https://tavily.com))
- **Internet Connection**: Required for API calls and web search

---

## 🚀 Installation

### Step 1: Clone or Extract the Project
```bash
cd Multiagent
```

### Step 2: Create a Python Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Create Environment Configuration
Create a `.env` file in the project root:
```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

**Important**: Never commit the `.env` file to version control!

### Step 5: Verify Installation
```bash
# Test imports
python -c "from app.frontend.ui import st; print('Installation successful!')"
```

---

## ⚙️ Configuration

### Environment Variables
Create or update `.env` file with your API keys:

```env
# Groq API Configuration
GROQ_API_KEY=<your-groq-api-key>

# Tavily Search API Configuration
TAVILY_API_KEY=<your-tavily-api-key>
```

### Available Models (app/config/settings.py)
- `llama3-70b-8192` - Smaller, faster model
- `llama-3.3-70b-versatile` - Larger, more capable model

To add more models, update `ALLOWED_MODEL_NAMES` in `app/config/settings.py`:

```python
ALLOWED_MODEL_NAMES = [
    "llama3-70b-8192",
    "llama-3.3-70b-versatile",
    # Add more models here
]
```

---

## 💻 Usage

### Method 1: Automated Start (Recommended)
```bash
python app/main.py
```
This automatically starts both backend and frontend services.

- **Backend API**: http://127.0.0.1:9999
- **Frontend UI**: http://127.0.0.1:8501 (automatically opens)

### Method 2: Manual Start (Development)

**Terminal 1 - Start Backend:**
```bash
uvicorn app.backend.api:app --host 127.0.0.1 --port 9999 --reload
```

**Terminal 2 - Start Frontend:**
```bash
streamlit run app/frontend/ui.py
```

### Using the Application

1. **Configure Settings** (Sidebar):
   - Set API host and port
   - Select your preferred AI model
   - Enable/disable web search

2. **Set System Prompt** (Main Interface):
   - Define how you want the AI to behave
   - Example: "You are a Python programming expert"

3. **Enter Your Query**:
   - Ask your question or provide a task
   - Click "🚀 Ask Agent"

4. **Get Results**:
   - View the AI response in real-time
   - Download response as a text file
   - Use "📋 Demo Query" for examples

### Example Queries

**Without Web Search:**
```
Explain quantum computing in simple terms
```

**With Web Search Enabled:**
```
What are the latest developments in artificial intelligence in 2024?
```

**System Prompt Example:**
```
You are an expert Python developer. Provide code examples when appropriate.
Always explain concepts clearly and concisely.
```

---

## 📁 Project Structure

```
Multiagent/
├── app/
│   ├── __init__.py
│   ├── main.py                    # Entry point - starts backend and frontend
│   ├── backend/
│   │   ├── __init__.py
│   │   └── api.py                 # FastAPI endpoints (/chat)
│   ├── frontend/
│   │   ├── __init__.py
│   │   └── ui.py                  # Streamlit UI interface
│   ├── core/
│   │   ├── __init__.py
│   │   └── ai_agent.py            # LangGraph ReAct agent logic
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py            # Configuration and environment variables
│   └── common/
│       ├── __init__.py
│       ├── logger.py              # Logging configuration
│       └── custom_exception.py    # Custom exception handling
├── custom_jenkins/
│   └── Dockerfile                 # Docker configuration for Jenkins
├── Dockerfile                      # Main Docker image
├── Jenkinsfile                     # CI/CD pipeline configuration
├── requirements.txt                # Python dependencies
├── setup.py                        # Package setup configuration
└── README.md                       # This file
```

### Key Files

| File | Purpose |
|------|---------|
| `app/main.py` | Entry point - orchestrates backend and frontend startup |
| `app/backend/api.py` | FastAPI REST API with `/chat` endpoint |
| `app/frontend/ui.py` | Streamlit web interface with tabs and configuration |
| `app/core/ai_agent.py` | ReAct agent using LangGraph and ChatGroq |
| `app/config/settings.py` | Environment configuration and model settings |

---

## 🔌 API Documentation

### POST /chat

**Description**: Generate AI responses using the ReAct agent

**Endpoint**: `POST http://127.0.0.1:9999/chat`

**Request Body**:
```json
{
  "model_name": "llama-3.3-70b-versatile",
  "system_prompt": "You are a helpful assistant",
  "messages": ["What is machine learning?"],
  "allow_search": true
}
```

**Request Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model_name` | string | Yes | One of the allowed models |
| `system_prompt` | string | Yes | Behavior guidance for the AI |
| `messages` | array[string] | Yes | List of query messages |
| `allow_search` | boolean | Yes | Enable/disable web search |

**Response** (Success - 200):
```json
{
  "response": "Machine learning is a subset of artificial intelligence..."
}
```

**Response** (Error - 400):
```json
{
  "detail": "Invalid model name"
}
```

**Response** (Error - 500):
```json
{
  "detail": "Failed to get AI response"
}
```

### Example cURL Request
```bash
curl -X POST http://127.0.0.1:9999/chat \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "llama-3.3-70b-versatile",
    "system_prompt": "You are a helpful assistant",
    "messages": ["Explain blockchain technology"],
    "allow_search": false
  }'
```

---

## 🐛 Troubleshooting

### Issue: "Connection Error: Cannot connect to backend"

**Causes & Solutions**:
1. **Backend not running**
   ```bash
   # Check if backend is running
   # If not, start it:
   uvicorn app.backend.api:app --host 127.0.0.1 --port 9999
   ```

2. **Wrong port/host configuration**
   - In sidebar, verify API host is `127.0.0.1` and port is `9999`

3. **Firewall blocking connection**
   - Allow port 9999 in your firewall settings

### Issue: "Invalid API Key"

**Solutions**:
1. Verify `.env` file exists with correct keys:
   ```bash
   cat .env
   ```

2. Check API keys are valid:
   - Groq: https://console.groq.com
   - Tavily: https://tavily.com/dashboard

3. Reload environment:
   ```bash
   # Restart backend and frontend
   ```

### Issue: "Request Timeout"

**Solutions**:
1. **Complex queries take longer**: Increase timeout or simplify query
2. **Slow internet**: Check internet connection
3. **Server overloaded**: Try again or use a faster model

### Issue: "Web Search Not Working"

**Solutions**:
1. Verify `TAVILY_API_KEY` is set correctly
2. Check internet connection
3. Ensure "Enable Web Search" checkbox is enabled in sidebar

### Issue: "Module Not Found" Error

**Solutions**:
1. Verify virtual environment is activated:
   ```bash
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Debug Mode

Enable detailed logging:
```python
# In app/common/logger.py
# Set logging level to DEBUG
logging.basicConfig(level=logging.DEBUG)
```

---

## 📊 Performance Tips

### Optimization Strategies

1. **Model Selection**:
   - Use `llama3-70b-8192` for faster responses
   - Use `llama-3.3-70b-versatile` for complex tasks

2. **Web Search**:
   - Disable when not needed (faster responses)
   - Enable only for queries requiring current information

3. **System Prompts**:
   - Keep concise but specific
   - Avoid overly complex instructions

4. **Query Optimization**:
   - Be specific in your questions
   - Break complex tasks into smaller queries

---

## 🐳 Docker Deployment

### Building Docker Image
```bash
docker build -t multi-ai-agent:0.1 .
```

### Running with Docker
```bash
docker run -p 8501:8501 -p 9999:9999 \
  -e GROQ_API_KEY=<your-key> \
  -e TAVILY_API_KEY=<your-key> \
  multi-ai-agent:0.1
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `langchain-groq` | Latest | Groq LLM integration |
| `langchain-community` | Latest | Community tools (Tavily) |
| `langgraph` | Latest | ReAct agent orchestration |
| `langchain-core` | Latest | Core LangChain functionality |
| `fastapi` | Latest | Backend REST API |
| `uvicorn` | Latest | ASGI server |
| `streamlit` | Latest | Frontend UI framework |
| `pydantic` | Latest | Data validation |
| `python-dotenv` | Latest | Environment variable management |

See [requirements.txt](requirements.txt) for complete list.

---

## 🤝 Contributing

### Development Setup

1. Fork and clone the repository
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature
   ```

3. Make your changes and commit:
   ```bash
   git add .
   git commit -m "Add feature: description"
   ```

4. Push and create a Pull Request

### Code Guidelines

- Follow PEP 8 style guide
- Add docstrings to functions
- Use type hints where possible
- Test before submitting PR

---

## 📝 License

This project is provided as-is for educational and development purposes.

---

## 👤 Author

**Sanwal Bilal**
- Version: 0.1
- Last Updated: 2024

---

## 🆘 Support & Questions

For issues or questions:

1. **Check Troubleshooting Section**: Most common issues are documented above
2. **Review API Logs**: Check console output for detailed error messages
3. **Verify Configuration**: Ensure `.env` file and API keys are correct
4. **Test Backend Directly**: Use cURL to test `/chat` endpoint independently

### Useful Commands

```bash
# Test backend is running
curl http://127.0.0.1:9999/docs

# View backend logs
# Check terminal where uvicorn is running

# Test environment variables
python -c "from dotenv import load_dotenv; from app.config.settings import settings; print(settings.GROQ_API_KEY[:10]+'...')"
```

---

## 🔄 Version History

| Version | Date | Changes |
|---------|------|---------|
| 0.1 | 2024 | Initial release with ReAct agent and web search |

---

**Happy coding! 🚀**

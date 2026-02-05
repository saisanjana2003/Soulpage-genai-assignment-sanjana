# 🤖 Conversational Knowledge Bot

A production-ready chatbot built with Python, LangChain, and Streamlit that combines conversational memory with external knowledge search capabilities.

## 🌟 Features

- **Conversation Memory**: Maintains context across conversation turns using LangChain's ConversationBufferMemory
- **External Knowledge Search**: Integrates Wikipedia and DuckDuckGo Search for factual information retrieval
- **Contextual Follow-ups**: Handles follow-up questions by understanding previous conversation context
- **Modern Chat UI**: Clean, intuitive Streamlit interface with full conversation history
- **Modular Architecture**: Separated concerns for memory, tools, agent, and UI logic

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────────────┐
│                     Streamlit UI                        │
│                      (main.py)                          │
└─────────────────┬───────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────┐
│                  Agent Manager                          │
│              (agent_manager.py)                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │   AgentExecutor + OpenAI Functions Agent        │   │
│  └─────────────────────────────────────────────────┘   │
└───────┬─────────────────────────────────────┬───────────┘
        │                                     │
        ▼                                     ▼
┌───────────────────┐              ┌──────────────────────┐
│  Memory Manager   │              │  Knowledge Tools     │
│(memory_manager.py)│              │(knowledge_tools.py)  │
│                   │              │                      │
│ • BufferMemory    │              │ • Wikipedia Search   │
│ • Chat History    │              │ • DuckDuckGo Search  │
└───────────────────┘              └──────────────────────┘
```

### How It Works

1. **Memory Layer** (`memory_manager.py`)
   - Uses `ConversationBufferMemory` to store all conversation messages
   - Maintains context across turns, enabling follow-up questions
   - Provides methods to retrieve and clear conversation history

2. **Knowledge Tools** (`knowledge_tools.py`)
   - **Wikipedia Tool**: Retrieves factual information from Wikipedia
   - **DuckDuckGo Search Tool**: Searches the web for current information
   - Both tools are free and require no API keys

3. **Agent Manager** (`agent_manager.py`)
   - Creates an OpenAI Functions Agent that can decide when to use tools
   - Combines memory and tools into an `AgentExecutor`
   - Handles the conversation flow and tool invocation logic
   - Manages error handling and response generation

4. **Streamlit UI** (`main.py`)
   - Provides a chat-style interface
   - Displays full conversation history
   - Manages session state for persistence
   - Includes sidebar with settings and clear conversation option

### Memory Explanation

The bot uses **ConversationBufferMemory** which:
- Stores the entire conversation history in memory
- Passes previous messages to the LLM on each turn
- Enables the bot to understand context and pronouns ("he", "it", "there")
- Allows for natural follow-up questions without re-explaining context

Example:
```
User: "Who is the CEO of OpenAI?"
Bot: [Uses Wikipedia] "Sam Altman is the CEO of OpenAI..."

User: "Where did he study?"
Bot: [Understands "he" = Sam Altman from context] "Sam Altman studied at Stanford University..."
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- OpenAI API key (for the LLM)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd <project-directory>
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```

   Get your API key from: https://platform.openai.com/api-keys

5. **Run the application**
   ```bash
   streamlit run main.py
   ```

6. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to that URL manually

## 💬 Sample Chat Logs

### Example 1: Factual Question with Follow-up

```
User: Who is the CEO of OpenAI?

Bot: [Searches Wikipedia for "OpenAI CEO"]
Sam Altman is the CEO of OpenAI. He's an American entrepreneur and investor
who returned to lead OpenAI after a brief period in November 2023.

User: Where did he study?

Bot: [Uses conversation context - knows "he" refers to Sam Altman]
Sam Altman studied computer science at Stanford University, though he
dropped out in 2005 to focus on his startup ventures.

User: What did he do before OpenAI?

Bot: [Maintains context throughout conversation]
Before joining OpenAI, Sam Altman was the president of Y Combinator from 2014
to 2019, where he helped launch over 1,000 startups including Airbnb, Dropbox,
and Reddit.
```

### Example 2: Complex Multi-turn Conversation

```
User: What is quantum computing?

Bot: [Searches Wikipedia for "quantum computing"]
Quantum computing is a type of computing that uses quantum mechanics principles
like superposition and entanglement. Unlike classical computers that use bits
(0 or 1), quantum computers use quantum bits or "qubits" that can exist in
multiple states simultaneously, potentially solving certain problems much
faster than classical computers.

User: What are some practical applications?

Bot: [Understands context - "applications" refers to quantum computing]
Practical applications of quantum computing include:
- Drug discovery and molecular simulation
- Cryptography and security
- Financial modeling and optimization
- Artificial intelligence and machine learning
- Weather forecasting and climate modeling
- Supply chain optimization

User: Which companies are working on this?

Bot: [Searches for current information about quantum computing companies]
Major companies working on quantum computing include IBM, Google, Microsoft,
Amazon (AWS), Intel, and specialized firms like IonQ, Rigetti, and D-Wave.
Google notably achieved "quantum supremacy" in 2019 with their Sycamore processor.
```

### Example 3: General Knowledge + Web Search

```
User: Who won the Nobel Prize in Physics in 2023?

Bot: [Searches web for recent information]
The 2023 Nobel Prize in Physics was awarded to Pierre Agostini, Ferenc Krausz,
and Anne L'Huillier for their experimental methods that generate attosecond
pulses of light for the study of electron dynamics in matter.

User: What are attosecond pulses?

Bot: [Maintains context and searches for explanation]
Attosecond pulses are extremely short bursts of light lasting just attoseconds
(10^-18 seconds). To put this in perspective, an attosecond is to a second what
a second is to the age of the universe. These pulses allow scientists to observe
and study the rapid movement of electrons in atoms and molecules.
```

## 🧪 Testing the Bot

Try these conversation flows to test all features:

1. **Memory Test**
   - Ask about a person: "Who is Elon Musk?"
   - Follow up: "What companies does he run?"
   - Follow up: "When did he buy Twitter?"

2. **Tool Selection Test**
   - Ask a historical question (triggers Wikipedia): "Who invented the telephone?"
   - Ask a current event (triggers Web Search): "What's the latest SpaceX launch?"

3. **Context Understanding Test**
   - "Tell me about Paris"
   - "What's the population?" (should understand "it" means Paris)
   - "What are the famous landmarks there?"

## 📁 Project Structure

```
conversational-knowledge-bot/
│
├── main.py                  # Streamlit UI entry point
├── agent_manager.py         # Agent and executor logic
├── memory_manager.py        # Conversation memory handling
├── knowledge_tools.py       # Wikipedia and search tools
│
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variable template
├── .env                    # Your API keys (gitignored)
│
└── README.md               # This file
```

## 🔧 Configuration Options

### Changing the LLM Model

In `agent_manager.py`, modify the `AgentManager` initialization:

```python
agent_manager = AgentManager(
    model_name="gpt-4",  # or "gpt-3.5-turbo", "gpt-4-turbo"
    temperature=0.7       # Lower = more focused, Higher = more creative
)
```

### Using Local LLMs (Advanced)

For a completely free solution, you can use Ollama with local models:

1. Install Ollama: https://ollama.ai
2. Pull a model: `ollama pull llama2`
3. Modify `agent_manager.py` to use `ChatOllama` instead of `ChatOpenAI`

```python
from langchain_community.llms import Ollama

self.llm = Ollama(model="llama2")
```

### Adjusting Memory Type

The bot uses `ConversationBufferMemory` which stores all messages. For long conversations, consider:

- `ConversationBufferWindowMemory`: Keep only last N messages
- `ConversationSummaryMemory`: Summarize old messages
- `ConversationSummaryBufferMemory`: Hybrid approach

## 🐛 Troubleshooting

### Error: "OpenAI API key not found"
- Ensure `.env` file exists in the project root
- Check that `OPENAI_API_KEY` is set correctly
- Restart the Streamlit app after adding the key

### Error: "Rate limit exceeded"
- You've hit OpenAI's rate limit
- Wait a few minutes or upgrade your OpenAI plan
- Consider using a local LLM (see configuration options)

### Tools not working
- Check your internet connection (Wikipedia and DuckDuckGo require internet)
- Some queries may fail if the search returns no results
- Try rephrasing your question

### Slow responses
- First query may be slow as models load
- Complex searches take longer
- Consider using GPT-3.5-turbo instead of GPT-4 for faster responses

## 🚀 Deployment Options

### Deploy to Streamlit Cloud (Free)

1. Push your code to GitHub
2. Sign up at https://streamlit.io/cloud
3. Connect your repository
4. Add `OPENAI_API_KEY` to Secrets in Streamlit Cloud settings
5. Deploy!

### Deploy with Docker

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "main.py", "--server.port=8501"]
```

## 📊 Technical Details

### Dependencies

- **streamlit**: Web UI framework
- **langchain**: LLM orchestration and chains
- **langchain-openai**: OpenAI integration
- **langchain-community**: Community tools (Wikipedia, DuckDuckGo)
- **wikipedia**: Wikipedia API wrapper
- **duckduckgo-search**: DuckDuckGo search wrapper
- **python-dotenv**: Environment variable management

### Memory Strategy

The bot uses ConversationBufferMemory which:
- Stores complete message history
- Efficient for short to medium conversations (< 50 messages)
- For production: Consider implementing conversation summarization for long sessions

### Tool Selection Logic

The agent automatically decides which tool to use based on:
- Tool descriptions provided in `knowledge_tools.py`
- User query content and intent
- Previous conversation context

## 🤝 Contributing

Feel free to:
- Add more knowledge sources (Google Search, ArXiv, etc.)
- Implement different memory strategies
- Enhance the UI with visualization
- Add authentication and user management
- Integrate with Supabase for conversation persistence

## 📝 License

MIT License - feel free to use this project for learning or production.

## 🎯 Future Enhancements

- [ ] Add conversation export functionality
- [ ] Implement user authentication
- [ ] Store conversation history in Supabase
- [ ] Add more specialized tools (calculator, code execution)
- [ ] Support for document upload and Q&A
- [ ] Multi-language support
- [ ] Voice input/output
- [ ] Conversation analytics dashboard

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review sample conversations
3. Open an issue on GitHub

---

Built with ❤️ using LangChain, Streamlit, and OpenAI
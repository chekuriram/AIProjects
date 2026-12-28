# AI Chat with Ollama and Qwen 3.5

An interactive chat application powered by the Qwen 3.5 model via Ollama.

## Features

- Interactive command-line chat interface
- Streaming responses for faster feedback
- Conversation history management
- Multiple model support (default: qwen2.5:32b)
- Clean and user-friendly UI

## Prerequisites

1. **Ollama** - Install from [https://ollama.ai](https://ollama.ai)
2. **Python 3.8+** - Python interpreter installed on your system

## Installation

### 1. Check Available Models

Your Ollama instance has these models:
- `qwen3.5:4b` (smaller, faster - default in GUI)
- `qwen3.8:27b` (larger, more capable - default in CLI)

If you want to use a different model, pull it first:
```bash
ollama pull qwen3.5:4b
ollama pull qwen3.8:27b
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Run the Application

```bash
python main.py
```

### Example Interaction

```
You: Hello, who are you?

AI: I am an AI assistant powered by Qwen 3.5 model via Ollama. How can I help you today?

You: Can you explain quantum computing?

AI: Quantum computing is a type of computation that harnesses the principles of quantum mechanics...
```

### Commands

- Type any message to chat with the AI
- Type `quit` or `exit` to close the application
- Press `Ctrl+C` to interrupt and exit

## Configuration

You can customize the model and server address in the `AIChat` class:

```python
ai_chat = AIChat(model="qwen2.5:32b", host="http://localhost:11434")
```

## Troubleshooting

### Ollama Not Running

Make sure Ollama is running:
```bash
# Windows
ollama serve

# Or check if it's already running
net start ollama
```

### Connection Errors

If you see connection errors, verify:
1. Ollama is running on `http://localhost:11434`
2. The model has been pulled (`ollama pull qwen2.5:32b`)
3. Firewall settings are not blocking local connections

## Architecture

```
┌─────────────────┐
│  Chat Interface │  ← User interaction layer
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   AI Chat Client│  ← Ollama API client
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Qwen 3.5     │  ← Ollama model (local)
└─────────────────┘
```

## License

This project is open source and available for educational purposes.

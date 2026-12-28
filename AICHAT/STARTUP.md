# Quick Start Guide - AI Chat with Ollama and Qwen 3.5

## Step-by-Step Setup

### 1. Start Ollama Server

**Option A: Using Ollama Desktop App (Recommended)**
- Open the Ollama app from your start menu
- It should automatically pull models on first run

**Option B: Manual Start**
```powershell
# Navigate to AIProjects folder
cd d:\AIProjects\AICHAT

# Start Ollama server
ollama serve
```

### 2. Pull Qwen 3.5 Model

```powershell
# Pull the recommended model (32B parameters)
ollama pull qwen3.5:4b

# Alternative models (choose one):
ollama pull qwen3.5:4b    # Smaller, faster
ollama pull qwen3.5:4b   # Medium size
```

### 3. Run the Application

**Command-Line Interface:**
```powershell
& 'd:\AIProjects\.venv\Scripts\python.exe' main.py
```

**Graphical User Interface:**
```powershell
& 'd:\AIProjects\.venv\Scripts\python.exe' gui.py
```

## What You'll Get

- ✅ **Qwen 3.5 Model** - State-of-the-art AI capabilities
- ✅ **Interactive Chat** - Natural language conversations
- ✅ **Multiple Models** - Choose from 7B, 14B, or 32B parameters
- ✅ **Streaming Support** - Real-time responses
- ✅ **GUI & CLI** - Both command-line and graphical interfaces

## Troubleshooting

### "Model not found" Error
```powershell
# Pull the model again
ollama pull qwen2.5:32b
```

### "Connection refused" Error
```powershell
# Make sure Ollama is running
ollama serve

# Check if it's listening
netstat -ano | findstr ollama
```

### Slow Responses
- The 32B model requires more RAM (minimum 8GB recommended)
- Consider using the 7B or 14B models for faster responses
- Ensure your system has adequate RAM available

## Next Steps

1. **Test the Chat**: Try asking questions about any topic
2. **Explore Capabilities**: Test math, coding, creative writing
3. **Customize**: Modify `main.py` to add your own prompts or features
4. **Deploy**: Share this setup with others who have Ollama installed

## System Requirements

- **RAM**: Minimum 8GB (16GB recommended for 32B model)
- **CPU**: Modern multi-core processor
- **Storage**: ~15GB for Qwen 3.5 model files
- **OS**: Windows 10/11

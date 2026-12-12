# Linux Hardware AI Assistant

## Overview

Linux Hardware AI Assistant is a local AI-powered assistant that answers hardware-related questions about a Linux system.

The assistant uses a local Large Language Model (LLM) through Ollama and collects system information using safe, predefined Linux commands.

Users can ask questions in natural language, such as:

- "How much RAM do I have?"
- "What processor do I have?"

The assistant identifies the required information, collects data from the system, and generates a human-readable response.

---

# Architecture

```
User
 |
 | Natural Language Question
 |
 v
Python AI Assistant
 |
 v
Local LLM
(Ollama + phi3:mini)
 |
 | Determines required information
 |
 v
Tool Layer
 |
 +----------------+
 |                |
 v                v
CPU Tool       RAM Tool
lscpu          free -h
 |                |
 v                v
Parser         Parser
 |
 v
Structured JSON Data
 |
 v
AI Response
 |
 v
User
```

---

# Features

## Local AI Model

- Uses Ollama with phi3:mini model
- Runs completely locally
- No external AI API dependency
- Provides better privacy for system information

---

## Hardware Information Tools

### CPU Information

Linux command used:

```bash
lscpu
```

Provides:

- Processor name
- CPU core information


### RAM Information

Linux command used:

```bash
free -h
```

Provides:

- Total memory
- Used memory
- Available memory

---

# Safety Design

The assistant does not execute arbitrary Linux commands.

Only predefined read-only commands are allowed.

Example:

```python
ALLOWED_COMMANDS = {
    "ram": [
        "free",
        "-h"
    ],

    "cpu": [
        "lscpu"
    ]
}
```

This prevents unsafe command execution and keeps the system secure.

---

# Privacy

The assistant uses a local AI model running through Ollama.

System information such as:

- CPU details
- RAM details

is collected locally and is not sent to external cloud APIs.

This keeps hardware information private.

---

# Project Structure

```
linux-ai-assistant/

│
├── assistant.py
│   Main AI assistant logic
│
├── ai_tools.py
│   AI-accessible hardware functions
│
├── tools.py
│   Safe command execution layer
│
├── parser.py
│   Converts Linux command output into structured data
│
├── llm.py
│   Ollama connection testing
│
├── main.py
│   FastAPI backend
│
├── requirements.txt
│
└── README.md
```

---

# Installation

## Create Virtual Environment

```bash
python3 -m venv venv
```

Activate virtual environment:

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

Install Ollama and download the local model:

```bash
ollama pull phi3:mini
```

Start Ollama server:

```bash
ollama serve
```

---

# Running the Assistant

Activate virtual environment:

```bash
source venv/bin/activate
```

Run:

```bash
python assistant.py
```

---

# Example Usage

## RAM Query

Input:

```
How much RAM do I have?
```

Output:

```
Your system has 3.6GiB of RAM.
Currently around 3.1GiB is available.
```

---

## CPU Query

Input:

```
What processor do I have?
```

Output:

```
Your system uses a 12th Gen Intel Core i5-12450H processor with 12 CPU cores.
```

---

# Technology Stack

- Python
- FastAPI
- Ollama
- phi3:mini LLM
- Linux command utilities
- JSON parsing

---

# How It Works

1. User asks a hardware-related question.
2. The assistant identifies the required information.
3. The corresponding tool is selected.
4. The tool executes a safe Linux command.
5. Command output is converted into structured data.
6. The local LLM generates a natural language response.

---

# Future Improvements

Possible improvements:

- Add more hardware monitoring tools
- Add web-based user interface
- Add voice interaction
- Add additional Linux diagnostic capabilities

---

# Author

Vishnu N B

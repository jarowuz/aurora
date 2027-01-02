# AURORA

A personal AI assistant built with Python.

## Project Status

Work in progress — v0.1

## Current Features

- Interactive command-line interface
- User profile
- Command history statistics
- Case-insensitive command processing

## Available Commands

| Command | Description |
|---------|-------------|
| /help | Show available commands |
| /profile | Display user information |
| /version | Show application version |
| /age | Calculate age in 10 years |
| /stats | Show command count |
| /exit | Exit the application |
| /time | Show current time and date |
| /newyear | Shows the time remaining until the New Year |
| /system | Shows system information |
## Planned Features

- Local LLM integration via Ollama
- Persistent memory
- System monitoring
- Voice interaction
- Web interface

## Getting Started

### Requirements

- Python 3.11
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/jarowuz/aurora.git
cd aurora
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Run

```bash
python main.py
```
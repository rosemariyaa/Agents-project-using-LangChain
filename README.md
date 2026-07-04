# Dynamic LangChain Agent

A LangChain agent that dynamically switches between GPT-4.1-mini and GPT-4.1 based on conversation length, with a Gradio chat interface.

![Chat Interface](Screenshot%202026-07-02%20202011.png)

## Features

- **Dynamic Model Selection** — Uses GPT-4.1-mini for short conversations (≤4 messages), automatically upgrades to GPT-4.1 for longer chats
- **Tool Integration** — Built-in search and weather tools via LangChain's `@tool` decorator
- **Middleware Architecture** — Extensible middleware pattern for model call customization
- **Gradio UI** — Clean, responsive chat interface

## Tech Stack

| Component | Library |
|-----------|---------|
| Agent Framework | LangChain 0.3+ |
| LLMs | OpenAI GPT-4.1 / GPT-4.1-mini |
| UI | Gradio |
| Tools | LangChain `@tool` decorator |

## Setup

### Prerequisites

- Python 3.10+
- OpenAI API key

### Installation

```bash
pip install -r requirements.txt
```

### Configuration

Set your OpenAI API key — either via environment variable (recommended):

```bash
set OPENAI_API_KEY=sk-proj-xxxxx
```

Or update the key directly in `app.py` (development only).

### Run

```bash
python app.py
```

Open the URL shown in the terminal (default: `http://127.0.0.1:7860`).

## How It Works

1. The agent starts with **GPT-4.1-mini** (fast, low-cost)
2. A middleware hook counts messages in the conversation state
3. After **4 messages**, the agent upgrades to **GPT-4.1** (more capable)
4. Tools (`search`, `get_weather`) are available throughout

```
Conversation:  [GPT-4.1-mini] ... [GPT-4.1-mini] ... [GPT-4.1-mini] ... [GPT-4.1-mini]
                                                                                      ↓
                                                                              [GPT-4.1] →
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | Your OpenAI API key |

## Deployment

See [deploy.md](deploy.md) for step-by-step Render deployment instructions.

## License

MIT

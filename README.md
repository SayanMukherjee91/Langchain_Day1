# Langchain_Day1

A first-day LangChain project that invokes OpenAI's `gpt-3.5-turbo` through two interchangeable front-ends — a **CLI REPL** and a **Streamlit web UI** — sharing a single backend function.

## Architecture

```
   ┌─────────────────┐         ┌──────────────────────┐
   │     app.py      │         │       main.py        │
   │ (Streamlit UI)  │ import  │  (backend + CLI)     │
   │                 ├────────>│                      │
   │  user types →   │  ask()  │  ask(prompt, ...) ───┼──> 🌐 OpenAI API
   │  click "Ask"    │         │   uses ChatOpenAI    │
   │  render reply   │<────────│   returns dict       │
   └─────────────────┘         └──────────────────────┘
```

- **`main.py`** — exposes `ask(user_prompt, system_prompt, temperature) -> dict` that wraps `langchain_openai.ChatOpenAI`. Also runnable as a CLI when executed directly.
- **`app.py`** — thin Streamlit UI that imports `ask` from `main` and renders the response.

## Prerequisites

- Python 3.10+
- An OpenAI API key

## Setup

### 1. Clone the repo

```powershell
git clone https://github.com/SayanMukherjee91/Langchain_Day1.git
cd Langchain_Day1
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-3.5-turbo
```

> `.env` is gitignored — never commit your API key.

## Run

### Option A — CLI (terminal REPL)

```powershell
python main.py
```

Type your question at the `>>>` prompt. Use `quit`, `exit`, or `q` to leave.

```
Loaded key: sk-proj-vY...oX4A
Model: gpt-3.5-turbo

Type your question (or 'quit' to exit):

>>> what is langchain?

--- Response ---
LangChain is a framework for building applications powered by large language models...

--- Metadata ---
Model used: gpt-3.5-turbo-0125
Tokens: 87
```

### Option B — Streamlit web UI

```powershell
streamlit run app.py
```

Opens at **http://localhost:8501** with:

- A text area for your question
- A sidebar with editable system prompt + temperature slider
- An **Ask** button that calls `main.ask()` and renders the response

## Project Structure

```
Langchain_Day1/
├── .env                # Secrets (gitignored)
├── .gitignore
├── README.md
├── requirements.txt    # Pinned dependencies
├── main.py             # Backend (ask) + CLI
└── app.py              # Streamlit UI
```

## Tech Stack

| Layer | Library |
|---|---|
| LLM framework | `langchain`, `langchain-openai` |
| OpenAI client | `openai` |
| Config | `python-dotenv` |
| Web UI | `streamlit` |

## Notes

- Both front-ends share **one backend function** (`main.ask`) — swap Streamlit for FastAPI, a Slack bot, or anything else without touching the LLM logic.
- The CLI loop is gated behind `if __name__ == "__main__":`, so importing `main` from `app.py` does not start the REPL.

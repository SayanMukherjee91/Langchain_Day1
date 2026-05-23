import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")


def ask(user_prompt: str, system_prompt: str = "You are a helpful assistant.", temperature: float = 0.7) -> dict:
    """Backend: send a prompt to OpenAI and return the response + metadata.

    Called by both the CLI (below) and the Streamlit UI (app.py).
    """
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY not found in .env")
    if not user_prompt or not user_prompt.strip():
        raise ValueError("user_prompt cannot be empty")

    llm = ChatOpenAI(
        model=OPENAI_MODEL,
        api_key=OPENAI_API_KEY,
        temperature=temperature,
    )
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt),
    ]
    response = llm.invoke(messages)

    return {
        "content": response.content,
        "model_used": response.response_metadata.get("model_name"),
        "tokens": response.response_metadata.get("token_usage"),
    }


def _run_cli():
    print(f"Loaded key: {OPENAI_API_KEY[:10]}...{OPENAI_API_KEY[-4:]}")
    print(f"Model: {OPENAI_MODEL}")
    print("\nType your question (or 'quit' to exit):")

    while True:
        user_prompt = input("\n>>> ").strip()
        if not user_prompt:
            continue
        if user_prompt.lower() in {"quit", "exit", "q"}:
            print("Goodbye!")
            break

        result = ask(user_prompt)
        print("\n--- Response ---")
        print(result["content"])
        print("\n--- Metadata ---")
        print(f"Model used: {result['model_used']}")
        total = (result["tokens"] or {}).get("total_tokens")
        print(f"Tokens: {total}")


if __name__ == "__main__":
    _run_cli()

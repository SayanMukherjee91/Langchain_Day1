import streamlit as st

from main import ask, OPENAI_MODEL, OPENAI_API_KEY

st.set_page_config(page_title="Ask OpenAI", page_icon="💬")
st.title("💬 Ask OpenAI")
st.caption(f"Model: `{OPENAI_MODEL}` (backend: main.ask)")

with st.sidebar:
    system_prompt = st.text_area(
        "System prompt",
        value="You are a helpful assistant.",
        height=120,
    )
    temperature = st.slider("Temperature", 0.0, 1.5, 0.7, 0.1)

user_prompt = st.text_area("Your question", height=150, placeholder="Type your prompt here...")
submit = st.button("Ask", type="primary")

if submit:
    if not OPENAI_API_KEY:
        st.error("OPENAI_API_KEY not found in .env")
    elif not user_prompt.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Calling backend (main.ask)..."):
            try:
                result = ask(
                    user_prompt=user_prompt,
                    system_prompt=system_prompt,
                    temperature=temperature,
                )
            except Exception as e:
                st.error(f"Backend error: {e}")
                st.stop()

        st.subheader("Response")
        st.write(result["content"])

        with st.expander("Metadata"):
            st.json({
                "model_used": result["model_used"],
                "tokens": result["tokens"],
            })

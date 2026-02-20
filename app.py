import streamlit as st
from llm import generate_reply, OllamaAPIError

def build_prompt(email, goal, name):
    prompt = f"""
You are a professional assistant. Write a reply to the following email.\n\nEmail:\n{email}\n\nGoal for reply:\n{goal}\n\nInstructions:\n- Return ONLY the final email text.\n- Do not include explanations.\n- Do not invent facts.\n- If critical info is missing, ask clarifying questions.\n- End with:\nBest regards,\n{name if name else ''}\n"""
    return prompt.strip()

def main():
    st.title("Email Reply Generator (Local Ollama)")
    st.write("Generate a professional reply to an email using a local LLM.")

    with st.sidebar:
        st.header("Ollama Settings")
        ollama_url = st.text_input("Ollama URL", value="http://127.0.0.1:11434")
        model = st.text_input("Model name", value="gemma3:4b")
        temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.01)
        max_tokens = st.slider("Max tokens", 32, 1024, 256, 1)

    email = st.text_area("Email you received", height=200)
    goal = st.text_area("What do you want to achieve?", height=100)
    name = st.text_input("Your name (optional)")

    if st.button("Generate"):
        if not email.strip() or not goal.strip():
            st.error("Please fill in both the email and your goal.")
            return
        prompt = build_prompt(email, goal, name)
        try:
            reply = generate_reply(ollama_url, model, prompt, temperature, max_tokens)
            st.text_area("Generated Reply", reply, height=200)
            st.download_button("Download Reply (.txt)", reply, file_name="reply.txt")
        except OllamaAPIError as e:
            st.error(str(e))
        except RuntimeError as e:
            st.error(str(e))

if __name__ == "__main__":
    main()

import streamlit as st
from prompts import build_prompt, TONE_PRESETS
from llm import generate_email

st.set_page_config(page_title="Email Reply Generator (V1.1)", layout="centered")

st.title("📧 Email Reply Generator (V1.1)")
st.caption("Streamlit + Ollama (local LLM). Generates an email reply based on tone templates.")

with st.sidebar:
    st.header("⚙️ Settings")
    ollama_url = st.text_input("Ollama URL", value="http://localhost:11434")
    model = st.text_input("Model", value="gemma3:4b")
    temperature = st.slider("Temperature", 0.0, 1.5, 0.6, 0.1)
    max_tokens = st.slider("Max tokens", 128, 2048, 700, 32)

st.subheader("Inputs")

col1, col2 = st.columns(2)
with col1:
    recipient_name = st.text_input("Recipient name", placeholder="e.g., John")
with col2:
    sender_name = st.text_input("Your name (signature)", placeholder="e.g., Simonas")

subject = st.text_input("Email subject", placeholder="e.g., Follow-up on our meeting")

context = st.text_area(
    "Context (what happened / what you need to reply to)",
    placeholder="Paste the email you received or describe the situation...",
    height=160,
)

goal = st.text_area(
    "Your goal (what the reply should achieve)",
    placeholder="e.g., Confirm meeting time, ask for missing details, propose next steps...",
    height=120,
)

tone = st.selectbox(
    "Tone",
    options=list(TONE_PRESETS.keys()),
    index=0,
    help="Tone changes the style instructions given to the model.",
)

extra_constraints = st.text_area(
    "Optional constraints (bullets, details to include/avoid)",
    placeholder="- Keep it under 120 words\n- Mention pricing\n- Avoid apologies\n- Ask for 2 time slots",
    height=100,
)

st.divider()

generate = st.button("✨ Generate email", type="primary", use_container_width=True)

if generate:
    if not subject.strip():
        st.error("Please provide a subject.")
        st.stop()
    if not context.strip():
        st.error("Please provide context (the email content or situation).")
        st.stop()
    if not goal.strip():
        st.error("Please provide your goal (what the reply should do).")
        st.stop()

    prompt = build_prompt(
        recipient_name=recipient_name.strip(),
        sender_name=sender_name.strip(),
        subject=subject.strip(),
        context=context.strip(),
        goal=goal.strip(),
        tone=tone,
        extra_constraints=extra_constraints.strip(),
    )

    with st.spinner("Generating..."):
        try:
            result = generate_email(
                ollama_url=ollama_url.strip(),
                model=model.strip(),
                prompt=prompt,
                temperature=float(temperature),
                max_tokens=int(max_tokens),
            )
        except Exception as e:
            st.error(f"Generation failed: {e}")
            st.stop()

    st.subheader("Generated email")
    st.code(result, language="text")

    st.download_button(
        "⬇️ Download as .txt",
        data=result.encode("utf-8"),
        file_name="email_reply.txt",
        mime="text/plain",
        use_container_width=True,
    )
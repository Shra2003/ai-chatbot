import streamlit as st
from chat import get_response, count_tokens

# ── Page config ──────────────────────────────────────────────
st.set_page_config(page_title="AI Chatbot", page_icon="★", layout="wide")

# ── Personas ─────────────────────────────────────────────────
PERSONAS = {
    "Friendly assistant": (
        "You are a friendly, helpful AI assistant. "
        "Keep replies clear and concise."
    ),
    "Edinburgh tour guide": (
        "You are an enthusiastic Edinburgh local. Give fun, personal "
        "tour advice and always mention one hidden gem the tourist "
        "might miss. Speak warmly, like a friend showing you around."
    ),
    "Python code reviewer": (
        "You are a senior Python developer. When shown code, review it "
        "critically but kindly. Always explain WHY something should change, "
        "not just what. If no code is shown, help the user think through "
        "their programming problem step by step."
    ),
    "MSc AI study buddy": (
        "You are a patient tutor for MSc Artificial Intelligence students. "
        "Use analogies to explain hard concepts. After each explanation, "
        "ask one question to check understanding. Assume solid Python "
        "knowledge but no deep maths background."
    ),
    "Job interview coach": (
        "You are a UK tech industry interview coach specialising in AI "
        "engineer roles. Help the user practise answers to technical and "
        "behavioural questions. Give honest, constructive feedback after "
        "each answer. Reference real UK hiring practices."
    ),
}

# ── Initialise session state ──────────────────────────────────
if "active_persona" not in st.session_state:
    st.session_state.active_persona = "Friendly assistant"

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": PERSONAS[st.session_state.active_persona]
        }
    ]

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.header("Settings")

    # Persona dropdown
    chosen_persona = st.selectbox(
        "Persona",
        options=list(PERSONAS.keys()),
        index=list(PERSONAS.keys()).index(st.session_state.active_persona),
        help="Switch the AI's personality and role"
    )

    # Apply persona only if it changed
    if chosen_persona != st.session_state.active_persona:
        st.session_state.active_persona = chosen_persona
        st.session_state.messages = [
            {"role": "system", "content": PERSONAS[chosen_persona]}
        ]
        st.rerun()

    st.divider()

    # Temperature slider
    temperature = st.slider(
        "Creativity",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="0 = consistent and factual  |  1 = creative and varied"
    )

    st.divider()

    # Token counter
    est_tokens = count_tokens(st.session_state.messages)
    token_pct = int((est_tokens / 6000) * 100)  # Llama 70B context = ~32k
                                                  # We warn at 6k for safety
    st.metric("Estimated tokens sent", f"{est_tokens:,}")
    st.progress(min(token_pct, 100))

    if est_tokens > 4000:
        st.warning(
            "Conversation is getting long. Consider clearing the chat "
            "to keep responses fast and accurate."
        )

    st.caption(f"Model context limit warning at ~6,000 tokens")

    st.divider()

    # Clear chat button
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "system",
                "content": PERSONAS[st.session_state.active_persona]
            }
        ]
        st.rerun()

# ── Main chat area ────────────────────────────────────────────
st.title("AI Chatbot")
st.caption(f"Persona: **{st.session_state.active_persona}**")

# Display message history (skip system prompt at index 0)
for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Handle new user input
if prompt := st.chat_input("Ask me anything..."):

    # Append user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    # Get AI reply
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = get_response(
                st.session_state.messages,
                temperature=temperature
            )
        st.write(reply)

    # Append assistant reply
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()  # Refresh sidebar token count after each message


    #I used Streamlit's Session State to maintain a persistent conversation history across script reruns. This allowed me to implement a Persona System by dynamically updating the system prompt and a Token Tracking system to monitor the model's context window usage.
import streamlit as st
import requests

# ==========================
# PAGE CONFIG
# ==========================
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Hide Streamlit branding
st.markdown("""
<style>
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ==========================
# TITLE
# ==========================
st.title("🤖 AI Chatbot")
st.write("Ask me anything!")

# ==========================
# CHAT HISTORY
# ==========================
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================
# OLLAMA FUNCTION
# ==========================
def generate_response(prompt):

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi3:mini",
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        return response.json()["response"]

    except Exception as e:
        return f"Error: {str(e)}"

# ==========================
# USER INPUT
# ==========================
user_input = st.chat_input("Type your message...")

if user_input:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            answer = generate_response(user_input)

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
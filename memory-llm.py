
import streamlit as st
from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Initialize Gemini client
client = genai.Client()

# Streamlit page configuration
st.set_page_config(
    page_title="Memory AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Memory-Based AI Chatbot")
st.caption("Chat with an AI that remembers your conversation.")

# Initialize conversation memory
if "memory" not in st.session_state:
    st.session_state.memory = []

# Function to generate response
def chatbot(user_input):

    try:
        # Store user message
        st.session_state.memory.append({
            "role": "user",
            "content": user_input
        })

        # Prepare conversation history
        conversation = ""

        for message in st.session_state.memory:
            conversation += (
                f"{message['role']}: {message['content']}\n"
            )

        prompt = f"""
        You are a helpful AI assistant.

        Answer based on the conversation history.
        Remember information shared by the user.

        Conversation History:
        {conversation}

        Assistant:
        """

        # Send prompt to Gemini
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text

        # Store AI response
        st.session_state.memory.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except Exception as e:
        # Remove the failed user message from memory
        if (
            st.session_state.memory
            and st.session_state.memory[-1]["role"] == "user"
        ):
            st.session_state.memory.pop()

        return f"Error: {e}"


# Clear conversation button
if st.button("🗑️ Clear Chat"):
    st.session_state.memory = []
    st.rerun()


# Display previous messages
for message in st.session_state.memory:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            answer = chatbot(user_input)

        st.markdown(answer)


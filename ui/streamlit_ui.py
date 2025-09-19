import streamlit as st
from services.adk_service import initialize_adk, run_adk_sync
from config.settings import MESSAGE_HISTORY_KEY, get_api_key
from manager.sub_agents.cement_profile_controller.mixer_dcs import controller

def run_streamlit_app():
    """
    Sets up and runs the Streamlit web application for the ADK chat assistant.
    """
    st.set_page_config(page_title="ADK Greeting & Chat Agent", layout="wide")
    st.title("👋 Greeting & Chat Assistant (Powered by ADK & Gemini)")
    st.markdown("This application uses the Google Agent Development Kit (ADK) to provide a chat interface.")
    st.divider()

    api_key = get_api_key()
    if not api_key:
        st.error("⚠️ Action Required: Google API Key Not Found or Invalid! Please set GOOGLE_API_KEY in your .env file. ⚠️")
        st.stop()

    # Initialize ADK runner and session ID (cached)
    adk_runner, current_session_id = initialize_adk()
    st.divider()

    # ---- Chat Section ----
    st.subheader("Chat with the Assistant")

    if MESSAGE_HISTORY_KEY not in st.session_state:
        st.session_state[MESSAGE_HISTORY_KEY] = []

    # Display history
    for message in st.session_state[MESSAGE_HISTORY_KEY]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Handle new input
    if prompt := st.chat_input("Enter your message here..."):
        st.session_state[MESSAGE_HISTORY_KEY].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            with st.spinner("Assistant is thinking..."):
                agent_response = run_adk_sync(adk_runner, current_session_id, prompt)
                message_placeholder.markdown(agent_response)

        st.session_state[MESSAGE_HISTORY_KEY].append({"role": "assistant", "content": agent_response})

    # ---- Machine Knobs Section ----
    st.divider()
    st.subheader("⚙️ Current Machine Settings")

    # Display all inputs in a nice two-column layout
    cols = st.columns(2)
    for idx, (name, value) in enumerate(controller.inputs.items()):
        with cols[idx % 2]:
            if isinstance(value, (int, float)):
                st.metric(label=name, value=value)
            else:
                st.write(f"**{name}:** {value}")

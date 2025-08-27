import streamlit as st
from src.langgarph_agentic_ai.ui.streamlit_ui.load_ui import LoadStreamlitUI


def load_langgraph_agenticai_app():
    """
    Loads and run the LanGraph AgenticAI application with streamlitUI.
    This function initializes the UI, handles user input, configures the LLM model,
    sets up the graph based  on the selected use case
    """

    #Load UI
    ui = LoadStreamlitUI()
    user_input = ui.load_streamlit_ui()

    if not user_input:
        st.error("Error: Failed to load user input from the UI.")
        return 
    user_message = st.chat_input("enter your message: ")
    
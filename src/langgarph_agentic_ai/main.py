from ast import mod
import streamlit as st
from src.langgarph_agentic_ai.ui.streamlit_ui.load_ui import LoadStreamlitUI
from src.langgarph_agentic_ai.llms.groqllm import GroqLLM
from src.langgarph_agentic_ai.graph.graph_builder import GraphBuilder
from src.langgarph_agentic_ai.ui.streamlit_ui.display_result import DisplayResultStreamlit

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
    

    if user_message:
        try:
            # Configure the LLM's
            obj_llm_config = GroqLLM(user_controls_input=user_input)
            model = obj_llm_config.get_llm_model()

            if not model:
                st.error("Error: Model not Found")
                return
            
            usecase = user_input.get("selected_usecase")

            if not usecase:
                st.error("Error: No ise case selected")
                return


            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResultStreamlit(usecase, graph, user_message).display_result_on_ui()
            except Exception as e:
                st.error(f"Error: Graph setup Failed - {e}")
                return



        except Exception as e:
            st.error(f"Error: No user Message {e}")
            return
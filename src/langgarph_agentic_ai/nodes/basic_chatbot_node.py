from src.langgarph_agentic_ai.state.state import State


class BasicChatbotNode:
    """
    Basic Chatbot logic implementation
    """

    def __init__(self, model):
        self.llm = model

    
    def process(self, state:State) -> dict:
        """
        Processes the input state of the state used in graph
        """
        return {"messages" : self.llm.invoke(state['messages'])}
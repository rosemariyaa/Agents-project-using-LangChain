import os
import gradio as gr

from langchain.agents import create_agent
from langchain.agents.middleware import (
    wrap_model_call,
    ModelRequest,
    ModelResponse,
)
from langchain_openai import ChatOpenAI
from langchain.tools import tool

# -----------------------------
# Enter your OpenAI API Key
# -----------------------------
os.environ["OPENAI_API_KEY"] = " YOUR_OPENAI_API_KEY"
# -----------------------------
# Tools
# -----------------------------
@tool
def search(query: str) -> str:
    """Search Tool"""
    return f"Search Result: {query}"

@tool
def get_weather(city: str) -> str:
    """Weather Tool"""
    return f"The weather in {city} is Sunny."

# -----------------------------
# Models
# -----------------------------
basic_model = ChatOpenAI(model="gpt-4.1-mini")

advanced_model = ChatOpenAI(model="gpt-4.1")

# -----------------------------
# Dynamic Model Selection
# -----------------------------
@wrap_model_call
def dynamic_model_selection(
    request: ModelRequest,
    handler
) -> ModelResponse:

    message_count = len(request.state["messages"])

    if message_count > 4:
        print("Using Advanced Model")
        model = advanced_model
    else:
        print("Using Basic Model")
        model = basic_model

    return handler(request.override(model=model))

# -----------------------------
# Create Agent
# -----------------------------
agent = create_agent(
    model=basic_model,
    tools=[search, get_weather],
    middleware=[dynamic_model_selection],
)

# -----------------------------
# Chat Function
# -----------------------------
history = []

def chatbot(message, chat_history):

    global history

    history.append(
        {
            "role": "user",
            "content": message
        }
    )

    result = agent.invoke(
        {
            "messages": history
        }
    )

    reply = result["messages"][-1].content

    history.append(
        {
            "role": "assistant",
            "content": reply
        }
    )

    return reply

# -----------------------------
# Gradio UI
# -----------------------------
demo = gr.ChatInterface(
    fn=chatbot,
    title="Dynamic LangChain Agent",
    description="Uses GPT-4.1-mini for short chats and automatically switches to GPT-4.1 after more than 4 messages."
)

demo.launch(debug=True)
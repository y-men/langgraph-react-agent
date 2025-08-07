from dotenv import load_dotenv
from react import llm, tools

from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode
from langsmith import traceable


load_dotenv()

SYSTEM_PROMPT = """
You are a helpful assistant, that can use tools to answer questions
"""


@traceable(name="agent_reasoning")
def run_agent_reasoning(state: dict) -> dict:
    """Agent reasoning step with LangSmith tracing."""
    response = llm.invoke([{"role": "system", "content": SYSTEM_PROMPT}, *state["messages"]])
    return {"messages": state["messages"] + [response]}


tool_node = ToolNode(tools)


# if __name__ == "__main__":
#  # Add some trivial testing code :
#  run_agent_reasoning(MessagesState([]))

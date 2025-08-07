from dotenv import load_dotenv

load_dotenv()

from langchain_core.messages import HumanMessage
from langgraph.graph import END, MessagesState, StateGraph
from langsmith import traceable

from nodes import run_agent_reasoning, tool_node

AGENT_REASON = "agent_reason"
ACT = "act"
LAST = -1


def should_continue(state: dict) -> str:
    if not state["messages"][LAST].tool_calls:
        return END
    return ACT


flow = StateGraph(MessagesState)

flow.add_node(AGENT_REASON, run_agent_reasoning)
flow.set_entry_point(AGENT_REASON)
flow.add_node(ACT, tool_node)


flow.add_conditional_edges(
    AGENT_REASON,
    should_continue,
    {
        END: END,
        ACT: ACT,
    },
)

flow.add_edge(ACT, AGENT_REASON)

app = flow.compile()
app.get_graph().draw_mermaid_png(output_file_path="graph.png")
@traceable(name="langgraph_react_agent")
def run_agent(query: str):
    """Run the LangGraph ReAct agent with LangSmith tracing."""
    print(f"Processing query: {query}")
    
    result = app.invoke({
        "messages": [HumanMessage(content=query)]
    })
    
    response = result["messages"][LAST].content
    print(f"Agent response: {response}")
    return response

if __name__ == "__main__":
    print("Hello ReAct with LangGraph")
    res = run_agent(
        "What is the weather in Tokyo? List it and then Triple it "
    )
    print(res)
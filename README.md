# LangGraph ReAct Agent

A ReAct (Reasoning and Acting) agent built with LangGraph that can use tools to answer questions.

## Features

- Weather search using Tavily
- Custom mathematical operations (triple function)
- LangSmith integration for monitoring and debugging

## Setup

1. Install dependencies:
```bash
poetry install
```

2. Set up environment variables in `.env`:
```
OPENAI_API_KEY=your_openai_key
TAVILY_API_KEY=your_tavily_key
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=langgraph-react-agent
```

## Usage

```bash
python main.py
```

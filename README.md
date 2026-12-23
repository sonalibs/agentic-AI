# Food Delivery Support Agent (Agentic AI)

A customer support chat agent for a food delivery app, built in plain Python on Google Gemini with tool calling.

## What it does
- Answers order questions by calling a `get_order_status` tool
- Cancels orders with a `cancel_order` tool
- Always asks the customer to confirm before cancelling, so the agent can't take a risky action on its own

## How it works
The model decides when it needs a tool, the Python code runs that tool, and the result goes back to the model so it can answer the customer. `tools.py` holds the tools and `agent.py` runs the chat loop. `step1.py` to `step5.py` show how the agent was built up one step at a time.

## Run it
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY="your-key-here"
python agent.py
```

## Hugging Face Agents Course: weather and time agent

Notebook: `hf-agents-course/huggingface.ipynb` (Google Colab)

- Built with smolagents: a CodeAgent that writes and runs Python to decide which tool to call.
- Two custom tools made with `@tool`: `get_weather(location)` and `get_time(location)`.
- Uses Gemini through smolagents' OpenAIModel; the API key is read from Colab secrets, not stored in the notebook.
- Made while completing Unit 1 of the Hugging Face Agents Course.

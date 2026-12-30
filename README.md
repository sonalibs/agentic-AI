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

## Food delivery agent with smolagents

Notebook: `food_agent.ipynb` (Google Colab)

- The same food delivery agent rebuilt with smolagents' CodeAgent, on Gemini through OpenAIModel.
- Tools: `get_order_status(order_id)` and `cancel_order(order_id)`, made with `@tool`.
- Guardrail: `cancel_order` asks the user to confirm, only cancels orders still being prepared, and remembers a "no" so the agent can't retry.
- Tested: cancel on yes, no cancel on no, refusal for delivered or unknown orders.
- The API key is read from Colab secrets, not stored in the notebook.

## Refund policy RAG bot

Notebook: `refund_rag.ipynb` (Google Colab)

- Tested 5 prompt injection cases (override, fake authority, off-topic, fake policy, forced answer). The check looks only at how each reply starts.

## Guest retrieval agent

Notebook: `hf-agents-course/guest_agent.ipynb`

- A smolagents CodeAgent that looks up gala guests with a BM25 keyword search tool.
- Tested: two guests found, and an unknown name answered as not found (one run each).

## Hugging Face Agents Course final challenge

Notebook: `hf-agents-course/final_challenge.ipynb`

- An agent on Gemini that answers GAIA-based questions using web search and a Wikipedia tool.
- The agent was guessing because the built-in Wikipedia tool dropped tables, so I wrote `read_wikipedia` to keep them.
- Scored 35% (7 of 20). I submitted 7 answers and all 7 were correct.
- Limits: it cannot handle the video, image or file questions yet.

- Answers refund questions using a small practice policy.
- Uses Gemini embeddings and cosine similarity to find the 3 closest rules.
- Gemini answers using only those rules, covers two-part questions, and has a fallback for what they don't cover.
- Tested 4 cases: late, not late, the 30-minute boundary and an unrelated question.
- A failed test exposed a missing policy rule, which I added.

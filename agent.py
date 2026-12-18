from google import genai
from google.genai import types
from tools import get_order_status, cancel_order  # NEW: import both tools

client = genai.Client()

order_tool = types.FunctionDeclaration(
    name="get_order_status",
    description="Get the current delivery status of a food order using its order ID.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "order_id": {"type": "STRING", "description": "The order ID, for example 1023"}
        },
        "required": ["order_id"],
    },
)

# NEW: menu card for the second tool
cancel_tool = types.FunctionDeclaration(
    name="cancel_order",
    description="Cancel a food order using its order ID. Only orders still being prepared can be cancelled.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "order_id": {"type": "STRING", "description": "The order ID to cancel, for example 1024"}
        },
        "required": ["order_id"],
    },
)

# NEW: links each tool name to the real Python function
TOOLS = {
    "get_order_status": get_order_status,
    "cancel_order": cancel_order,
}

config = types.GenerateContentConfig(
    system_instruction=(
        "You are a support assistant for a food delivery app. "
        "You can check order status and cancel orders using your tools. "
        "Never make up information about menus, food items, prices or restaurants. "
        "If asked about anything you cannot check, politely say you don't have that information. "
        "Before cancelling any order, always ask the customer to confirm. "  # NEW
        "Only call cancel_order after the customer clearly says yes."  # NEW
    ),
    tools=[types.Tool(function_declarations=[order_tool, cancel_tool])],  # NEW: both tools
)

history = []
MAX_STEPS = 5

while True:  # NEW: chat loop, keeps the conversation going
    user_text = input("You: ")
    if user_text.lower() == "quit":
        break
    history.append(types.Content(role="user", parts=[types.Part(text=user_text)]))

    for step in range(MAX_STEPS):
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=history,
            config=config,
        )
        history.append(response.candidates[0].content)

        if not response.function_calls:
            print("Agent:", response.text)
            break

        tool_results = []
        for call in response.function_calls:
            print(f"  [tool] {call.name} {call.args}")
            tool_function = TOOLS[call.name]  # NEW: pick the right function
            result = tool_function(call.args["order_id"])
            tool_results.append(
                types.Part.from_function_response(name=call.name, response={"result": result})
            )

        history.append(types.Content(role="user", parts=tool_results))

    else:
        print("Agent: Sorry, I couldn't finish that. Please try again.")
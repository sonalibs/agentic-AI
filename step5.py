#Run the tool and send the result back 🔁

from google import genai
from google.genai import types
from tools import get_order_status

client= genai.Client()

order_tool=types.FunctionDeclaration(
    name="get_order_status",
    description="Get the current delivery status of a food order using its order ID",
    parameters={
        "type": "OBJECT",
        "properties": {
            "order_id":{
                "type": "STRING",
                "description": "The order ID, for example 1023",
            }
        },
        "required": ["order_id"],
    },
)

config=types.GenerateContentConfig(
    tools=[types.Tool(function_declarations=[order_tool])]
)

history=[
    types.Content(role="user", parts=[types.Part(text="where is my order 1023?")])
]

response= client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=history,
    config=config,
)

call= response.function_calls[0]
print("Gemini asks for:", call.name, call.args)

history.append(response.candidates[0].content)

result= get_order_status(call.args["order_id"])
print("Tool result:", result)

history.append(
    types.Content(
        role= "user",
        parts= [types.Part.from_function_response(name=call.name, response={"result": result})]
    )
)

final= client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=history,
    config=config,
)
print("Final answer:", final.text)
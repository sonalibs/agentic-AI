#Gemini decides to use your tool ⭐

from google import genai
from google.genai import types

client= genai.Client()

order_tool= types.FunctionDeclaration(
    name= "get_order_status",
    description= "get the current delivery status of a food order using order ID",
    parameters= {
        "type": "OBJECT",
        "properties": {
            "order_id": {
                "type": "STRING",
                "description": "The order ID, for example  1023"
            }
        },
        "required": ["order_id"],
    },
)

config= types.GenerateContentConfig(
    tools=[types.Tool(function_declarations=[order_tool])]
)

response= client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hi What food do you deliver?",
    config=config,
)

if response.function_calls:
    call = response.function_calls[0]
    print("Gemini wantes to call:", call.name)
    print("With arguements:", call.args)

else:
    print("Gemini answered directly:", response.text)
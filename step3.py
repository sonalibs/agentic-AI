#Add memory with a message list

from google import genai
from google.genai import types

client= genai.Client()

history= []

history.append(types.Content(role="user", parts=[types.Part(text="Hi My name is Sonali")]))

first= client.models.generate_content(
      model="gemini-3.5-flash-lite",
      contents= history
)
print("Reply 1:", first.text)

history.append(first.candidates[0].content)

history.append(types.Content(role="user", parts=[types.Part(text="What is my name?")]))

second= client.models.generate_content(
     model="gemini-3.5-flash-lite",
     contents= history
)
print("Reply 2:", second.text)

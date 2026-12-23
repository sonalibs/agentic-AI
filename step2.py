#Show the memory problem

from google import genai

client= genai.Client()

first= client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hi My name is Sonali"
)
print("Reply 1:", first.text)


second= client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents= "What is my name?"
)

print("Reply 2:", second.text)
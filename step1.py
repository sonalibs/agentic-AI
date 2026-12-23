#Your first LLM call

from google import genai

client= genai.Client()

response= client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents= "In one sentence, Explain a VAS service in telecom in one line"
)

print(response.text)

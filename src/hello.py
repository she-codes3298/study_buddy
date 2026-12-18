from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

response = client.messages.create(
    model= "claude-sonnet-5-5",
    max_tokens=500,
    system="You are a friendly study assistat who explains things simply.",
    messages=[
        {"role":"user","content":"Explain what an API  is in 2 sentences. "}
    ]
)

print(response.content[0].text)
print(resonse.usage)
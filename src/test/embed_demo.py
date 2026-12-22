from llm import client

response = client.embeddings.create(
    model="nomic-embed-text",
    input= ["A list in Python stores items in order. "]

)

vector = response.data[0].embedding

print("Length:", len(vector))
print("First 5 numbers:" , vector[:5])

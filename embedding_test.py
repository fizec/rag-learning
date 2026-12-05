import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key = api_key)
responce  = client.embeddings.create(
    model="text-embedding-3-small",
    input="Kafka guarantees ordering within a partition."
)
vector = responce.data[0].embedding
print(type(vector))
print(len(vector))
print(vector[:10])
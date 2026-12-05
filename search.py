import os

from dotenv import load_dotenv
from openai import OpenAI
from qdrant_client import QdrantClient

load_dotenv()

openai_client = OpenAI(
    api_key=os.environ["OPENAI_API_KEY"]
)

qdrant = QdrantClient(
    url=os.environ["QDRANT_URL"]
)

question = "How does Kafka maintain message order?"

response = openai_client.embeddings.create(
    model=os.environ["EMBEDDING_MODEL"],
    input=question
)

query_vector = response.data[0].embedding

results = qdrant.query_points(
    collection_name="documents",
    query=query_vector,
    limit=3,
    with_payload=True
)

for point in results.points:
    print("ID:", point.id)
    print("Score:", point.score)
    print("Text:", point.payload.get("text"))
    print("---")
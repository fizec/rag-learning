import os

from dotenv import load_dotenv
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct

load_dotenv()

openai_client = OpenAI(
    api_key=os.environ["OPENAI_API_KEY"]
)

qdrant = QdrantClient(
    url=os.environ["QDRANT_URL"]
)

model = os.environ["EMBEDDING_MODEL"]

documents = [
    "Kafka guarantees ordering within a partition.",
    "PostgreSQL supports transactions with ACID properties.",
    "Docker containers share the host operating system kernel."
]

response = openai_client.embeddings.create(
    model=model,
    input=documents
)

points = []

for index, item in enumerate(response.data):
    point = PointStruct(
        id=index + 1,
        vector=item.embedding,
        payload={
            "text": documents[item.index]
        }
    )

    points.append(point)

qdrant.upsert(
    collection_name="documents",
    points=points,
    wait=True
)

print(f"Indexed {len(points)} documents")
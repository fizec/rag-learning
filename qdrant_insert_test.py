import os

from dotenv import load_dotenv
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

load_dotenv()

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

qdrant_client = QdrantClient(url=os.getenv("QDRANT_URL"))

text = "Kafka guarantees ordering within a partition."

response = openai_client.embeddings.create(
    model=str(os.getenv("EMBEDDING_MODEL")),
    input=text
)

vector = response.data[0].embedding

qdrant_client.create_collection(
    collection_name="documents",
    vectors_config=VectorParams(
        size=int(os.getenv("EMBEDDING_VECTOR_SIZE")),
        distance=Distance.COSINE
    )
)

point = PointStruct(
    id=1,
    vector=vector,
    payload={
        "text" : text
    }
)

qdrant_client.upsert(
    collection_name="documents",
    points=[point]
)


import os

from dotenv import load_dotenv

load_dotenv()

# OpenAI
OPENAI_API_KEY: str = os.environ["OPENAI_API_KEY"]
EMBEDDING_MODEL: str = os.environ["EMBEDDING_MODEL"]
EMBEDDING_VECTOR_SIZE: int = int(os.environ["EMBEDDING_VECTOR_SIZE"])

# Qdrant
QDRANT_URL: str = os.environ["QDRANT_URL"]
QDRANT_COLLECTION: str = os.getenv("QDRANT_COLLECTION", "documents")
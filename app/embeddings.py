from openai import OpenAI

from app.config import OPENAI_API_KEY, EMBEDDING_MODEL, EMBEDDING_VECTOR_SIZE

client = OpenAI(api_key=OPENAI_API_KEY)


def embed_text(text: str) -> list[float]:
    if not text:
        return []

    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response.data[0].embedding


def embed_texts(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts
    )

    vectors = []

    for item in response.data:
        if len(item.embedding) != EMBEDDING_VECTOR_SIZE:
            raise ValueError("Invalid EMBEDDING SIZE", f"cuurent vector size {len(item.embedding)}")

        vectors.append(item.embedding)

    return vectors
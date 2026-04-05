"""Qdrant implementation of SemanticMemoryRepository."""

from __future__ import annotations

from uuid import uuid4

from qdrant_client import AsyncQdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from chatbot.domain.entities import SemanticMemory
from chatbot.domain.ports import SemanticMemoryRepository

COLLECTION = "semantic_memory"
VECTOR_SIZE = 1536  # text-embedding-3-small default


class QdrantSemanticMemoryRepository(SemanticMemoryRepository):
    def __init__(self, client: AsyncQdrantClient) -> None:
        self._client = client

    async def ensure_collection(self) -> None:
        collections = await self._client.get_collections()
        names = [c.name for c in collections.collections]
        if COLLECTION not in names:
            await self._client.create_collection(
                collection_name=COLLECTION,
                vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE),
            )

    async def search(self, query: str, top_k: int = 5) -> list[SemanticMemory]:
        # In production, embed `query` via OpenAI Embeddings before searching.
        # For now, this is a scaffold — the embedding step is left as a TODO.
        query_vector = [0.0] * VECTOR_SIZE  # placeholder

        hits = await self._client.search(
            collection_name=COLLECTION,
            query_vector=query_vector,
            limit=top_k,
        )
        return [
            SemanticMemory(
                id=hit.id,
                content=hit.payload.get("content", ""),
                metadata=hit.payload.get("metadata", {}),
                score=hit.score,
            )
            for hit in hits
        ]

    async def store(self, content: str, metadata: dict[str, str] | None = None) -> None:
        # In production, embed `content` before storing.
        embedding = [0.0] * VECTOR_SIZE  # placeholder
        point_id = str(uuid4())

        await self._client.upsert(
            collection_name=COLLECTION,
            points=[
                PointStruct(
                    id=point_id,
                    vector=embedding,
                    payload={"content": content, "metadata": metadata or {}},
                ),
            ],
        )

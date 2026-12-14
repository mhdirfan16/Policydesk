"""Ports: small Protocol interfaces that business logic depends on (DIP & ISP)."""

from typing import Protocol

from app.domain import Completion


class ChatModel(Protocol):
    """Text generation port; adapters live in app/providers.py."""

    name: str

    def complete(self, system: str, user: str) -> Completion: ...


class Embedder(Protocol):
    """Embedding port; adapters live in app/embeddings.py."""

    name: str
    min_similarity: float

    def embed(self, texts: list[str], kind: str) -> list[list[float]]:
        """Encode texts into vectors; kind is 'query' or 'document'."""
        ...

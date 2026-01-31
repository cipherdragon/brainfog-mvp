"""Granite Embedding Model Integration using Ollama"""

from __future__ import annotations

import numpy as np
import os
import sys
import requests
from contextlib import contextmanager
from langchain_core.embeddings import Embeddings
from typing import List, Optional


@contextmanager
def suppress_stdout_stderr():
    """A context manager that redirects stdout and stderr to devnull"""
    with open(os.devnull, 'w') as fnull:
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = fnull
        sys.stderr = fnull
        try:
            yield
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr


class GraniteEmbeddings(Embeddings):
    """Granite embedding model integration using Ollama."""

    model_name: str = "granite-embedding:30m"
    ollama_base_url: str = "http://localhost:11434"
    chunk_size: int = 1000

    def __init__(
        self,
        model_name: str = "granite-embedding:30m",
        ollama_base_url: str = "http://localhost:11434",
        chunk_size: int = 1000,
    ) -> None:
        """
        Initialize the GraniteEmbeddings with Ollama.

        Args:
            model_name (str): Name of the model in Ollama.
            ollama_base_url (str): Base URL for Ollama API.
            chunk_size (int): Number of texts to embed in each batch.
        """
        super().__init__()
        self.model_name = model_name
        self.ollama_base_url = ollama_base_url
        self.chunk_size = chunk_size

    def _get_embedding(self, text: str) -> List[float]:
        """Get embedding for a single text using Ollama API."""
        try:
            response = requests.post(
                f"{self.ollama_base_url}/api/embeddings",
                json={"model": self.model_name, "prompt": text},
                timeout=30,
            )
            response.raise_for_status()
            embedding = response.json()["embedding"]
            return embedding
        except Exception as e:
            print(f"Error getting embedding: {e}")
            raise

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Embed search docs.

        Args:
            texts (List[str]): List of texts to embed.

        Returns:
            List[List[float]]: List of embeddings, one per text.
        """
        embeddings: List[List[float]] = []

        for i in range(0, len(texts), self.chunk_size):
            batch = texts[i : i + self.chunk_size]
            for text in batch:
                embeddings.append(self._get_embedding(text))

        return embeddings

    def embed_query(self, text: str) -> List[float]:
        """
        Embed query text.

        Args:
            text (str): The query text to embed.

        Returns:
            List[float]: The embedding vector for the query.
        """
        return self._get_embedding(text)

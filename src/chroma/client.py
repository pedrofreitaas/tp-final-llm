"""
Chroma client setup with Ollama embedding function.
"""

import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction

EMBEDDING_MODEL_NAME = "mxbai-embed-large"

ollamaEmbed = OllamaEmbeddingFunction(
    model_name=EMBEDDING_MODEL_NAME,
    url="http://localhost:11434",
    timeout=1000
)

chroma_client = chromadb.CloudClient(
  api_key='ck-9pBCsTmszbHL9etHbvwQnShrarM1h1fAzCkX1c8e4KeG',
  tenant='5831af99-1616-4de5-ad28-1fe239aacdaa',
  database='llm0-tp-final'
)

collection = chroma_client.get_or_create_collection(
    name="documents",
    embedding_function=ollamaEmbed
)
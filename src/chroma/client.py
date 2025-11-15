"""
Chroma client setup with Ollama embedding function.
"""

import os
import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction
from dotenv import load_dotenv

load_dotenv()

EMBEDDING_MODEL_NAME = "mxbai-embed-large"

ollamaEmbed = OllamaEmbeddingFunction(
    model_name=EMBEDDING_MODEL_NAME,
    url=os.getenv("OLLAMA_HOST"),
    timeout=1000
)

chroma_client = chromadb.CloudClient(
  api_key=os.getenv("CHROMA_API_KEY"),
  tenant=os.getenv("CHROMA_TENANT"),
  database=os.getenv("CHROMA_DB")
)

collection = chroma_client.get_or_create_collection(
    name="documents",
    embedding_function=ollamaEmbed
)
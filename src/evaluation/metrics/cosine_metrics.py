import numpy as np
from typing import List, Dict, Any
from src.chroma.client import ollamaEmbed

RAG_TECHNIQUES = ["default", "mmr", "max_means", "max_min"]

def compute_text_cosine_similarity(a: str, b: str) -> float:
    """
    Compute cosine similarity between two texts using the same embedding setup.
    """
    a = (a or "").strip()
    b = (b or "").strip()
    if not a or not b:
        return 0.0

    embeddings = ollamaEmbed([a, b])
    v1 = np.array(embeddings[0], dtype=float)
    v2 = np.array(embeddings[1], dtype=float)

    denom = float(np.linalg.norm(v1) * np.linalg.norm(v2))
    if denom == 0.0:
        return 0.0

    return float(np.dot(v1, v2) / denom)

def add_cosine_similarity_scores(results: List[Dict[str, Any]]) -> None:
    """
    Add cosine similarity scores to each result item.
    """
    for item in results:
        reference = item.get("expected_answer", "") or ""

        for tech in RAG_TECHNIQUES:
            answer_key = f"{tech}_final_answer"
            cosine_key = f"{tech}_cosine"

            candidate = item.get(answer_key)
            if not candidate:
                continue

            sim = compute_text_cosine_similarity(reference, candidate)
            item[cosine_key] = sim
